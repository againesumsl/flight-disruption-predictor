# FlightRisk AI - Model B
## Proposed AWS Cloud Architecture

### Objective
Deploy FlightRisk AI as a scalable, containerized
aviation reliability and material readiness application.

### AWS Infrastructure
- Amazon ECR: Docker image storage and versioning.
- Amazon ECS with Fargate: Container hosting.
- Application Load Balancer: Request distribution.
- ECS Service Auto Scaling: Dynamic container capacity.
- Amazon S3: Versioned machine learning artifacts.
- Amazon RDS PostgreSQL: Application and inventory data.
- Amazon CloudWatch: Monitoring, logging and alerts.
- AWS IAM: Access control and permissions.
- AWS Secrets Manager: Secure credential storage.
- GitHub Actions: Automated testing and deployment.

### Application Hosting
The FastAPI backend and HTML dashboard are packaged
within the same Docker container and hosted on ECS.

### Proposed Scaling Policy
- Minimum: 2 application containers.
- Maximum: 10 application containers.
- Target CPU utilization: 60%.
- Distribute incoming requests across healthy containers.
- Reduce container capacity when demand decreases.

### Blue-Green Deployment
Maintain separate blue and green environments.
Validate the candidate deployment before switching traffic.
Retain the previous environment for rollback.

### Model Governance
Maintain versioned model artifacts, evaluation metrics,
training data documentation and deployment records.

### Implementation Status
Docker containerization, traffic switching, rollback,
manual horizontal scaling and basic failover were
demonstrated locally using Docker and NGINX.

AWS infrastructure is proposed and has not been deployed.

Model B uses synthetic data and is intended for
educational decision support only.
