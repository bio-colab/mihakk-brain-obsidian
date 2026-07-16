---
tags: [concept, orchestrator, shared]
aliases: [سكيما الملاحظات, findings-schema, sidecar]
---

# مفهوم: سكيما الملاحظات الموحّدة (findings-schema)

> كل محكّ يُخرج تقريراً نثرياً **+** sidecar ملاحظات مهيكلة.  
> بدون السكيما: التركيب يدوي ومعرّض لازدواج العدّ.

## المصدر
[[audit-orchestrator-skill/references/findings-schema|findings-schema.md]]

## السلسلة التشغيلية
```
محكّ فرعي → findings (سكيما)
     ↓
validate_findings.py  (تحقق + دمج بالموقع + رفع تصادم)
     ↓
seam-ownership        (مالك / زاويتان)
     ↓
synthesis-protocol    (رسالة محكّم متدرجة)
```

- أداة: [[audit-orchestrator-skill/scripts/validate_findings.py|validate_findings.py]]  
- سيمات: [[concepts/seam-ownership]] · [[05-ملكية-السيمات]]  
- تركيب: [[audit-orchestrator-skill/references/synthesis-protocol|synthesis-protocol]]  
- قوالب نثر: [[concepts/report-template]]

## عقد الإدخال (ماذا يمرّره القائد)
يشمل `emit: findings-sidecar` و`family` و`degree` و`shared_assets` — انظر [[hubs/orchestrator]] · [[audit-orchestrator-skill/SKILL|SKILL القائد]]

## لماذا يهمّ Graph الدماغ؟
هذه العقدة تربط **التشغيل** (سكربتات) بـ **الحدود** (سيمات) بـ **المخرج** (تقرير موحّد) — بدونها تبقى المحكّات جزر تقارير.

#concept
