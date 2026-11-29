# FlightRisk AI - AWS Architecture

```mermaid
flowchart TD
    U[FlightRisk AI Users] --> ALB[Application Load Balancer]

    subgraph AWS[AWS Cloud]
        ALB --> B[Blue ECS Fargate Service]
        ALB -. Candidate Traffic .-> G[Green ECS Fargate Service]

        B --> A1[FastAPI and Dashboard]
        G --> A2[FastAPI and Dashboard]

        AS[ECS Service Auto Scaling] --> B
        AS --> G

        ECR[Amazon ECR] --> B
        ECR --> G

        A1 --> S3[Amazon S3 Model Artifacts]
        A2 --> S3

        A1 --> RDS[Amazon RDS PostgreSQL]
        A2 --> RDS

        A1 --> CW[Amazon CloudWatch]
        A2 --> CW

        IAM[AWS IAM] --> B
        IAM --> G

        SM[AWS Secrets Manager] --> B
        SM --> G
    end

    GH[GitHub Actions] --> ECR
    GH --> G
```

This architecture is proposed, not deployed.
Local deployment was demonstrated using Docker and NGINX.
