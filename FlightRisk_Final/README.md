# FlightRisk AI
### Integrated Aviation Operations & Supply Chain Intelligence

UMSL | INFSYS 6862 — Artificial Intelligence for Business Intelligence

## 1. Project Overview

FlightRisk AI is an integrated machine learning application designed to help aviation operations, maintenance, and supply chain professionals identify operational risks before they become disruptions.

The application connects three business questions:

- Is a scheduled flight at risk of disruption?
- Which aircraft components require additional attention?
- Are replacement materials available to support maintenance?

Rather than treating flight operations, maintenance, and supply chain management as independent functions, FlightRisk AI brings them together within a unified decision-support platform.

## 2. Business Applications

| User | Application |
|---|---|
| Airline Operations | Identify potentially disrupted flights |
| Maintenance Planning | Prioritize component reliability reviews |
| Supply Chain Management | Identify potential material shortages |
| Procurement | Review inventory and supplier scenarios |
| Fleet Management | Compare aircraft readiness indicators |
| Management | Evaluate operational risks across functions |

## 3. Machine Learning Models

### Model A — Flight Disruption Intelligence

Model A uses historical U.S. Department of Transportation Bureau of Transportation Statistics (BTS) flight records to predict cancellation or arrival delays of at least 15 minutes.

Input variables include:

- Airline
- Origin and destination airports
- Scheduled departure and arrival times
- Scheduled flight duration
- Distance
- Day of week
- Month

The development process evaluated four machine learning approaches:

- Logistic Regression
- Decision Tree
- Multilayer Perceptron (MLP)
- Deep Neural Network (DNN)

### Model A Evaluation

| Algorithm | ROC-AUC | Recall |
|---|---:|---:|
| Logistic Regression | 0.625 | 57.9% |
| Decision Tree | 0.642 | 6.7% |
| Improved MLP | 0.613 | 0.0% |
| Deep Neural Network | 0.631 | 22.9% |

Logistic regression provides an interpretable operational baseline and identified more disrupted flights at the evaluated classification thresholds.

The deployed model produces a disruption score, which should not be interpreted as a calibrated real-time probability.

### Model B — Aircraft Reliability and Material Readiness

Model B evaluates two separate 30-day operational risks:

1. Aircraft component failure
2. Material shortage

The research prototype uses synthetic aviation maintenance, inventory, and supplier data.

The application includes:

- 100 simulated aircraft
- 4,973 active component records
- 500 material positions
- 48 zero-stock material positions in the demonstration snapshot

Component reliability features include component age, aircraft family, mean time between failures, and aircraft utilization.

Material readiness features include inventory, open purchase orders, backorders, supplier lead times, and on-time delivery performance.

### Model B Evaluation

Logistic Regression, LightGBM, and MLP models were evaluated using chronological data partitions.

| Prediction Target | Selected Model | ROC-AUC | Average Precision |
|---|---|---:|---:|
| Component Failure | LightGBM | 0.743 | 0.090 |
| Material Shortage | Logistic Regression | 0.933 | 0.330 |

When prioritizing the highest-risk 10% of evaluation observations:

- 31.8% of component failures were captured.
- 71.2% of material shortages were captured.

These results demonstrate potential value for prioritizing limited operational review resources. They do not establish real-world performance.

## 4. Google Colab Development

The machine learning development process included:

1. Data collection and preparation
2. Exploratory data analysis
3. Feature engineering
4. Model training
5. Model comparison and evaluation
6. Risk prioritization
7. Operational scenario simulation
8. Model artifact export
9. REST API implementation
10. Application integration

Training notebooks are retained in the model_a/notebooks and model_b/notebooks directories.

Saved model artifacts allow the application to perform inference without retraining models during startup.

## 5. Integrated Application

The FlightRisk AI command center includes:

- Executive operations overview
- Independent flight disruption prediction
- Geographic flight route visualization
- Historical airline and airport analytics
- Flight schedule sensitivity analysis
- Integrated flight and aircraft readiness assessment
- Aircraft component reliability analysis
- Material readiness analysis
- Fleet intelligence
- Inventory and supplier scenario simulation
- Operational risk register
- Action center
- Model performance visualization
- Assessment reporting

The integrated assessment connects a flight prediction with a simulated aircraft assignment and matches its components to inventory records using part number and aircraft base.

The model estimates remain separate because they represent different outcomes and prediction horizons.

## 6. System Architecture

The application uses four Docker containers:

