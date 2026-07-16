#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sync_place_marker.py — حارس مزامنة place_marker.py
====================================================
السياسة (من PLACE_MARKER_NOTE): الأصل المعماري نسخة **citation-auditor**؛
كل النسخ الأخرى يجب أن تطابقها بايتياً. هذا السكربت يفرض السياسة آلياً.

    python _brain/scripts/sync_place_marker.py           # فحص فقط (آمن)
    python _brain/scripts/sync_place_marker.py --fix     # نسخ الأصل فوق المتباعد
    python _brain/scripts/sync_place_marker.py --canonical <مسار>   # تغيير الأصل مؤقتاً

لا ينشئ نسخاً في مهارات لا تملك السكربت أصلاً (مثل literature-review) —
ذلك قرار معماري يعود لك، لا للأداة.
"""
import sys, hashlib, shutil
from pathlib import Path

def find_vault_root() -> Path:
    here = Path(__file__).resolve()
    for p in [here.parent, *here.parents]:
        if (p / "_brain").is_dir():
            return p
    sys.exit("لا أجد مجلد _brain.")

ROOT = find_vault_root()
CANONICAL = ROOT / "citation-auditor-skill" / "scripts" / "place_marker.py"

if "--canonical" in sys.argv:
    CANONICAL = ROOT / sys.argv[sys.argv.index("--canonical") + 1]

copies = sorted(ROOT.glob("*-skill/scripts/place_marker.py"))
if not copies:
    sys.exit("لا توجد أي نسخة place_marker.py في هذا القرص — لا شيء يُزامَن.")

if not CANONICAL.exists():
    # إن غابت نسخة citation نتخذ أول نسخة موجودة أصلاً مؤقتاً (مع تنبيه)
    print(f"⚠️ الأصل {CANONICAL.relative_to(ROOT)} غائب؛ أعتمد مؤقتاً: {copies[0].relative_to(ROOT)}")
    CANONICAL = copies[0]

canon_md5 = hashlib.md5(CANONICAL.read_bytes()).hexdigest()
print(f"الأصل: {CANONICAL.relative_to(ROOT)}  [{canon_md5[:8]}…]")

diverged = []
for c in copies:
    h = hashlib.md5(c.read_bytes()).hexdigest()
    mark = "✅" if h == canon_md5 else "❌"
    print(f"  {mark} {c.relative_to(ROOT)}  [{h[:8]}…]")
    if h != canon_md5:
        diverged.append(c)

if not diverged:
    print("النسخ متطابقة بايتياً — لا حاجة لفعل شيء.")
    sys.exit(0)

if "--fix" in sys.argv:
    for c in diverged:
        shutil.copy2(CANONICAL, c)
        print(f"  🔁 زُومنت: {c.relative_to(ROOT)}")
    print("تمت المزامنة. أعد تشغيل brain_doctor للتأكيد.")
else:
    print(f"\n{len(diverged)} نسخة متباعدة. للإصلاح:")
    print("    python _brain/scripts/sync_place_marker.py --fix")
    sys.exit(1)
