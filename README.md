# RCA Agent for SRE in Financial Services

**AI-Driven OpenShift Operations Copilot & RCA Engine**

An intelligent, multi-agent platform that helps SRE engineers perform root cause analysis, cluster diagnostics, upgrade planning, ETCD troubleshooting, and networking debugging through conversational AI.

## 🎯 Overview

This platform acts as a conversational SRE assistant that leverages:
- **Multiple specialized agents** (Diagnostic, Remediation, Policy & Guardrails, Anomaly Detection)
- **Real-time observability** (Prometheus, Loki, Grafana)
- **LLM-powered reasoning** (Llama3 / Mistral)
- **Vector search** (Milvus / OpenSearch)
- **Event streaming** (Kafka)
- **Container orchestration** (OpenShift on Kubernetes)

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Technologies](#technologies)
- [Features](#features)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Examples](#examples)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [License](#license)

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    Enterprise Users (SRE Engineers)             │
└────────────┬────────────────────────────────────────────────────┘
             │
     ┌───────▼────────────┐
     │  Agent Orchestrator │
     │  (LangChain / ADK)  │
     └────────┬────────────┘
              │
    ┌─────────┼─────────────┬──────────────────┐
    │         │             │                  │
┌───▼──┐ ┌───▼──┐ ┌───────▼──┐ ┌───────────┐
│Query │ │Diag- │ │Remediation│ │ Anomaly  │
│Agent │ │nostic│ │  Agent    │ │Detection │
│      │ │Agent │ │           │ │  Agent   │
└──────┘ └──┬───┘ └───────┬───┘ └────┬─────┘
             │            │          │
    ┌────────▼───────────▼──────────▼──────────┐
    │      RAG Context Engine                   │
    │  (Vector DB: Milvus / OpenSearch)        │
    └────────┬────────────────────────────────┘
             │
    ┌────────▼────────────────────────────────┐
    │  Data Collection & Observability         │
    │  ┌──────────┐ ┌──────┐ ┌──────────┐    │
    │  │Prometheus│ │ Loki │ │ Grafana  │    │
    │  └──────────┘ └──────┘ └──────────┘    │
    │  ┌──────────────────────────────────┐   │
    │  │    Kafka Event Stream             │   │
    │  └──────────────────────────────────┘   │
    └─────────┬───────────────────────────────┘
              │
    ┌─────────▼──────────────────────────────┐
    │  OpenShift Cluster                      │
    │  ┌─────────────────────────────────┐   │
    │  │ Kubernetes API Server           │   │
    │  ├─────────────────────────────────┤   │
    │  │ Operators / Application Pods    │   │
    │  ├─────────────────────────────────┤   │
    │  │ ETCD (etcd-operator)            │   │
    │  └─────────────────────────────────┘   │
    └─────────────────────────────────────────┘
```

## 🛠️ Technologies

| Layer | Technology |
|-------|----------|
| Container Platform | OpenShift (Kubernetes-based) |
| Observability | Prometheus, Loki, Grafana |
| Event Streaming | Kafka |
| API Framework | FastAPI (Python) |
| Programming Language | Python 3.10+ |
| AI Orchestration | LangChain / Azure ADK |
| Vector Database | Milvus / OpenSearch |
| LLM | Llama3 / Mistral (Self-hosted) |
| CI/CD | GitOps + ArgoCD |
| Package Management | Helm |

## ✨ Features

✅ **Root Cause Analysis** - Correlate metrics, logs, and events  
✅ **Cluster Diagnostics** - Real-time health assessment  
✅ **Upgrade Planning** - Safe upgrade workflows  
✅ **ETCD Troubleshooting** - Distributed consensus debugging  
✅ **Network Debugging** - CNI and service mesh diagnostics  
✅ **Policy Enforcement** - Automated guardrails and compliance checks  
✅ **Conversational Interface** - Natural language queries  
✅ **Multi-Tenant Support** - Namespace isolation  
✅ **Audit Logging** - Full request traceability  
✅ **RAG Integration** - Similar incident retrieval  
✅ **Automated Remediation** - Safe, policy-driven fixes  

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- Docker & Docker Compose (optional)
- kubectl or oc CLI
- OpenShift 4.10+ or Kubernetes 1.24+

### Local Development (5 minutes)

```bash
# Clone repository
git clone https://github.com/payamdsp/RCA-Agent-for-SRE-in-Financial-Services.git
cd RCA-Agent-for-SRE-in-Financial-Services

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env

# Start FastAPI server
uvicorn app.main:app --reload

# Test API in another terminal
curl http://localhost:8000/health
```

**Expected Output:**
```json
{
  "status": "healthy",
  "service": "rca-agent",
  "version": "1.0.0",
  "environment": "development"
}
```

## 📦 Installation

### Option 1: Docker

```bash
docker build -t payamdsp/rca-agent:latest .
docker run -p 8000:8000 --env-file .env payamdsp/rca-agent:latest
```

### Option 2: Docker Compose (includes all services)

```bash
docker-compose up -d
echo "RCA Agent: http://localhost:8000"
echo "Prometheus: http://localhost:9090"
echo "Grafana: http://localhost:3000"
echo "Milvus: http://localhost:19530"
echo "Kafka: localhost:9092"
```

### Option 3: Kubernetes with Helm

```bash
# Add Helm repository
helm repo add rca-agent ./helm
helm repo update

# Install on Kubernetes
helm install rca-agent rca-agent/rca-agent \
  --namespace rca-system \
  --create-namespace \
  --values helm/values.yaml

# Verify deployment
kubectl get pods -n rca-system
kubectl port-forward -n rca-system svc/rca-agent-service 8000:8000
```

### Option 4: OpenShift

```bash
oc new-project rca-system

helm install rca-agent rca-agent/rca-agent \
  --namespace rca-system \
  --values helm/values-openshift.yaml

oc get routes -n rca-system
```

## ⚙️ Configuration

Create `.env` file based on `.env.example`:

```bash
# FastAPI
FASTAPI_ENV=production
FASTAPI_LOG_LEVEL=INFO
API_KEY=your-secure-api-key

# LLM Configuration
LLM_PROVIDER=ollama  # or 'azure', 'openai'
LLM_MODEL=mistral
LLM_ENDPOINT=http://localhost:11434
LLM_TEMPERATURE=0.2

# Vector Database
VECTORDB_TYPE=milvus
VECTORDB_HOST=milvus-service
VECTORDB_PORT=19530

# Kafka
KAFKA_BOOTSTRAP_SERVERS=kafka-broker:9092
KAFKA_CONSUMER_GROUP=rca-agent

# Prometheus
PROMETHEUS_URL=http://prometheus:9090

# Loki
LOKI_URL=http://loki:3100

# Kubernetes
KUBECONFIG=/path/to/kubeconfig
K8S_NAMESPACE=default

# PostgreSQL
DATABASE_URL=postgresql://user:password@postgres:5432/rca_agent
```

## 🔧 Usage

### API Overview

```bash
# Health check (no auth required)
curl -X GET http://localhost:8000/health

# Analyze pod crashes
curl -X POST http://localhost:8000/api/v1/analysis/analyze \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Why are pods in namespace payments crashing?",
    "namespace": "payments",
    "time_range": "1h"
  }'

# Get cluster diagnostics
curl -X POST http://localhost:8000/api/v1/diagnostics/cluster \
  -H "Authorization: Bearer YOUR_API_KEY"

# Apply remediation
curl -X POST http://localhost:8000/api/v1/remediation/apply \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{"analysis_id": "uuid", "dry_run": false}'
```

## 📚 API Endpoints

### Analysis Endpoints

**POST** `/api/v1/analysis/analyze`
- Trigger RCA workflow
- Returns root cause, evidence, and recommendations

**GET** `/api/v1/analysis/{analysis_id}`
- Retrieve analysis results

**POST** `/api/v1/analysis/{analysis_id}/remediate`
- Apply recommended fixes

### Diagnostics Endpoints

**POST** `/api/v1/diagnostics/cluster`
- Get cluster health snapshot

**POST** `/api/v1/diagnostics/etcd`
- ETCD cluster diagnostics

**POST** `/api/v1/diagnostics/networking`
- Network and CNI diagnostics

### Remediation Endpoints

**POST** `/api/v1/remediation/apply`
- Execute remediation action

**GET** `/api/v1/remediation/history`
- View remediation history

## 📝 Examples

### Example 1: Pod Crash Analysis

```bash
curl -X POST http://localhost:8000/api/v1/analysis/analyze \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "query": "Why are pods in namespace payments crashing?",
    "namespace": "payments",
    "include_events": true,
    "include_logs": true
  }'