```mermaid
flowchart TD
    U[User / Web Browser] --> G[NGINX Gateway]
    G --> O[Integrated FastAPI Orchestrator]
    G --> A[Model A API]
    G --> B[Model B API]
    O --> A
    O --> B
    A --> C[Flight Model Artifacts]
    B --> D[Reliability and Shortage Models]
    B --> E[Fleet and Inventory Snapshot]
```

| Service | Responsibility |
|---|---|
| Gateway | Website hosting and request routing |
| Model A | Flight disruption inference |
| Model B | Reliability and material readiness |
| Orchestrator | Integrated assessment and operational data matching |

Separate containers preserve model-specific dependencies and support independent service development.

## 7. Installation

### Requirements

- Docker Desktop or Docker Engine with Docker Compose
- Internet access for the initial container build
- Modern web browser

Download or clone the repository and navigate to the FlightRisk_Final directory.

Start the application:

```bash
docker compose up --build -d
```

Verify the services:

```bash
docker compose ps
```

Open the command center:

http://localhost:8080

Stop the application:

```bash
docker compose down
```

If port 8080 is occupied, stop the previous application using that port before starting FlightRisk AI.

## 8. REST API and Testing

The backend uses FastAPI to expose prediction and operational data services.

The API architecture supports:

- Input validation
- Feature preprocessing
- Model inference
- JSON responses
- Health checks
- Interactive API documentation
- Integrated assessment requests

Automated API tests are included in the project.

The standalone Model B API passed four automated tests covering fleet records, reports, validation, and live predictions.

The integrated four-container application was successfully started locally and demonstrated through the web interface.

A fresh-download reproduction test and comprehensive final integration testing remain recommended.

## 9. Scalability

The containerized architecture supports horizontal scaling through multiple prediction service instances.

A standalone Model B demonstration used NGINX to distribute requests across two service replicas. Manual replica shutdown and recovery were also demonstrated.

This demonstrates the underlying scaling and routing approach. Automated scaling and production load testing have not been implemented.

## 10. Blue-Green Deployment

The standalone Model B deployment demonstrated:

1. Running a blue service instance.
2. Starting a separate green instance.
3. Checking service health.
4. Switching NGINX traffic to green.
5. Rolling traffic back to blue.

The demonstration used equivalent image versions to validate routing and rollback mechanics.

A production implementation would additionally require distinct release artifacts, automated regression tests, monitoring, and controlled traffic switching.

## 11. Proposed AWS Cloud Architecture

```mermaid
flowchart TD
    U[Users] --> ALB[Application Load Balancer]
    ALB --> ECS[Amazon ECS Fargate]
    ECS --> A[Model A Service]
    ECS --> B[Model B Service]
    ECS --> O[Orchestration Service]
    ECR[Amazon ECR] --> ECS
    S3[Amazon S3 Model Artifacts] --> ECS
    ECS --> RDS[Amazon RDS]
    ECS --> CW[Amazon CloudWatch]
    GH[GitHub Actions - Proposed CI/CD] --> ECR
```

The proposed architecture includes:

- Amazon ECS Fargate for container hosting
- Application Load Balancer for traffic distribution
- ECS Service Auto Scaling for demand-based capacity
- Amazon ECR for versioned container images
- Amazon S3 for model artifact storage
- Amazon RDS for operational application data
- Amazon CloudWatch for monitoring and logging
- IAM and Secrets Manager for access and credential management
- GitHub Actions for proposed automated deployment

AWS deployment is an architectural proposal, not an implemented cloud environment.

## 12. GitHub Collaboration

The repository preserves individual model development and integrated application contributions.

The final-integration branch contains the unified application for team review before merging into main.

The project uses GitHub to support version control, collaboration, documentation, and reproducibility.

## 13. Limitations and Responsible Use

- Model A uses historical flight records rather than live operational feeds.
- Model B uses synthetic maintenance and inventory data.
- Aircraft assignments are hypothetical.
- Model B evaluation uses a reused holdout with correlated observations.
- Notebook evaluation results are not a fresh evaluation of every deployed artifact.
- Scenario results represent model sensitivity, not causal effects.
- Flight disruption, component failure, and shortage scores are not combined into a single probability.
- Production security, automated scaling, and cloud deployment require additional development.

FlightRisk AI is an educational research prototype intended for human decision support. It must not be used to determine aircraft airworthiness, authorize dispatch, or replace certified maintenance procedures.

## 14. Conclusion

FlightRisk AI demonstrates an end-to-end machine learning engineering workflow, connecting data preparation, model development, evaluation, API deployment, containerization, and business intelligence within a unified aviation operations application.

The project illustrates how predictive analytics can support proactive operational planning, maintenance prioritization, and supply chain readiness.

