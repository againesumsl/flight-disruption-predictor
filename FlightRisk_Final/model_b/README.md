# FlightRisk AI — Model B

## Aviation Reliability and Supply Chain Intelligence

FlightRisk AI Model B is a machine learning decision-support
prototype integrating aircraft component reliability,
material readiness, and aviation supply chain risk.

## Core Capabilities

- 30-day component failure risk prediction
- 30-day material shortage risk prediction
- Aircraft reliability monitoring
- Material readiness assessment
- Integrated risk register
- Scenario analysis
- Model performance reporting
- Interactive web dashboard
- REST API with input validation

## Run Locally

Requires Python 3.11.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -v
python -m uvicorn dashboard:app --host 127.0.0.1 --port 8000
```

Dashboard: http://localhost:8000

API documentation: http://localhost:8000/docs

Health check: http://localhost:8000/health

## Docker Deployment

```bash
BUILDX_GIT_INFO=false docker build -t flightrisk-model-b:2.1 .
docker run --rm -p 127.0.0.1:8002:8000 flightrisk-model-b:2.1
```

Containerized dashboard: http://localhost:8002

## Engineering Implementation

The following capabilities were demonstrated locally:

- Docker image creation and container execution
- REST API health checks
- Multiple application containers
- NGINX reverse proxy
- Blue-green traffic switching
- Deployment rollback
- Manual horizontal scaling
- Round-robin load balancing
- Basic failover and container recovery

Blue-green deployment was demonstrated using identical
application images with different version tags.

## Automated Testing

Final local test run: November 28, 2026.

- Fleet data retrieval: PASSED
- Report retrieval: PASSED
- Input validation: PASSED
- Live model predictions: PASSED

Result: 4 passed, 0 failed, 1 deprecation warning.

## Proposed AWS Architecture

The proposed production architecture includes:

- Amazon ECS with AWS Fargate
- Application Load Balancer
- ECS Service Auto Scaling
- Amazon Elastic Container Registry
- Amazon S3
- Amazon RDS PostgreSQL
- Amazon CloudWatch
- AWS IAM
- AWS Secrets Manager
- GitHub Actions

Architecture documentation and diagrams are located
in the architecture directory.

AWS infrastructure has not been deployed.

## Project Structure

- app.py: REST API and model inference
- dashboard.py: Dashboard application server
- FlightRisk_Dashboard.html: Interactive user interface
- artifacts/: Serialized models and analytical reports
- deployment/: NGINX deployment configurations
- architecture/: Proposed AWS architecture
- documentation/: Engineering verification records
- test_app.py: Automated API tests
- Dockerfile: Container configuration
- requirements.txt: Python dependencies

## Model Governance and Limitations

Model B uses synthetic aviation data and is intended
for educational decision support only.

The original serialized model artifacts are unchanged.
Load only trusted joblib files. The serialized models
require scikit-learn 1.6.1.

The 2025 holdout was reused, and snapshot observations
are correlated. Input validation enforces basic bounds
rather than full training-distribution support.

The integrated risk register matches local part and hub
risks; it does not calculate joint event probabilities.

Scenario analysis represents model sensitivity rather
than causal estimates.

No production authentication, security validation,
automatic scaling, or production-scale performance
testing has been implemented.

Model A is maintained separately.

This application must not be used for real aircraft
maintenance, airworthiness, or dispatch decisions.
