# KettenKI – Dataset

## Overview
This dataset contains 20 realistic logistics and supply chain incidents. Each entry includes:

- **Human Input** – original message
- **Urgency** – Low, Medium, High, Critical
- **Risk Score** – 0–1 float estimating potential impact
- **Confidence Score** – 0–1 float estimating AI certainty
- **Reference JSON** – structured output

---

## Dataset Categories

- [Logistics Disruptions](Dataset_LogisticsDisruptions.md)
- [Supplier Incidents](Dataset_SupplierIncidents.md)
- [Urgent Orders / Replenishments](Dataset_UrgentOrders.md)
- [Rerouting / Plan Changes](Dataset_Rerouting.md)
  

> **Note:** Each category-specific dataset concludes with an **❗❗❗Ambiguous Input** example. These represent realistic cases where human intervention is required because the AI cannot confidently determine affected goods, locations, or required actions. Handling these cases demonstrates awareness of real-world operational challenges.



