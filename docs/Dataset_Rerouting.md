# KettenKI – Rerouting / Plan Changes

## Overview
This section covers incidents where logistics plans must be modified due to disruptions, external constraints, or operational decisions. These events often require rerouting shipments, changing delivery hubs, or updating schedules.

Each entry includes:
- Human Input
- Urgency
- Risk Score
- Confidence Score
- Reference JSON

---

## Incidents

### Incident #1 – Port Strike Rerouting

| Human Input | Urgency | Risk Score | Confidence Score |
|-------------|---------|------------|-----------------|
| Port strike in Rotterdam forces rerouting of container shipment to Antwerp. | High | 85 | 0.9 |

Reference JSON:
```json
{
  "event_id": "24511deb-20a8-45c5-ae83-0e8f9cff0e94",
  "event_type": "Rerouting",
  "timestamp": "2026-01-05T16:00:00Z",
  "affected_goods": ["Mixed container goods"],
  "locations": ["Rotterdam port", "Antwerp port"],
  "urgency": "High",
  "risk_score": 85,
  "estimated_business_impact": "High",
  "recommended_actions": ["Reroute shipment to Antwerp", "Notify customs broker", "Update delivery ETA"],
  "confidence_score": 0.9,
  "summary": "Port strike in Rotterdam requires rerouting shipment to Antwerp.",
  "additional_notes": "Potential congestion at alternative port."
}
```

### Incident #2 – Weather Disruption Air Freight Change

| Human Input | Urgency | Risk Score | Confidence Score |
|-------------|---------|------------|-----------------|
| Severe snowstorm grounds flights in Frankfurt; air freight must be rerouted via Munich. | Medium | 70 | 0.87 |

Reference JSON:
```json
{
  "event_id": "9b1375ae-580d-4453-b622-88d84a0dc16e",
  "event_type": "Rerouting",
  "timestamp": "2026-01-05T16:15:00Z",
  "affected_goods": ["Electronics"],
  "locations": ["Frankfurt airport", "Munich airport"],
  "urgency": "Medium",
  "risk_score": 70,
  "estimated_business_impact": "Medium",
  "recommended_actions": ["Reroute air freight via Munich", "Confirm flight availability", "Update stakeholders"],
  "confidence_score": 0.87,
  "summary": "Snowstorm grounds flights in Frankfurt, requiring rerouting via Munich.",
  "additional_notes": "Monitor weather conditions closely."
}
```

### Incident #3 – Customs Delay Route Adjustment

| Human Input | Urgency | Risk Score | Confidence Score |
|-------------|---------|------------|-----------------|
| Customs backlog in Hamburg delays clearance; shipment redirected to Bremerhaven. | Medium | 65 | 0.85 |

Reference JSON:
```json
{
  "event_id": "e445e0a7-de74-4647-8dab-aa4d4ba5b723",
  "event_type": "Rerouting",
  "timestamp": "2026-01-05T16:30:00Z",
  "affected_goods": ["Furniture"],
  "locations": ["Hamburg port", "Bremerhaven port"],
  "urgency": "Medium",
  "risk_score": 65,
  "estimated_business_impact": "Medium",
  "recommended_actions": ["Redirect shipment to Bremerhaven", "Coordinate with customs", "Update delivery plans"],
  "confidence_score": 0.85,
  "summary": "Customs delays in Hamburg lead to rerouting to Bremerhaven.",
  "additional_notes": "Additional transport costs may apply."
}

```


### ❗❗❗ Incident #4 – Ambiguous Input (Human Intervention Required)

| Human Input | Urgency | Risk Score | Confidence Score |
|-------------|---------|------------|-----------------|
| "Shipment needs rerouting ASAP, not sure where" | High | 70 | 0.2 |

Reference JSON:
```json
{
    "event_id": "9f960cfa-8b5a-4b63-b541-81464f027239",
    "event_type": "Rerouting",
    "timestamp": "2026-01-06T12:00:00Z",
    "affected_goods": [],
    "locations": [],
    "urgency": "High",
    "risk_score": 70,
    "estimated_business_impact": "Medium",
    "recommended_actions": [
        "Clarify exact shipment and destination",
        "Hold rerouting until confirmed"
    ],
    "confidence_score": 0.2,
    "summary": "Input too vague to process automatically; human intervention required.",
    "additional_notes": "Monitor situation and wait for clarification from operations."
}
```
