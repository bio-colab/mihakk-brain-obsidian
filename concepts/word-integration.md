---
tags: [concept, word, shared]
aliases: [تكامل وورد, word integration]
---

# مفهوم: تكامل وورد

> ثلاث مسارات — لا تخلطها. التعليقات هي الافتراض الأأمن؛ اسأل قبل تعديل مدمّر.

## المسارات

| المسار | المحكّات | الأداة |
|---|---|---|
| A — place_marker + حقن جراحي | CIT · RES · STR · ARG · CON · ETH · ORCH | [[concepts/place-marker]] |
| B — inject_comments | [[hubs/methodology]] | [[methodology-auditor-skill/scripts/inject_comments.py\|inject_comments.py]] |
| C — تكامل بلا ترسيم محلي | [[hubs/literature]] | [[literature-review-auditor-skill/scripts/recency_profile.py\|recency_profile]] فقط |

## ملفات التكامل (مسار كامل — تجنّب الغموض)

| المحكّ | ملف التكامل |
|---|---|
| مصادر | [[citation-auditor-skill/references/word-integration\|word-integration]] |
| نتائج | [[analysis-results-auditor-skill/references/word-integration\|word-integration]] |
| أدبيات | [[literature-review-auditor-skill/references/word-integration\|word-integration]] |
| بنية | [[structure-form-auditor-skill/references/word-integration\|word-integration]] |
| حجاج | [[argumentation-writing-auditor-skill/references/word-integration\|word-integration]] |
| إسهام | [[contribution-impact-auditor-skill/references/word-integration\|word-integration]] |
| نزاهة | [[ethics-integrity-auditor-skill/references/word-integration\|word-integration]] |
| منهجية | [[methodology-auditor-skill/references/word-comments-output\|word-comments-output]] |
| قائد | [[audit-orchestrator-skill/references/word-single-file\|word-single-file]] — **ملف واحد مشترك بلا تصادم** |

## قواعد جماعية
- عقد الإدخال يمرّر `shared_assets.place_marker` من القائد  
- تنميط التعليقات في word-single-file  
- مزامنة place_marker: [[08-الصيانة-الآلية]] · `sync_place_marker.py`

#concept
