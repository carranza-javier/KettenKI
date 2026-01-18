# KettenKI – Supplier Incidents

## Overview
This section contains supplier-related incidents affecting shipments or production. Each entry includes:

- Human Input
- Urgency
- Risk Score
- Confidence Score
- Reference JSON

---

## Incidents

### Incident #1 – Factory Fire in Turkey

| Human Input | Urgency | Risk Score | Confidence Score |
|-------------|---------|------------|-----------------|
| Supplier in Turkey reports factory fire; 30% of yoga mats will be delayed. | Critical | 95 | 0.9 |

Reference JSON:
```json
{
  "event_id": "9f7e9be9-f9b3-4701-a3f2-cf714116f255",
  "event_type": "SupplierIncident",
  "timestamp": "2026-01-05T13:30:00Z",
  "affected_goods": ["Yoga mats"],
  "locations": ["Turkey supplier warehouse"],
  "urgency": "Critical",
  "risk_score": 95,
  "estimated_business_impact": "High",
  "recommended_actions": ["Find alternative supplier", "Notify DC", "Adjust delivery schedule"],
  "confidence_score": 0.9,
  "summary": "Supplier factory fire delays 30% of yoga mats; urgent alternative sourcing needed.",
  "additional_notes": "Monitor supplier updates."
}
```

### Incident #2 – Chip Shortage

| Human Input | Urgency | Risk Score | Confidence Score |
|-------------|---------|------------|-----------------|
| Electronics supplier cannot deliver 500 headphones due to chip shortage. | High | 80 | 0.88 |

Reference JSON:
```json
{
  "event_id": "b47a3dd1-c75c-4df2-bd71-e61499589768",
  "event_type": "SupplierIncident",
  "timestamp": "2026-01-05T13:45:00Z",
  "affected_goods": ["Headphones"],
  "locations": ["Electronics supplier warehouse"],
  "urgency": "High",
  "risk_score": 80,
  "estimated_business_impact": "High",
  "recommended_actions": ["Notify logistics team", "Seek alternative supplier", "Inform client about potential delays"],
  "confidence_score": 0.88,
  "summary": "500 headphones cannot be delivered due to chip shortage.",
  "additional_notes": "Monitor market for component availability."
}
```

### Incident #3 – Jackets Delay

| Human Input | Urgency | Risk Score | Confidence Score |
|-------------|---------|------------|-----------------|
| Supplier in Poland delays shipments of jackets; Milan warehouse needs partial replacement. | Medium | 60 | 0.85 |

Reference JSON:
```json
{
  "event_id": "51455def-f636-4d0c-9563-95a317675e9d",
  "event_type": "SupplierIncident",
  "timestamp": "2026-01-05T14:00:00Z",
  "affected_goods": ["Jackets"],
  "locations": ["Poland supplier warehouse", "Milan warehouse"],
  "urgency": "Medium",
  "risk_score": 60,
  "estimated_business_impact": "Medium",
  "recommended_actions": ["Partial replacement sourcing", "Notify Milan warehouse", "Adjust inventory planning"],
  "confidence_score": 0.85,
  "summary": "Supplier delays shipment of jackets; Milan warehouse requires partial replacement.",
  "additional_notes": "Monitor supplier for updated ETA."
}
```

### Incident #4 – Desk Lamps Production Line Failure

| Human Input | Urgency | Risk Score | Confidence Score |
|-------------|---------|------------|-----------------|
| Production line failure in France delays 1,000 desk lamps; alternative sourcing required. | High | 85 | 0.9 |

Reference JSON:
```json
{
  "event_id": "bbd4167e-2a90-4133-8264-401fb29f5d66",
  "event_type": "SupplierIncident",
  "timestamp": "2026-01-05T14:15:00Z",
  "affected_goods": ["Desk lamps"],
  "locations": ["France production line"],
  "urgency": "High",
  "risk_score": 85,
  "estimated_business_impact": "High",
  "recommended_actions": ["Find alternative production line", "Notify logistics team", "Adjust delivery schedule"],
  "confidence_score": 0.9,
  "summary": "Production line failure delays 1,000 desk lamps; alternative sourcing required.",
  "additional_notes": "Consider overtime to catch up."
}
```

### Incident #5 – Packaging Supplier Out of Stock

| Human Input | Urgency | Risk Score | Confidence Score |
|-------------|---------|------------|-----------------|
| Packaging supplier out of stock; delivery of 200 units of smart watches delayed. | Low | 30 | 0.7 |

Reference JSON:
```json
{
  "event_id": "1864e468-f141-4875-b58a-fe1afe0e0b0b",
  "event_type": "SupplierIncident",
  "timestamp": "2026-01-05T14:30:00Z",
  "affected_goods": ["Smart watches"],
  "locations": ["Packaging supplier warehouse"],
  "urgency": "Low",
  "risk_score": 30,
  "estimated_business_impact": "Low",
  "recommended_actions": ["Check alternative packaging options", "Notify logistics team"],
  "confidence_score": 0.7,
  "summary": "Packaging supplier out of stock; minor delay expected for smart watches.",
  "additional_notes": "Human intervention may be needed if stock does not arrive."
}

```

### ❗❗❗ Incident #6 – Ambiguous Input (Human Intervention Required)

| Human Input | Urgency | Risk Score | Confidence Score |
|-------------|---------|------------|-----------------|
| Factory might be delayed on lamps, not sure yet – urgent. | High | 70 | 0.2 |

Reference JSON:
```json
{
    "event_id": "a4ab1761-7a39-4a47-8201-c64b6f01e7e8",
    "event_type": "SupplierIncident",
    "timestamp": "2026-01-06T11:45:00Z",
    "affected_goods": [],
    "locations": [],
    "urgency": "High",
    "risk_score": 70,
    "estimated_business_impact": "Medium",
    "recommended_actions": [
        "Clarify with supplier exact delays and quantities",
        "Hold shipments until confirmed"
    ],
    "confidence_score": 0.2,
    "summary": "Supplier reports potential delay in lamp production; insufficient info for automatic processing.",
    "additional_notes": "Human intervention required to confirm details."
}

```

