# 🏥 PayerNet AI – MCP-Based Healthcare Insurance Operations Platform

An enterprise-grade **AI-powered Healthcare Insurance Operations Platform** built using **Model Context Protocol (MCP)**, **Amazon Bedrock**, **Retrieval-Augmented Generation (RAG)**, and **AWS**. The platform automates prior authorization and claims processing by orchestrating multiple specialized AI services while keeping a **Human-in-the-Loop (HITL)** responsible for final approval decisions.

---

# 🚀 Project Overview

Healthcare insurance companies receive thousands of prior authorization requests and insurance claims every day. Processing these requests requires verifying member eligibility, validating provider networks, reviewing insurance policies, assessing fraud risk, and obtaining human approval before making final decisions.

Traditionally, these tasks are performed manually across multiple disconnected systems, resulting in slow processing times and operational inefficiencies.

PayerNet AI solves this problem by providing a centralized AI-powered insurance operations platform that:

* Verifies member eligibility using a dedicated MCP service.
* Validates provider network participation.
* Retrieves insurance policy documents using Amazon Bedrock Knowledge Bases.
* Uses Claude to generate policy-aware AI recommendations.
* Detects potential fraud, waste, and abuse.
* Routes high-risk cases through a Human-in-the-Loop approval workflow.
* Stores complete audit trails and decision history for compliance.

---

# ✨ Features

* 🏥 Multi-service MCP architecture
* 🤖 AI-powered Prior Authorization Processing
* 📄 AI-assisted Claims Processing
* 📚 Retrieval-Augmented Generation (RAG)
* 🧠 Amazon Bedrock Knowledge Base integration
* 👨‍⚕️ Human-in-the-Loop approval workflow
* 🔍 Fraud, Waste & Abuse detection
* 🏥 Member Eligibility Verification
* 👨‍⚕️ Provider Network Validation
* 📊 Streamlit Operations Dashboard
* 📝 Decision History
* 📋 Audit Trail
* 🐳 Dockerized Microservices
* ☁️ AWS ECS Fargate Deployment
* 🔐 IAM-based secure AWS access
* 📈 CloudWatch centralized logging

---

# 🏗 Architecture

```
                          Streamlit Dashboard
                                   │
                                   ▼
                     Application Load Balancer
                                   │
                                   ▼
                      FastAPI Orchestrator API
                                   │
      ┌──────────────┬──────────────┬──────────────┬──────────────┐
      ▼              ▼              ▼              ▼              ▼
 Eligibility     Provider      PriorAuth      Claims MCP      Fraud MCP
     MCP            MCP            MCP
      │              │              │              │              │
      └──────────────┴──────────────┴──────────────┴──────────────┘
                                   │
                                   ▼
                        Human Review MCP
                                   │
                                   ▼
                     PostgreSQL (Amazon RDS)
                                   │
                                   ▼
                 Amazon Bedrock Knowledge Base
                                   │
                                   ▼
                Insurance Policy PDFs (Amazon S3)
                                   │
                                   ▼
                     Claude AI Recommendation Engine
```

---

# 🧠 AI Workflow

1. A prior authorization or claim request is submitted through the Streamlit dashboard.
2. The FastAPI orchestrator coordinates the complete workflow.
3. Eligibility MCP verifies member insurance coverage.
4. Provider MCP validates provider network participation.
5. Amazon Bedrock Knowledge Base retrieves relevant insurance policy documents.
6. Claude analyzes the retrieved policy context and generates an AI recommendation.
7. Fraud MCP evaluates fraud, waste, and abuse risk.
8. Human Review MCP creates a review task for high-risk cases.
9. Final decisions and audit logs are stored in PostgreSQL.

---

# 🏥 MCP Services

### Eligibility MCP

* Member eligibility verification
* Insurance coverage validation
* Coverage status retrieval

### Provider MCP

* Provider network verification
* In-network / Out-of-network validation

### Prior Authorization MCP

* Medical necessity evaluation
* Policy-based authorization recommendations

