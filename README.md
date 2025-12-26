# 🚀 Docker + Kubernetes DevOps Project

## Overview
This project demonstrates a complete DevOps workflow:
Application → Docker → Kubernetes → CI/CD automation.

## Tech Stack
- Python (Flask)
- Docker
- Kubernetes (Minikube)
- GitHub Actions
- Trivy Security Scan

## Docker Usage
```bash
docker build -t my-devops-app:v1 .
docker run -p 5000:5000 my-devops-app:v1