```

**Response:**
```json
{
  "analysis_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "completed",
  "root_causes": [
    {
      "category": "memory",
      "description": "OOM Kill - Memory limit: 512MB, Used: 640MB",
      "confidence": 0.95,
      "evidence": [
        "Pod eviction event at 14:32 UTC",
        "Memory spike to 640MB",
        "Deployment v2.1.0 known memory leak"
      ]
    }
  ],
  "recommendations": [
    {
      "action_id": "action-1",
      "title": "Increase Memory Limit",
      "description": "Increase memory limit from 512MB to 1.5GB",
      "severity": "high",
      "steps": [
        "Edit deployment payments-svc",
        "Update resources.limits.memory to 1.5Gi",
        "Apply changes"
      ],
      "automation_available": true
    }
  ]
}
```

### Example 2: ETCD Diagnostics

```bash
curl -X POST http://localhost:8000/api/v1/diagnostics/etcd \
  -H "Authorization: Bearer $API_KEY"
```

**Response:**
```json
{
  "cluster_health": "healthy",
  "members": [
    {
      "name": "etcd-0",
      "status": "healthy",
      "db_size_mb": 45.2,
      "leader": true
    }
  ],
  "performance": {
    "avg_commit_duration_ms": 12.3,
    "avg_apply_duration_ms": 8.5
  }
}
```

## 🚀 Deployment

### OpenShift Deployment

```bash
# Using Helm
helm repo add rca https://payamdsp.github.io/rca-agent
helm repo update

