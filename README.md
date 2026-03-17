# KettenKI

**Author:** Javier Carranza Nalvaiz

## Project Description
KettenKI is an artificial intelligence assistant designed for logistics and supply chain management companies.  
It processes human reports, emails, tickets, or internal messages describing incidents, delays, urgent issues, or changes in orders, and generates structured, actionable JSON for operational analysis.

## Key Benefits

1. **Real AI value in business**
   - Transforms text into structured JSON while interpreting, classifying, prioritizing, and recommending actions for ambiguous and urgent problems.
   - Each output includes `urgency`, `risk_score`, `recommended_actions`, and `estimated_business_impact`.

2. **Complete cloud pipeline**
   - Serverless architecture using Lambda + Bedrock Runtime + S3 + Athena.
   - Demonstrates practical experience in building cloud-based AI solutions on AWS.

3. **Scalability and robustness**
   - Handles messy inputs from multiple sources (emails, tickets, field reports).
   - Produces consistent, parseable outputs for analysis, dashboards, and KPIs.

4. **AI reasoning & business insight**
   - Ambiguous and critical inputs are handled with reasoning, prioritization, and intelligent recommendations.
   - Shows combination of business understanding and technical expertise in AI/ML and cloud.

## Pipeline Overview
Human Input → **API Gateway** → **Lambda + Bedrock** → JSON Output → **S3** → **Athena / QuickSight**

## CI/CD – Automated Quality Gate

Every pull request to `main` triggers an automated pipeline via **GitHub Actions** that runs the full unit test suite before any merge is allowed.

- **8 unit tests** covering all event types (`LogisticsDisruption`, `SupplierIncident`, `Rerouting`, `UrgentOrder`) and edge cases for the confidence score threshold.
- **Zero AWS cost** — tests run entirely with mocks, no real Bedrock or Lambda calls.
- **Merge is blocked** if any test fails, ensuring `main` is always in a deployable state.
- **72% code coverage** reported on every run.

```
Push / PR → GitHub Actions → pytest (unit tests, mocked) → ✅ merge allowed / ❌ merge blocked
```

## Documentation
- [Dataset](docs/Dataset.md) – Full dataset with 20 realistic examples and reference JSON outputs.
- [Architecture](docs/Architecture.md) – Technical pipeline explanation with AWS component diagrams.

## Getting Started
1. Clone this repository:
   $ git clone https://github.com/Iledysile/KettenKI.git
   $ cd KettenKI

2. Explore documentation in /docs for dataset details and architecture overview.

3. Follow instructions in /terraform and /lambda to deploy the pipeline in AWS.

## License
This project is licensed under the MIT License – see the LICENSE file for details.
