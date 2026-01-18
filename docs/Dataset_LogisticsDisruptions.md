## 1. Logistics Disruptions/Delays

## Overview
This section covers logistics disruptions and delays affecting the normal flow of goods. These incidents typically involve transportation issues, infrastructure failures, labor shortages, or external events that cause shipments to arrive later than planned.

Such events may require rescheduling deliveries, reallocating inventory, or notifying customers about delays.

Each entry includes:
- Human Input
- Urgency
- Risk Score
- Confidence Score
- Reference JSON

---

### Incident #1 – Winter Jackets Delay

| Human Input | Urgency | Risk Score | Confidence Score |
|------------|---------|------------|-----------------|
| Shipment of 500 winter jackets to Berlin delayed 3 days due to customs inspection. | High | 75 | 0.95 |

Reference JSON:
```json
{
  "event_id": "a9442372-3233-4091-b7a7-4d6d32b4d6a6",
  "event_type": "LogisticsDisruption",
  "timestamp": "2026-01-05T12:00:00Z",
  "affected_goods": ["Winter jackets"],
  "locations": ["Berlin"],
  "urgency": "High",
  "risk_score": 75,
  "estimated_business_impact": "High",
  "recommended_actions": ["Reroute shipment if possible", "Notify Berlin DC", "Update customers on delay"],
  "confidence_score": 0.95,
  "summary": "Shipment of 500 winter jackets delayed 3 days due to customs inspection.",
  "additional_notes": "Monitor customs updates for faster clearance."
}
```
---

### Incident #2 – Truck Stuck

| Human Input | Urgency | Risk Score | Confidence Score |
|------------|---------|------------|-----------------|
| Truck carrying 2,000 boxes of headphones stuck at border; Munich DC will be affected. | Critical | 90 | 0.92 |

Reference JSON:
```json
{
  "event_id": "47017c67-9b6c-4985-b137-7ae7c01f1445",
  "event_type": "LogisticsDisruption",
  "timestamp": "2026-01-05T12:15:00Z",
  "affected_goods": ["Headphones"],
  "locations": ["Border near Munich"],
  "urgency": "Critical",
  "risk_score": 90,
  "estimated_business_impact": "High",
  "recommended_actions": ["Notify Munich DC", "Reroute other shipments if possible", "Keep client updated"],
  "confidence_score": 0.92,
  "summary": "Truck carrying 2,000 boxes of headphones stuck at border, affecting Munich DC.",
  "additional_notes": "Check border status hourly."
}
```
---

### Incident #3 – Port Congestion

| Human Input | Urgency | Risk Score | Confidence Score |
|------------|---------|------------|-----------------|
| Port congestion in Rotterdam delays containers with furniture and lighting equipment. | Medium | 50 | 0.85 |

Reference JSON:
```json
{
  "event_id": "c330b8ce-6d66-4dd0-b26b-81604cc7d296",
  "event_type": "LogisticsDisruption",
  "timestamp": "2026-01-05T12:30:00Z",
  "affected_goods": ["Furniture", "Lighting equipment"],
  "locations": ["Rotterdam port"],
  "urgency": "Medium",
  "risk_score": 50,
  "estimated_business_impact": "Medium",
  "recommended_actions": ["Monitor port updates", "Consider alternate ports", "Notify DCs"],
  "confidence_score": 0.85,
  "summary": "Port congestion delays shipment of furniture and lighting equipment.",
  "additional_notes": "No immediate rerouting required yet; situation evolving."
}
```
---

### Incident #4 – Snow Delay

| Human Input | Urgency | Risk Score | Confidence Score |
|------------|---------|------------|-----------------|
| Heavy snow in Zurich causes 2-day delay for electronic components to Basel warehouse. | Medium | 40 | 0.8 |

Reference JSON:
```json
{
  "event_id": "1306a2e0-2a34-44e6-a71f-64e0dc7f45a7",
  "event_type": "LogisticsDisruption",
  "timestamp": "2026-01-05T12:45:00Z",
  "affected_goods": ["Electronic components"],
  "locations": ["Zurich", "Basel warehouse"],
  "urgency": "Medium",
  "risk_score": 40,
  "estimated_business_impact": "Medium",
  "recommended_actions": ["Monitor road conditions", "Delay shipments accordingly", "Notify Basel warehouse"],
  "confidence_score": 0.8,
  "summary": "Heavy snow delays 2-day transport of electronic components to Basel warehouse.",
  "additional_notes": "Keep clients informed of possible delays."
}
```
---

### Incident #5 – Sea Freight Delay

| Human Input | Urgency | Risk Score | Confidence Score |
|------------|---------|------------|-----------------|
| Sea freight from Hamburg delayed; 800 yoga mats affected. | High | 65 | 0.9 |

Reference JSON:
```json
{
  "event_id": "6c38e9d7-0fc1-4424-971b-efb75f91b09b",
  "event_type": "LogisticsDisruption",
  "timestamp": "2026-01-05T13:00:00Z",
  "affected_goods": ["Yoga mats"],
  "locations": ["Hamburg port"],
  "urgency": "High",
  "risk_score": 65,
  "estimated_business_impact": "High",
  "recommended_actions": ["Contact shipping company for ETA", "Notify warehouse team", "Prepare buffer stock if possible"],
  "confidence_score": 0.9,
  "summary": "Sea freight delay affecting 800 yoga mats.",
  "additional_notes": "Monitor port congestion updates."
}
```
---

### Incident #6 – Train Delay

| Human Input | Urgency | Risk Score | Confidence Score |
|------------|---------|------------|-----------------|
| Train carrying kitchen appliances delayed between Munich and Vienna; rerouting needed. | Low | 30 | 0.7 |

Reference JSON:
```json
{
  "event_id": "951a2a9d-9c9d-4000-8703-e627d512fd8c",
  "event_type": "LogisticsDisruption",
  "timestamp": "2026-01-05T13:15:00Z",
  "affected_goods": ["Kitchen appliances"],
  "locations": ["Munich", "Vienna"],
  "urgency": "Low",
  "risk_score": 30,
  "estimated_business_impact": "Low",
  "recommended_actions": ["Track train progress", "Inform relevant warehouses", "Delay delivery if needed"],
  "confidence_score": 0.7,
  "summary": "Train carrying kitchen appliances delayed between Munich and Vienna; minor impact expected.",
  "additional_notes": "No urgent action required."
}
```

---

### ❗❗❗ Incident #7 – Ambiguous Input (Human Intervention Required)

| Human Input | Urgency | Risk Score | Confidence Score |
|------------|---------|------------|-----------------|
| Containers stuck "somewhere near the port" – check everything ASAP. | High | 60 | 0.2 |

Reference JSON:
```json
{
    "event_id": "dd75d97c-e8a8-498c-876c-e3b03e1c54c2",
    "event_type": "LogisticsDisruption",
    "timestamp": "2026-01-06T10:00:00Z",
    "affected_goods": [],
    "locations": [],
    "urgency": "High",
    "risk_score": 60,
    "estimated_business_impact": "Medium",
    "recommended_actions": [
        "Contact sender for exact location",
        "Do not reroute until clarification"
    ],
    "confidence_score": 0.2,
    "summary": "Input is too vague to process automatically; human intervention required to determine affected goods and locations.",
    "additional_notes": "Monitor until clarification from operations team."
}
```