helm install rca-agent rca/rca-agent \
  --namespace rca-system \
  --create-namespace \
  -f helm/values-openshift.yaml

# Verify
oc get pods -n rca-system
oc get route -n rca-system
```

### GitOps Deployment with ArgoCD

```bash
kubectl apply -f argocd/rca-agent-application.yaml
```

## 🔐 Security

- API Key authentication on all endpoints
- RBAC integration with Kubernetes/OpenShift
- Network policies for pod communication
- Encrypted connections to external services
- Audit logging of all analysis and remediation actions
- TLS/SSL support for all communications

## 🧪 Testing

```bash
# Run unit tests
pytest tests/

# With coverage
pytest --cov=app tests/

# Integration tests
pytest tests/integration/

# E2E tests
pytest tests/e2e/
```

## 📖 Documentation

- [API Documentation](docs/API.md)
- [Architecture Deep Dive](docs/ARCHITECTURE.md)
- [Agent Design](docs/AGENTS.md)
- [Deployment Guide](docs/DEPLOYMENT.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Contributing Guidelines](CONTRIBUTING.md)

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

MIT License - see LICENSE file for details

---

**Maintained by:** Payam D. Sharifi  
**Email:** [contact@example.com](mailto:contact@example.com)  
**Issues:** [GitHub Issues](https://github.com/payamdsp/RCA-Agent-for-SRE-in-Financial-Services/issues)  
**Discussions:** [GitHub Discussions](https://github.com/payamdsp/RCA-Agent-for-SRE-in-Financial-Services/discussions)  
**Website:** [RCA Agent Docs](https://payamdsp.github.io/rca-agent/)
