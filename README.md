# Link Health Checker — DevOps Portfolio Project

A minimal Python/Flask app wrapped in a production-grade DevOps infrastructure.
The app itself checks if URLs are up or down. Everything around it is the project.

---

## Architecture

```
GitHub Push
    │
    ▼
┌─────────────────────────────────────────┐
│         GitHub Actions CI/CD            │
│  ┌──────────┐ ┌──────────┐ ┌────────┐  │
│  │  Test    │►│  Build   │►│ Deploy │  │
│  │ (pytest) │ │ + Trivy  │ │  k8s  │  │
│  └──────────┘ └──────────┘ └────────┘  │
└─────────────────────────────────────────┘
                     │
                     ▼
        ┌────────────────────────┐
        │   AWS EKS (Terraform)  │
        │  ┌─────┐  ┌─────┐     │
        │  │ Pod │  │ Pod │     │  ← Rolling deploys, HPA
        │  └─────┘  └─────┘     │
        └────────────────────────┘
                     │
                     ▼
        ┌────────────────────────┐
        │  Prometheus + Grafana  │  ← Metrics & dashboards
        └────────────────────────┘
```

---

## Tech Stack

| Layer          | Tool                          |
|----------------|-------------------------------|
| App            | Python / Flask                |
| Container      | Docker (non-root, health check)|
| Orchestration  | Kubernetes (EKS via Terraform)|
| CI/CD          | GitHub Actions                |
| Security scan  | Trivy (image vulnerability)   |
| IaC            | Terraform                     |
| Monitoring     | Prometheus + Grafana + cAdvisor|

---

## Quick Start (local)

**Prerequisites:** Docker, Docker Compose, Make

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/link-health-checker
cd link-health-checker

# Run tests
make test

# Start the full stack locally
make run
```

Open:
- App → http://localhost:5000/check
- Prometheus → http://localhost:9090
- Grafana → http://localhost:3000 (admin / admin123)

---

## CI/CD Pipeline

Every push to `main` triggers 3 stages:

1. **Test** — pytest runs all unit tests; pipeline fails if any test fails
2. **Build & Scan** — Docker image built, then scanned with Trivy for HIGH/CRITICAL CVEs; pipeline fails if vulnerabilities found; image pushed to GHCR
3. **Deploy** — `kubectl apply` rolls out the new image to EKS with zero-downtime rolling update

Pull requests only run stages 1 and 2 (no deploy).

---

## Infrastructure (Terraform)

Provisions on AWS:
- VPC with public/private subnets across 2 AZs
- NAT Gateway for outbound traffic from private subnets
- EKS cluster (Kubernetes 1.30) with managed node group (t3.small × 2)
- Remote state stored in S3

```bash
# Dry run — see what will be created
make infra-plan

# Create the infrastructure (~10 min)
make infra-apply
```

---

## Kubernetes Features

- **Rolling updates** — zero downtime on deploy (`maxUnavailable: 0`)
- **HPA** — auto-scales pods 2→5 based on CPU usage
- **Liveness & readiness probes** — k8s restarts unhealthy pods automatically
- **Resource limits** — CPU and memory bounded per pod
- **Non-root security context** — container runs as user 1000

---

## Monitoring

Grafana dashboards available after `make run`:

- Container CPU & memory usage (via cAdvisor)
- HTTP request rate and latency (via Prometheus)
- Pod health status

---

## GitHub Actions Secrets Required

| Secret        | Description                          |
|---------------|--------------------------------------|
| `KUBECONFIG`  | Base64-encoded kubeconfig for EKS    |

---

## CV Description

> Built an end-to-end DevOps platform for a containerized Flask application.
> Implemented a 3-stage GitHub Actions pipeline (test → build/scan → deploy)
> with Trivy security scanning blocking vulnerable images before release.
> Provisioned AWS EKS infrastructure using Terraform (VPC, subnets, managed
> node group). Configured Kubernetes with rolling deployments, HPA auto-scaling,
> liveness/readiness probes, and non-root security contexts. Set up Prometheus
> and Grafana for container-level observability.
