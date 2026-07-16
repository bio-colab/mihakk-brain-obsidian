#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
brain_doctor.py — طبيب دماغ مِحَكّ
====================================
يفحص خزانة Obsidian بأكملها (طبقة _brain + مجلدات المهارات) ويكشف:

  1. روابط [[wikilink]] مكسورة (هدف غير موجود)
  2. روابط غامضة (أكثر من ملف يطابق الاسم — خطر الأسماء المكررة)
  3. anchors ترويسات لا وجود لها (#heading)
  4. عقد Canvas تشير لملفات مفقودة
  5. تباعد نسخ place_marker.py عن بعضها (MD5)
  6. جرد المهارات: عدد المراجع والسكربتات لكل محكّ

الاستخدام (من أي مكان داخل الخزانة):
    python _brain/scripts/brain_doctor.py            # فحص + تقرير
    python _brain/scripts/brain_doctor.py --strict   # exit 1 عند أي كسر

الناتج: تقرير ماركداون في  _brain/inbox/تقرير-الفحص.md  + ملخص في الطرفية.
لا يعدّل أي ملف مصدر إطلاقاً — قراءة فقط + كتابة التقرير.
"""
import sys, os, re, json, hashlib, datetime
from pathlib import Path
from collections import defaultdict

# ---------------------------------------------------------------- vault root
def find_vault_root() -> Path:
    """جذر الخزانة = أول مجلد صاعد يحتوي `_brain`."""
    here = Path(__file__).resolve()
    for p in [here.parent, *here.parents]:
        if (p / "_brain").is_dir():
            return p
    # fallback: المجلد الحالي
    cwd = Path.cwd().resolve()
    for p in [cwd, *cwd.parents]:
        if (p / "_brain").is_dir():
            return p
    sys.exit("لا أجد مجلد _brain — شغّل السكربت من داخل خزانة mihakk.")

ROOT = find_vault_root()
SKIP_DIRS = {".obsidian", ".git", ".trash", "node_modules", "__pycache__"}

# ---------------------------------------------------------------- file index
all_files: list[str] = []          # مسارات نسبية بصيغة posix
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
    for fn in filenames:
        rel = Path(dirpath, fn).relative_to(ROOT).as_posix()
        all_files.append(rel)

by_suffix = defaultdict(list)      # "a/b.md" و "b.md" → المسارات الكاملة
for f in all_files:
    parts = f.split("/")
    for i in range(len(parts)):
        by_suffix["/".join(parts[i:])].append(f)

KNOWN_EXT = re.compile(r"\.(md|canvas|py|json|png|jpg|jpeg|pdf|csv|txt|zip)$", re.I)

def resolve(target: str) -> tuple[str, list[str]]:
    """يحاكي حلّ Obsidian: ('ok'|'ambiguous'|'missing', candidates)."""
    t = target.strip().replace("\\|", "|").split("|")[0].split("#")[0].strip()
    if not t:
        return "ok", []           # رابط داخلي [[#heading]] لنفس الملف
    if not KNOWN_EXT.search(t):
        t += ".md"
    cands = by_suffix.get(t, [])
    if not cands and "/" not in t:  # الاسم المجرد فقط إن لم يُحدَّد مسار
        cands = by_suffix.get(t.split("/")[-1], [])
    if len(cands) == 1:
        return "ok", cands
    if len(cands) > 1:
        # إن طابق مسارٌ الهدفَ حرفياً فهو الحلّ
        exact = [c for c in cands if c == t or c.endswith("/" + t)]
        if len(exact) == 1:
            return "ok", exact
        return "ambiguous", cands
    return "missing", []

def headings_of(relpath: str) -> set[str]:
    out = set()
    try:
        text = (ROOT / relpath).read_text(encoding="utf-8")
    except Exception:
        return out
    for line in text.splitlines():
        m = re.match(r"^#{1,6}\s+(.*)$", line)
        if m:
            h = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", m.group(1))
            h = re.sub(r"\[\[([^\]]+)\]\]", r"\1", h)
            h = re.sub(r"[*_`]", "", h).strip()
            out.add(h)
    return out

WIKILINK = re.compile(r"!?\[\[([^\]]+)\]\]")

# ---------------------------------------------------------------- scan links
broken, ambiguous, bad_anchors = [], [], []
md_files = [f for f in all_files if f.endswith(".md")]
links_total = 0

for f in md_files:
    text = (ROOT / f).read_text(encoding="utf-8", errors="replace")
    in_code = False
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        scan_line = re.sub(r"`[^`]*`", "", line)  # تجاهل أمثلة inline code
        for m in WIKILINK.finditer(scan_line):
            links_total += 1
            raw = m.group(1)
            status, cands = resolve(raw)
            if status == "missing":
                broken.append((f, lineno, raw))
            elif status == "ambiguous":
                ambiguous.append((f, lineno, raw, cands))
            elif "#" in raw.replace("\\|", "|").split("|")[0]:
                tgt, anchor = raw.replace("\\|", "|").split("|")[0].split("#", 1)
                anchor = anchor.strip()
                if anchor.startswith("^"):
                    continue  # block refs خارج النطاق
                target_file = cands[0] if cands else f
                if anchor and anchor not in headings_of(target_file):
                    bad_anchors.append((f, lineno, raw))

# ---------------------------------------------------------------- canvas
canvas_missing = []
for f in [f for f in all_files if f.endswith(".canvas")]:
    try:
        data = json.loads((ROOT / f).read_text(encoding="utf-8"))
    except Exception as e:
        canvas_missing.append((f, f"JSON غير صالح: {e}"))
        continue
    node_ids = {n.get("id") for n in data.get("nodes", [])}
    for n in data.get("nodes", []):
        if n.get("type") == "file" and n.get("file") not in all_files:
            canvas_missing.append((f, f"عقدة تشير لملف مفقود: {n.get('file')}"))
    for e in data.get("edges", []):
        for side in ("fromNode", "toNode"):
            if e.get(side) not in node_ids:
                canvas_missing.append((f, f"حافة {e.get('id')} تشير لعقدة مجهولة: {e.get(side)}"))

# ---------------------------------------------------------------- place_marker sync
pm = sorted(f for f in all_files if f.endswith("scripts/place_marker.py"))
pm_md5 = {f: hashlib.md5((ROOT / f).read_bytes()).hexdigest() for f in pm}
pm_groups = defaultdict(list)
for f, h in pm_md5.items():
    pm_groups[h].append(f)
pm_synced = len(pm_groups) <= 1

# ---------------------------------------------------------------- inventory
EXPECTED_SKILLS = [
    "audit-orchestrator-skill", "methodology-auditor-skill", "citation-auditor-skill",
    "analysis-results-auditor-skill", "literature-review-auditor-skill",
    "structure-form-auditor-skill", "argumentation-writing-auditor-skill",
    "contribution-impact-auditor-skill", "ethics-integrity-auditor-skill",
]
inventory, missing_skills = [], []
for s in EXPECTED_SKILLS:
    if not (ROOT / s).is_dir():
        missing_skills.append(s)
        continue
    refs = len([f for f in all_files if f.startswith(f"{s}/references/") and f.endswith(".md")])
    scr = len([f for f in all_files if f.startswith(f"{s}/scripts/")])
    has_skill = f"{s}/SKILL.md" in all_files
    inventory.append((s, refs, scr, has_skill))

# روابط مكسورة سببها الوحيد غياب مجلد مهارة كامل → تُفصل كتنبيه لا كخطأ
def is_missing_skill_link(raw: str) -> bool:
    t = raw.replace("\\|", "|").split("|")[0].split("#")[0].strip()
    return any(t.startswith(s + "/") or t == s for s in missing_skills)

broken_hard = [b for b in broken if not is_missing_skill_link(b[2])]
broken_soft = [b for b in broken if is_missing_skill_link(b[2])]

# ---------------------------------------------------------------- report
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
ok = not broken_hard and not ambiguous and not bad_anchors and not canvas_missing and pm_synced
verdict = "✅ سليم" if ok else "⚠️ يحتاج التفاتة"

lines = [
    "---", "tags: [brain, audit, report]", "---", "",
    f"# 🩺 تقرير طبيب الدماغ — {now}", "",
    f"**الحكم العام: {verdict}**", "",
    "| المقياس | القيمة |", "|---|---|",
    f"| ملفات الخزانة | {len(all_files)} |",
    f"| ملفات ماركداون | {len(md_files)} |",
    f"| روابط wikilink مفحوصة | {links_total} |",
    f"| مكسورة (حقيقية) | {len(broken_hard)} |",
    f"| مكسورة (سببها مهارة غائبة عن هذا القرص) | {len(broken_soft)} |",
    f"| غامضة (أسماء مكررة) | {len(ambiguous)} |",
    f"| anchors ترويسات خاطئة | {len(bad_anchors)} |",
    f"| مشاكل Canvas | {len(canvas_missing)} |",
    f"| مزامنة place_marker | {'✅ متطابقة' if pm_synced else '❌ متباعدة'} ({len(pm)} نسخة) |",
    "",
]

def section(title, rows, fmt):
    if not rows:
        return
    lines.append(f"## {title}")
    lines.append("")
    lines.append("| الملف | السطر | الرابط |")
    lines.append("|---|---|---|")
    for r in rows:
        lines.append(fmt(r))
    lines.append("")

esc = lambda s: s.replace("|", "\\|")
section("❌ روابط مكسورة (حقيقية)", broken_hard,
        lambda r: f"| `{r[0]}` | {r[1]} | `{esc(r[2])}` |")
section("⚠️ روابط غامضة — استعمل المسار الكامل", ambiguous,
        lambda r: f"| `{r[0]}` | {r[1]} | `{esc(r[2])}` ← {len(r[3])} مرشحات |")
section("⚠️ anchors لا تطابق أي ترويسة", bad_anchors,
        lambda r: f"| `{r[0]}` | {r[1]} | `{esc(r[2])}` |")

if canvas_missing:
    lines += ["## ⚠️ Canvas", ""]
    lines += [f"- `{f}` — {msg}" for f, msg in canvas_missing]
    lines.append("")

if not pm_synced:
    lines += ["## ❌ نسخ place_marker متباعدة", ""]
    for h, fs in pm_groups.items():
        lines.append(f"- `{h[:8]}…` ← " + " · ".join(f"`{f}`" for f in fs))
    lines += ["", "الإصلاح: `python _brain/scripts/sync_place_marker.py --fix`", ""]

lines += ["## 📦 جرد المهارات", "",
          "| المهارة | مراجع | سكربتات | SKILL.md |", "|---|---|---|---|"]
for s, refs, scr, has in inventory:
    lines.append(f"| `{s}` | {refs} | {scr} | {'✅' if has else '❌'} |")
if missing_skills:
    lines += ["", "**مهارات غائبة عن هذا القرص** (روابطها عُدّت «soft»):", ""]
    lines += [f"- `{s}`" for s in missing_skills]
lines += ["", f"روابط soft بسببها: {len(broken_soft)}", "",
          "← العودة: [[00-HOME]] · [[06-تدقيق-الروابط]]", ""]

report_path = ROOT / "_brain" / "inbox" / "تقرير-الفحص.md"
report_path.parent.mkdir(parents=True, exist_ok=True)
report_path.write_text("\n".join(lines), encoding="utf-8")

print(f"الجذر: {ROOT}")
print(f"روابط: {links_total} | مكسورة حقيقية: {len(broken_hard)} | soft: {len(broken_soft)} | "
      f"غامضة: {len(ambiguous)} | anchors: {len(bad_anchors)} | canvas: {len(canvas_missing)} | "
      f"place_marker: {'sync' if pm_synced else 'DIVERGED'}")
print(f"التقرير: {report_path.relative_to(ROOT)}")
print(f"الحكم: {verdict}")

if "--strict" in sys.argv and not ok:
    sys.exit(1)
