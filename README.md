# 🏭 Industrial IoT Monitoring Dashboard

![Azure](https://img.shields.io/badge/Microsoft-Azure-0078D4?style=for-the-badge&logo=microsoftazure)
![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED?style=for-the-badge&logo=docker)
![Python](https://img.shields.io/badge/Python-Backend-3776AB?style=for-the-badge&logo=python)
![React](https://img.shields.io/badge/React-Frontend-61DAFB?style=for-the-badge&logo=react)

## 🚀 Project Overview

A containerized Industrial IoT Monitoring Dashboard designed
to monitor industrial equipment and process telemetry data
using Azure Event Hubs, Python, React and Docker Compose.

## 🏗️ Solution Architecture

```mermaid
flowchart TD
    A[Industrial IoT Producer] --> B[Azure Event Hubs]
    B --> C[Python Consumer]
    C --> D[Database]
    D --> E[Python Backend API]
    E --> F[React Monitoring Dashboard]
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Azure Event Hubs | IoT telemetry ingestion |
| Python | Backend and data processing |
| React | Monitoring dashboard |
| Docker | Application containerization |
| Docker Compose | Multi-container management |
| GitHub | Source code management |
| REST API | Application communication |

## 🔐 Security Practices

- Environment-based credential management
- No hardcoded credentials intended
- Separation of frontend and backend services
- Sensitive configuration excluded from source control

## 🐳 Docker Deployment

Configure the required environment variables before deployment.

```bash
docker compose up -d --build
docker compose ps
```

Frontend: http://localhost:5173

Backend: http://localhost:5000

## 📈 Project Objectives

- Industrial equipment monitoring
- IoT telemetry processing
- Containerized application deployment
- Scalable cloud integration
- DevOps automation readiness

## 🔮 Future Enhancements

- GitHub Actions CI/CD
- Kubernetes orchestration
- Infrastructure provisioning using Terraform
- Azure cloud deployment
- Advanced monitoring and alerting

## 👩‍💻 Author

**Laxmipriya Pradhan**

Azure Cloud | DevOps | Infrastructure | Docker | Terraform

[GitHub Profile](https://github.com/laxmipriyapradhan333-netizen)
## 📊 Industrial IoT Dashboard Preview

![Dashboard](screenshots/dashboard.png)

## 🔗 Professional Portfolio

- [LinkedIn — Laxmipriya Pradhan](https://www.linkedin.com/in/laxmipriya-pradhan-243853143/)
- [GitHub Portfolio](https://github.com/laxmipriyapradhan333-netizen)
