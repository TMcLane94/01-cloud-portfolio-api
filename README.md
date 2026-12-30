# 01-cloud-portfolio-api

![AWS](https://img.shields.io/badge/AWS-Serverless%20%26%20Edge-232F3E?logo=amazonaws&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![IaC](https://img.shields.io/badge/IaC-AWS%20SAM-FF9900?logo=amazonwebservices&logoColor=white)
![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions%20OIDC-2088FF?logo=githubactions&logoColor=white)

> **Part 1 of 3** in the **Smart Factory Predictive Maintenance Platform** — establishing the serverless ingestion API, DynamoDB asset state store (`PlantAssetStatus`), and live S3/CloudFront dashboard underneath the downstream event-driven alerting engine.

---

## Architecture Overview

```text
Simulated PLC / Sensor Telemetry
        │
        ▼
Amazon API Gateway
        │
        ▼
AWS Lambda (Python / boto3)
        │
        ▼
Amazon DynamoDB (PlantAssetStatus)
        │
        ▼
Live Status Dashboard (Amazon S3 + CloudFront)
```

---

## Smart Factory Series

| Part | Repository | Role in Platform | Status |
| :--- | :--- | :--- | :--- |
| **Part 1** | **`01-cloud-portfolio-api`** *(this repo)* | Serverless ingestion API, DynamoDB state store (`PlantAssetStatus`), and live CloudFront dashboard | Complete |
| **Part 2** | [`02-iiot-event-dispatcher`](https://github.com/TMcLane94/02-iiot-event-dispatcher) | EventBridge (`SmartFactoryBus`), SNS, SQS DLQ fault handling, and tiered alerting | Complete |
| **Part 3** | `03-bedrock-predictive-maintenance` | AWS IoT Core MQTT ingestion, anomaly detection, and Amazon Bedrock AI triage | In Progress |

---

## Key Features

* **Serverless Ingestion & Read API** — Amazon API Gateway paired with Python (`boto3`) AWS Lambda functions to handle machine telemetry updates and asset status queries with zero server management.
* **NoSQL State Modeling** — Amazon DynamoDB table (`PlantAssetStatus`) storing current machine health states, asset IDs (e.g., `CNC-MILL-01`), and timestamps for low-latency lookups.
* **Static Edge Hosting** — Live status dashboard hosted on Amazon S3 and delivered globally via Amazon CloudFront.
* **Infrastructure as Code (IaC)** — Provisioned reproducibly with AWS SAM / CloudFormation (`template.yaml`).
* **Keyless CI/CD** — Automated deployments through GitHub Actions using OIDC—no hardcoded AWS IAM access keys.

---

## Tech Stack

| Layer | Services & Tools |
| :--- | :--- |
| **API & Compute** | Amazon API Gateway, AWS Lambda (Python, `boto3`) |
| **Data Store** | Amazon DynamoDB (`PlantAssetStatus`) |
| **Frontend & Edge** | Amazon S3, Amazon CloudFront |
| **IaC & CI/CD** | AWS SAM / CloudFormation, GitHub Actions (OIDC) |

---

## Repository Structure

```text
01-cloud-portfolio-api/
├── .github/workflows/     # GitHub Actions OIDC deployment workflow
├── src/                   # Python Lambda handler(s)
├── frontend/              # Static dashboard assets (S3 / CloudFront)
├── template.yaml          # AWS SAM infrastructure definition
├── .gitignore             # Excludes samconfig.toml, .aws-sam/, .env
└── README.md
```

---

## Deployment

### Prerequisites
* AWS CLI configured locally (or via AWS CloudShell)
* AWS SAM CLI
* Python 3.x

### Build & Deploy
```bash
sam build
sam deploy --guided
```
> Keep `samconfig.toml` and `.aws-sam/` listed in `.gitignore` so deployment-specific account details are never pushed to GitHub.

### Cleanup
```bash
sam delete
```

---

## Security Hygiene

* No AWS account IDs, access keys, webhook tokens, or live API Gateway invoke URLs are hardcoded in this repository.
* Automated CI/CD deploys using short-lived credentials via GitHub Actions OIDC.

---

## Author

**Tevin McLane** — Maintenance Engineering Technician transitioning into AWS Cloud & IIoT Engineering  
GitHub: [@TMcLane94](https://github.com/TMcLane94)
