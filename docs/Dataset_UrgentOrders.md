# KettenKI – Urgent Orders / Replenishments

## Overview
This section covers urgent or emergency orders that require immediate action due to business-critical needs such as stockouts, promotions, or high-priority customers.

Each entry includes:
- Human Input
- Urgency
- Risk Score
- Confidence Score
- Reference JSON

---

## Incidents

### Incident #1 – Emergency Medical Supplies

| Human Input | Urgency | Risk Score | Confidence Score |
|-------------|---------|------------|-----------------|
| Hospital requests emergency delivery of medical gloves within 24 hours due to stockout. | Critical | 98 | 0.92 |

Reference JSON:
```json
{
  "event_id": "69a890ab-4c5c-44a7-8562-db99d8ca9014",
  "event_type": "UrgentOrder",
  "timestamp": "2026-01-05T15:00:00Z",
  "affected_goods": ["Medical gloves"],
  "locations": ["Hospital warehouse"],
  "urgency": "Critical",
  "risk_score": 98,
  "estimated_business_impact": "Very High",
  "recommended_actions": ["Prioritize shipment", "Use express delivery", "Notify warehouse team"],
  "confidence_score": 0.92,
  "summary": "Hospital urgently requires medical gloves within 24 hours due to stockout.",
  "additional_notes": "Health and safety risk if delayed."
}
```

### Incident #2 – Promotional Campaign Replenishment

| Human Input | Urgency | Risk Score | Confidence Score |
|-------------|---------|------------|-----------------|
| Marketing needs 2,000 coffee machines replenished before weekend promotion. | High | 75 | 0.88 |

Reference JSON:
```json
{
  "event_id": "e1870112-a228-4f97-82ba-efd8af360aa5",
  "event_type": "UrgentOrder",
  "timestamp": "2026-01-05T15:15:00Z",
  "affected_goods": ["Coffee machines"],
  "locations": ["Retail distribution center"],
  "urgency": "High",
  "risk_score": 75,
  "estimated_business_impact": "High",
  "recommended_actions": ["Expedite replenishment", "Confirm stock availability", "Coordinate with marketing"],
  "confidence_score": 0.88,
  "summary": "Urgent replenishment needed to support weekend promotion.",
  "additional_notes": "Delay could impact sales targets."
}
```

### Incident #3 – VIP Client Emergency Order

| Human Input | Urgency | Risk Score | Confidence Score |
|-------------|---------|------------|-----------------|
| VIP client requests same-day shipment of 50 laptops for executive meeting. | High | 85 | 0.9 |

Reference JSON:
```json
{
  "event_id": "1edafe08-1edf-4f31-9c5d-ab240ce30944",
  "event_type": "UrgentOrder",
  "timestamp": "2026-01-05T15:30:00Z",
  "affected_goods": ["Laptops"],
  "locations": ["Main distribution center"],
  "urgency": "High",
  "risk_score": 85,
  "estimated_business_impact": "High",
  "recommended_actions": ["Prioritize picking", "Arrange same-day courier", "Notify account manager"],
  "confidence_score": 0.9,
  "summary": "VIP client requires same-day laptop shipment for executive meeting.",
  "additional_notes": "High reputational impact if not fulfilled."
}
```

### Incident #4 – Retail Store Stockout

| Human Input | Urgency | Risk Score | Confidence Score |
|-------------|---------|------------|-----------------|
| Retail store reports complete stockout of winter boots; requests urgent restock. | Medium | 65 | 0.86 |

Reference JSON:
```json
{
  "event_id": "4afa849d-aa9b-42bb-8b18-b78f0f778929",
  "event_type": "UrgentOrder",
  "timestamp": "2026-01-05T15:45:00Z",
  "affected_goods": ["Winter boots"],
  "locations": ["Retail store"],
  "urgency": "Medium",
  "risk_score": 65,
  "estimated_business_impact": "Medium",
  "recommended_actions": ["Schedule urgent replenishment", "Check nearby warehouse stock"],
  "confidence_score": 0.86,
  "summary": "Retail store faces stockout of winter boots requiring urgent restock.",
  "additional_notes": "Seasonal demand expected to remain high."
}
```

### ❗❗❗ Incident #5 – Ambiguous Input (Human Intervention Required)

| Human Input | Urgency | Risk Score | Confidence Score |
|-------------|---------|------------|-----------------|
| "Need some headphones moved somewhere, ASAP!!! ." | High | 50 | 0.1 |

Reference JSON:
```json
{
    "event_id": "753b9b00-cd1a-4e51-83d4-81b1211bf766",
    "event_type": "UrgentOrder",
    "timestamp": "2026-01-05T23:55:57Z",
    "affected_goods": [],
    "locations": [],
    "urgency": "High",
    "risk_score": 50,
    "estimated_business_impact": "Medium",
    "recommended_actions": [
        "Contact client to clarify the situation",
        "Hold any rerouting until clarification"
    ],
    "confidence_score": 0.1,
    "summary": "Input incomplete; human intervention required to determine what packages and locations are involved.",
    "additional_notes": "Cannot process automatically due to ambiguous input."
}
```

