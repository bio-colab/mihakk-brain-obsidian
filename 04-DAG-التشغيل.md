---
tags:
  - brain
  - dag
  - network
---

# ⚡ DAG التشغيل — ترتيب الشبكة

المصدر المعياري: [[audit-orchestrator-skill/references/execution-dag|execution-dag.md]]

## الطبقات (من اليسار لليمين = قبل → بعد)

```mermaid
flowchart LR
  subgraph T1["① حتمي رخيص"]
    STR[["hubs/structure"]]
    CIT[["hubs/citation"]]
  end
  subgraph T2["② حتمي / موازٍ"]
    RES[["hubs/analysis-results"]]
    ARG[["hubs/argumentation"]]
  end
  subgraph T3["③ بعد الحسم"]
    MET[["hubs/methodology"]]
    LIT[["hubs/literature"]]
  end
  subgraph T4["④ يفترض السابق"]
    CON[["hubs/contribution"]]
    ETH[["hubs/ethics"]]
  end
  ORCH[["hubs/orchestrator"]]
  T1 --> T2 --> T3 --> T4 --> ORCH
  LIT -->|إلزامي| CON
  RES -->|إلزامي| ETH
  CIT --> ETH
  STR --> MET
  RES --> MET
```

## حواف يجب أن تكون في الدماغ

| من | إلى | نوع | هل موجود في الكود؟ |
|---|---|---|---|
| structure | methodology | consumes outline | مذكور في execution-dag ✅ |
| citation | ethics | fingerprint package | seam-ownership ✅ |
| results | ethics | stat flags | SKILL ethics ✅ |
| literature | contribution | originality first | contribution SKILL ✅ |
| results | methodology | enacted analysis | execution-dag ✅ |
| results ∥ argumentation | — | parallel free order | execution-dag ✅ |
| structure ∥ citation | — | parallel | execution-dag ✅ |
| all | orchestrator synthesis | compose | ✅ |

## حواف خاطئة إن وُجدت

| رابط خاطئ | لماذا |
|---|---|
| contribution → literature (كحكم أصالة) | CON **يفترض** الجِدّة ولا يحسمها |
| ethics → results (statcheck) | ETH **تستهلك** رايات ولا تعيد الحساب |
| methodology → literature (دحض فجوة) | الفجوة للأدبيات؛ المنهجية تقف عند المفصل |
| أي محكّ يعيد paradigm triage في جلسة ORCH | انتهاك «الفرز مرة واحدة» |

التفصيل العملي: [[05-ملكية-السيمات]] · [[06-تدقيق-الروابط]]

#dag #brain
