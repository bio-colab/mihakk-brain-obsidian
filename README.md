---
tags: [brain, meta]
---

# طبقة الدماغ `_brain/`

هذه الطبقة **فوق** مستودعات المهارات. لا تستبدل `SKILL.md`؛ تربطها لـ Obsidian Graph.

## البنية

```
_brain/
├── 00-HOME.md              ← ابدأ هنا
├── 01 … 06                 ← شبكة / مواضيع / أدوات / DAG / سيمات / تدقيق
├── 07-فهرس-الملفات-الكامل  ← كل المراجع والسكربتات
├── 08-الصيانة-الآلية        ← الفحص الذاتي
├── شبكة-MIHAKK.canvas
├── hubs/                   ← 9 بطاقات
├── concepts/               ← مفاهيم (+ research-families, ethical-wall, …)
├── scripts/                ← brain_doctor.py · sync_place_marker.py
├── templates/ · inbox/ · daily/ · attachments/
```

## التنصيب (مرة واحدة)

1. انسخ `_brain/` و `.obsidian/` إلى جذر مجلد المهارات (مثل `D:\1\mihakk`) بجانب مجلدات `*-skill`.
2. افتح المجلد **نفسه** كخزانة Obsidian (Open folder as vault) — لا تفتح `_brain` وحده وإلا انكسرت روابط المهارات ومسارات Canvas.
3. شغّل الفحص الأول: `python _brain/scripts/brain_doctor.py` ثم افتح `inbox/تقرير-الفحص.md`.

افتح: [[00-HOME]] · فهرس: [[07-فهرس-الملفات-الكامل]]
