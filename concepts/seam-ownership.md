---
tags: [concept, seams, core, shared]
aliases: [ملكية السيم, seam ownership]
---

# مفهوم: ملكية السيم

> العيب الواحد قد يمسّه محكّان. الشبكة تعرض **مالكاً** و**مُحيلاً** — لا ازدواج عدّ يضخّم التقرير.

## القاعدة الأم
1. وصفٌ وموقعٌ وشدّة متطابقة → **دمج (dedup)** عند المالك  
2. موضع واحد لكن **نوع خلل مختلف** → **زاويتان** (إصلاحان مختلفان)  
3. السؤال الحاسم: *هل الإصلاح واحد أم اثنان؟*

## جدول المِلكيّة (عقد الشبكة)

| الموضع | المالك | المُحيل |
|---|---|---|
| فجوة معرفية مُدّعاة | [[hubs/literature]] | [[hubs/methodology]] |
| جِدّة تُساق برهان أهمية | [[hubs/contribution]] | [[hubs/literature]] |
| رقم ضعيف vs قفزة نثر | مزدوج | [[hubs/analysis-results]] + [[hubs/argumentation]] |
| خاتمة لا تجيب سؤالاً | [[hubs/structure]] | [[hubs/argumentation]] |
| حزمة مراجع ملفّقة (بصمة) | [[hubs/ethics]] | [[hubs/citation]] |
| مصدر مفرد لا يتحقق | [[hubs/citation]] | — |
| منهج معلَن غير منفَّذ | [[hubs/methodology]] | — |
| نتيجة تتجاوز بياناتها | [[hubs/analysis-results]] | [[hubs/methodology]] |
| تعميم يتجاوز العيّنة | مزدوج | نتائج/منهجية + [[hubs/contribution]] |

## سلسلة ثلاثية نموذجية
فقرة خاتمة واثقة على رقم ضعيف:
1. [[hubs/analysis-results]] — الأساس  
2. [[hubs/argumentation]] — كسر اللزوم  
3. [[hubs/contribution]] — قفزة إلى «مهمّ»  

→ ثلاث ملاحظات مشروعة مرتّبة سببياً.

## الأدوات والمصادر
- البطاقة التشغيلية: [[05-ملكية-السيمات]]  
- المصدر: [[audit-orchestrator-skill/references/seam-ownership|seam-ownership.md]]  
- الحسم الآلي للموقع: [[audit-orchestrator-skill/scripts/validate_findings.py|validate_findings.py]]  
- التركيب: [[audit-orchestrator-skill/references/synthesis-protocol|synthesis-protocol]] · [[concepts/findings-schema]]

#concept #core
