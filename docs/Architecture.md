# KettenKI – Architecture

## Overview
KettenKI is a serverless AI pipeline designed to process logistics and supply chain messages (emails, tickets, reports) and output structured, actionable JSON. The architecture demonstrates practical use of AWS services for ingestion, AI processing, storage, and analysis.

## Architecture Diagram
```mermaid
flowchart TD
    A[Human Input: Email / Ticket / Report] --> B[API Gateway]
    B --> C[Lambda + Bedrock AI]
    C --> D[S3 Buckets: Raw + JSON]
    D --> E[Athena Queries]
    E --> F[QuickSight Dashboards]
    %% Node colors: all boxes same color for better readability
    classDef awsNode fill:#2563eb,stroke:#111,stroke-width:2px,color:#ffffff;

    class A awsNode;
    class B awsNode;
    class C awsNode;
    class D awsNode;
    class E awsNode;
    class F awsNode;
```


## Components

1. **API Gateway**
   - Receives human reports, emails, tickets, or internal messages.
   - Provides a REST endpoint for ingestion.

2. **Lambda Functions + Bedrock Runtime**
   - Main processing unit.
   - Calls AI models via Bedrock to interpret input, classify, prioritize, and generate JSON output.
   - Adds metadata: `urgency`, `risk_score`, `recommended_actions`, `estimated_business_impact`, `confidence_score`.

3. **S3 Buckets**
   - Store raw inputs and structured JSON outputs.
   - Organize by date or event type for efficient access.

4. **Athena**
   - Queries JSON outputs for analysis and reporting.
   - Supports complex queries over multiple events.

5. **QuickSight**
   - Dashboards and visualizations for KPIs, trends, and incident monitoring.
   - Enables business stakeholders to track urgent events and risks.

## Data Flow
1. Human input is sent via API Gateway.  
2. Lambda + Bedrock parses and processes input, producing structured JSON.  
3. JSON is stored in S3 for persistence.  
4. Athena queries the stored data.  
5. QuickSight dashboards provide analytics and insights.

## Notes
- The current setup is **prototype-level**, designed for demonstration and testing.  
- Could be expanded for production with retries, dead-letter queues, monitoring, alerting, and microservices separation (future work).  

