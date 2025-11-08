# k8s-usage

Practical Kubernetes usage guide for developers and DevOps engineers. A hands-on example demonstrating microservices deployment, service communication, and persistent storage in Kubernetes.

## Overview

This project demonstrates a microservices architecture with 4 independent services for employee management:
- **empl-cre** - Create employees
- **empl-del** - Delete employees  
- **empl-upd** - Update employees
- **empl-get** - Get employees

All services share a persistent volume for data storage and communicate via Kubernetes Services.

## Project Structure

```
k8s-usage/
├── empl_cre/          # Create service
├── empl_del/          # Delete service
├── empl_upd/          # Update service
├── empl_get/          # Get service
├── scripts/           # Build and deployment scripts
│   ├── build-images.sh
│   ├── deploy.sh
│   └── start-services.sh
├── template/          # Frontend template
│   └── index.html
└── storage.yaml       # PersistentVolumeClaim
```

## Quick Start

### 1. Build Docker Images

```bash
./scripts/build-images.sh
```

### 2. Deploy to Kubernetes

```bash
./scripts/deploy.sh
```

This script will:
- Load images into minikube
- Create persistent storage
- Deploy all services
- Wait for pods to be ready

### 3. Start Port Forwarding

```bash
./scripts/start-services.sh
```

### 4. Open Frontend

Open `template/index.html` in your browser.

## Manual Deployment

```bash
# Load images to minikube
docker save empl-cre:latest empl-del:latest empl-upd:latest empl-get:latest | minikube image load -

# Create storage
kubectl apply -f storage.yaml

# Deploy services
kubectl apply -f empl_cre/
kubectl apply -f empl_del/
kubectl apply -f empl_upd/
kubectl apply -f empl_get/
```

## Updating Services

After code changes:

```bash
# Rebuild images
./scripts/build-images.sh

# Reload to minikube
docker save empl-cre:latest empl-del:latest empl-upd:latest empl-get:latest | minikube image load -

# Restart deployments
kubectl rollout restart deployment empl-cre empl-del empl-upd empl-get
```

## Useful Commands

```bash
# Check status
kubectl get pods
kubectl get services

# View logs
kubectl logs -l app=empl-get --tail=50

# Check data in volume
kubectl exec -it <pod-name> -- cat /data/employees.json

# Clean up
kubectl delete -f storage.yaml
kubectl delete -f empl_cre/ -f empl_del/ -f empl_upd/ -f empl_get/
```

## Technologies

- **Backend**: Python, FastAPI
- **Containerization**: Docker
- **Orchestration**: Kubernetes (minikube)
- **Storage**: PersistentVolumeClaim
- **Frontend**: HTML, JavaScript