### Claims MCP

* Claim adjudication
* Coverage validation
* Payment recommendation

### Fraud MCP

* Fraud detection
* Waste & Abuse analysis
* Risk scoring

### Human Review MCP

* Review queue management
* Human approval workflow
* Supervisor comments
* Audit trail

---

# 🤖 Example AI Recommendations

* Approve Prior Authorization
* Deny Prior Authorization
* Additional Clinical Documentation Required
* Approve Claim
* Reject Claim
* Route to Human Reviewer
* High Fraud Risk Detected

---

# 👨‍⚕️ Human-in-the-Loop Approval

The AI never makes the final insurance decision autonomously.

Instead, every recommendation can be routed to a human reviewer who can:

* ✅ Approve recommendation
* ❌ Reject recommendation
* 💬 Add reviewer comments

This ensures transparency, regulatory compliance, and safe AI-assisted decision making.

---

# ⚙️ Technology Stack

### Backend

* Python
* FastAPI
* SQLAlchemy
* PostgreSQL
* Pydantic

### AI

* Amazon Bedrock
* Claude
* Amazon Bedrock Knowledge Bases
* Retrieval-Augmented Generation (RAG)
* Model Context Protocol (MCP)

### Frontend

* Streamlit
* Pandas

### Cloud

* Amazon ECS Fargate
* Amazon RDS PostgreSQL
* Amazon ECR
* Amazon S3
* Amazon Bedrock
* Application Load Balancer
* CloudWatch
* IAM
* Service Connect

### DevOps

* Docker
* Docker Compose
* Git
* GitHub

---

# 📁 Project Structure

```
payernet-ai/

├── backend/
├── streamlit/
├── eligibility-mcp/
├── provider-mcp/
├── priorauth-mcp/
├── claims-mcp/
├── fraud-mcp/
├── human-review-mcp/
│
├── docker-compose.yml
├── .env.example
├── README.md
└── .gitignore
```

---

# ▶️ Running Locally

Clone the repository

```bash
git clone https://github.com/AvissSurisetty/PayerNet-AI.git
cd PayerNet-AI
```

Create a Python virtual environment

```bash
python -m venv .venv
```

Activate the environment

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Configure AWS credentials (required for Amazon Bedrock)

```bash
aws configure
```

Start all services

```bash
docker compose up --build
```

Access the applications

**Streamlit Dashboard**

```
http://localhost:8501
```

**FastAPI Swagger**

```
http://localhost:8080/docs
```

---

# ☁️ AWS Deployment

The platform was deployed using:

* Amazon ECS Fargate
* Amazon ECR
* Application Load Balancer
* Amazon RDS PostgreSQL
* Amazon S3
* Amazon Bedrock
* Amazon Bedrock Knowledge Base
* CloudWatch Logs
* IAM Roles
* Service Connect

All services run as independent containerized microservices communicating through an MCP-based architecture.

---

# 📊 Key Capabilities

* AI-assisted Prior Authorization
* AI-assisted Claims Processing
* Multi-Agent (MCP) Architecture
* Retrieval-Augmented Generation (RAG)
* Human-in-the-Loop Workflow
* Fraud Detection
* Audit Logging
* Cloud-native Microservices
* Enterprise AWS Deployment
* Policy-aware AI Recommendations

---

# 🔮 Future Enhancements

* Real-time notification system
* Email/SMS integration
* Slack / Microsoft Teams integration
* AI-powered claim prioritization
* Event-driven workflows using Amazon EventBridge
* Grafana observability dashboards
* Multi-payer support
* FHIR / HL7 healthcare integrations

---

# 👨‍💻 Author

**Gnana Aviss Surisetty**

Master's in Engineering Science (Data Science)

Focused on AI Engineering, Agentic AI, Multi-Agent Systems (MCP), Cloud-native AI Platforms, Retrieval-Augmented Generation (RAG), and Enterprise AI Applications.

---

# ⭐ If you found this project interesting, consider giving it a star!
