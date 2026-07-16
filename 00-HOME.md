---
tags:
  - brain
  - hub
  - mihakk
aliases:
  - الدماغ
  - الرئيسية
  - MIHAKK Brain
cssclasses:
  - dashboard
---

# 🧠 دماغ مِحَكّ — MIHAKK Brain

> خريطة معرفة لـ **9 مهارات** تدقيق أكاديمي عربي/عراقي في هذا المجلد.
> الطبقة `_brain/` تربط المواضيع والأدوات **بدون** كسر صيغة وكيل المهارة (`SKILL.md`).

## ابدأ من هنا

| | |
|---|---|
| 🕸️ [[01-شبكة-المحكات\|شبكة المحكّات العصبية]] | الخريطة الكلية: 8 محكّات + قائد |
| 🔗 [[02-المواضيع-المشتركة\|المواضيع المشتركة]] | الفرز، العائلات، العربية، وورد، القوالب |
| 🛠️ [[03-الأدوات-والسكربتات\|الأدوات والسكربتات]] | كل سكربت → محكّه → مدخلاته |
| ⚡ [[04-DAG-التشغيل\|DAG التشغيل]] | ترتيب الطبقات والتبعيات |
| 🪡 [[05-ملكية-السيمات\|ملكية السيمات]] | من يملك العيب عند الحدود |
| 🔍 [[06-تدقيق-الروابط\|تدقيق الروابط]] | ما يُربط / ما مربوط خطأ / خطة التعديل |
| 📇 [[07-فهرس-الملفات-الكامل\|الفهرس الكامل]] | **كل** مرجع وسكربت (97+25) مربوط |
| 🩺 [[08-الصيانة-الآلية\|الصيانة الآلية]] | الدماغ يفحص نفسه: brain_doctor + مزامنة place_marker |
| 🎨 [[شبكة-MIHAKK.canvas\|Canvas الشبكة]] | لوحة بصرية للروابط |

## مجموعة المحكّات (9)

```mermaid
flowchart TB
  ORCH["🎼 audit-orchestrator<br/>القائد"]
  ORCH --> L1
  ORCH --> L2
  ORCH --> L3
  ORCH --> L4
  subgraph L1["طبقة 1 — حتمي رخيص"]
    STR["🏛️ structure"]
    CIT["📚 citation"]
  end
  subgraph L2["طبقة 2 — حتمي / موازٍ"]
    RES["📊 analysis-results"]
    ARG["✍️ argumentation"]
  end
  subgraph L3["طبقة 3 — بعد الحسم"]
    MET["🧭 methodology"]
    LIT["📖 literature"]
  end
  subgraph L4["طبقة 4 — يفترض السابق"]
    CON["🎯 contribution"]
    ETH["🛡️ ethics"]
  end
  LIT --> CON
  RES --> ETH
  CIT --> ETH
  STR --> MET
  RES --> MET
```

### بطاقات المحكّات

| المحكّ | الدور | بطاقة الدماغ | نقطة الدخول |
|---|---|---|---|
| 🎼 القيادة | أوركسترا لا تدقيق | [[hubs/orchestrator\|القائد]] | [[audit-orchestrator-skill/SKILL\|SKILL]] |
| 🧭 المنهجية | معلَن ↔ منفَّذ | [[hubs/methodology\|المنهجية]] | [[methodology-auditor-skill/SKILL\|SKILL]] |
| 📚 المصادر | وجود + نظام + آلية | [[hubs/citation\|المصادر]] | [[citation-auditor-skill/SKILL\|SKILL]] |
| 📊 النتائج | رقم + تتبّع دليل | [[hubs/analysis-results\|النتائج]] | [[analysis-results-auditor-skill/SKILL\|SKILL]] |
| 📖 الأدبيات | فجوة + أصالة (لا تماثلي) | [[hubs/literature\|الأدبيات]] | [[literature-review-auditor-skill/SKILL\|SKILL]] |
| 🏛️ البنية | قوس + تناسب | [[hubs/structure\|البنية]] | [[structure-form-auditor-skill/SKILL\|SKILL]] |
| ✍️ الحجاج | لزوم + مغالطات | [[hubs/argumentation\|الحجاج]] | [[argumentation-writing-auditor-skill/SKILL\|SKILL]] |
| 🎯 الإسهام | أهمية ≠ أصالة | [[hubs/contribution\|الإسهام]] | [[contribution-impact-auditor-skill/SKILL\|SKILL]] |
| 🛡️ النزاهة | إفصاح + بصمات | [[hubs/ethics\|النزاهة]] | [[ethics-integrity-auditor-skill/SKILL\|SKILL]] |

## مفاهيم مركزية (عقد الشبكة)

- [[concepts/paradigm-triage|فرز النموذج]]
- [[concepts/research-families|العائلات السبع (family-* ↔ results-family-*)]]
- [[concepts/place-marker|place_marker — ترسيم التعليق]]
- [[concepts/word-integration|تكامل وورد]]
- [[concepts/arabic-iraqi|السياق العربي/العراقي]]
- [[concepts/defect-taxonomy|كتالوج العيوب]]
- [[concepts/report-template|قالب التقرير]]
- [[concepts/repair-protocol|بروتوكول الإصلاح]]
- [[concepts/scoring-profile|ملف الدرجات]]
- [[concepts/originality-vs-significance|أصالة ⟂ أهمية]]
- [[concepts/seam-ownership|ملكية السيم]]
- [[concepts/findings-schema|سكيما الملاحظات / sidecar]]
- [[concepts/ethical-wall|الجدار الأخلاقي]]
- [[concepts/confidence-ladder|سلّم الثقة / لا-تماثلية]]

## كيف تستخدم الرسم البياني

1. افتح **Graph view** (`Ctrl+G`).
2. ابحث: `path:_brain` لترى طبقة الدماغ فقط.
3. أو `tag:#hub` / `tag:#concept` / `tag:#tool`.
4. الأسهم والألوان **مضبوطة مسبقاً** في `.obsidian/graph.json` — كل مهارة بلون، البطاقات ذهبية والمفاهيم فيروزية.
5. روابط `.py` تعمل لأن «Detect all file extensions» مفعّل مسبقاً في `.obsidian/app.json`.

## قواعد هذا الدماغ

| افعل | لا تفعل |
|---|---|
| أضف روابط `[[wikilink]]` داخل `_brain/` | لا تغيّر YAML في `SKILL.md` بلا حاجة |
| عدّل المهارات بعد مراجعة [[06-تدقيق-الروابط]] | لا تربط كل ملف بكل ملف (ضجيج) |
| اعتبر `place_marker.py` نسخة متطابقة (7 نسخ) | لا تعدّل نسخة واحدة دون مزامنة الباقي |
| شغّل [[08-الصيانة-الآلية\|brain_doctor]] بعد كل تعديل واسع | لا تثق بالشبكة بلا فحص آلي |
| راجع [[inbox/تقرير-الفحص\|التقرير الحيّ]] قبل الدفع | لا تعتمد على 06 وحده للتعداد اللحظي |

## معيار الجودة (هدف ≥ 95)

| ركيزة | أين |
|---|---|
| تغطية الملفات | [[07-فهرس-الملفات-الكامل]] |
| صدق التبعيات | [[04-DAG-التشغيل]] · [[05-ملكية-السيمات]] |
| عمق المفاهيم | `concepts/*` (15 عقدة) |
| حراسة | [[08-الصيانة-الآلية]] · [[inbox/تقرير-الفحص]] |
| جسر المهارات | سطر 🧠 في كل README → hubs |

---

#mihakk #brain #hub
