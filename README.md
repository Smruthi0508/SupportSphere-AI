# ✦ SupportSphere AI
### Multi-Agent Customer Support & Intelligent Escalation Platform

<p align="center">
  <strong>From customer query to policy-compliant response — powered by collaborative AI agents and human oversight.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/CrewAI-Multi--Agent-orange" />
  <img src="https://img.shields.io/badge/LangGraph-Workflow-blueviolet" />
  <img src="https://img.shields.io/badge/RAG-ChromaDB-green" />
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-ff4b4b?logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/n8n-Automation-ea4b71?logo=n8n&logoColor=white" />
</p>

---

## 🚀 Overview

**SupportSphere AI** is an intelligent, multi-agent customer support and escalation system designed to streamline customer service operations.

It combines Retrieval-Augmented Generation (RAG), collaborative AI agents, policy validation, human approval, and workflow automation to generate reliable, policy-aware customer responses.

Instead of relying on a single AI model, SupportSphere AI coordinates specialized agents, retrieves relevant company policies, validates generated responses, and routes them through a human approval process before sending customer emails.

### ✨ Key Highlights

- 🤖 **Multi-Agent Intelligence:** Specialized CrewAI agents collaborate to analyze and prepare customer responses.
- 📚 **Policy-Grounded Responses:** RAG retrieves relevant information from company policy documents.
- 🔍 **Policy Validation:** A deterministic validation layer checks responses against defined support rules.
- 🔄 **Workflow Orchestration:** LangGraph manages the customer support workflow and approval process.
- 🌐 **Agent-to-Agent Communication:** A warranty specialist service communicates through an A2A-style integration.
- 👤 **Human-in-the-Loop:** Supervisors can review, approve, or reject responses.
- 📧 **Automated Email Delivery:** Approved responses are sent through an n8n SMTP workflow.
- 🎨 **Interactive Dashboard:** A Streamlit interface provides Dashboard, Workflow, Policy Library, and Supervisor Review sections.

---

## 🏗️ System Architecture

The platform follows a modular architecture where each component has a dedicated responsibility.

```mermaid
flowchart TD
    A["Customer Query"] --> B["Streamlit Dashboard"]
    B --> C["LangGraph Orchestrator"]
    C --> D["RAG Retrieval"]
    D --> E["Policy Documents"]
    C --> F["CrewAI Agents"]
    F --> G["Warranty Specialist A2A Service"]
    G --> F
    F --> H["Generated Response"]
    H --> I["Deterministic Policy Validator"]
    I --> J{"Validation Passed?"}
    J -->|Yes| K["Supervisor Review"]
    J -->|No| L["Review / Correction"]
    L --> K
    K --> M{"Human Decision"}
    M -->|Approve| N["n8n Webhook"]
    M -->|Reject| O["Stop / Rework"]
    N --> P["SMTP Email Delivery"]
    P --> Q["Customer Receives Response"]
```

### 🔄 Workflow

1. **Customer Query:** A customer submits a support request through the dashboard.
2. **Policy Retrieval:** The RAG pipeline retrieves relevant policy information from the knowledge base.
3. **Agent Processing:** CrewAI agents analyze the request and prepare a response.
4. **Specialist Communication:** The warranty specialist service handles relevant warranty-related requests.
5. **Policy Validation:** A deterministic validator checks the response against configured rules.
6. **Supervisor Review:** The response is presented for human approval or rejection.
7. **Automation:** Approved responses trigger the n8n webhook.
8. **Email Delivery:** n8n sends the approved response through SMTP.

---

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| CrewAI | Multi-agent collaboration |
| LangGraph | Workflow orchestration |
| RAG | Policy-based information retrieval |
| ChromaDB | Vector database |
| Sentence Transformers | Text embeddings |
| Ollama | Local LLM runtime |
| FastAPI | Warranty specialist service |
| A2A | Agent-to-agent communication pattern |
| Streamlit | Interactive web dashboard |
| n8n | Workflow automation |
| SMTP | Email delivery |
| Git & GitHub | Version control |

---

## 📂 Project Structure

```text
SupportSphere-AI/
│
├── app.py
├── index_documents.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── documents/
│   ├── Billing_and_Refund_Policy.pdf
│   └── Billing_and_Refund_Policy.txt
│
├── evidence/
│
├── n8n/
│
├── src/
│   ├── agents/
│   ├── a2a/
│   ├── rag/
│   └── workflow/
│
├── test_approval.py
├── test_routing.py
├── test_validator.py
└── test_support.py
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Smruthi0508/SupportSphere-AI.git
cd SupportSphere-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Add the required configuration for your local LLM, service endpoints, and integrations.

**Never commit your `.env` file or expose credentials in GitHub.**

### 5. Start Ollama

Install Ollama and download the configured model:

```bash
ollama pull llama3.2:3b
```

Ensure the Ollama service is running.

### 6. Index policy documents

```bash
python index_documents.py
```

This prepares the policy knowledge base for retrieval.

---

## ▶️ Running the Application

Run each service in a separate terminal.

**Terminal 1 — Warranty Specialist A2A Service**

```bash
python -m src.a2a.specialist_server
```

Service address:

`http://127.0.0.1:9999`

**Terminal 2 — n8n Automation**

```bash
n8n
```

n8n dashboard:

`http://localhost:5678`

Configure the approval email workflow and SMTP credentials in n8n.

**Terminal 3 — Streamlit Application**

```bash
streamlit run app.py
```

Open the application:

`http://localhost:8501`

---

## 🖥️ Application Modules

| Module | Description |
|---|---|
| Dashboard | Submit customer requests and view support activity |
| Workflow | Understand the multi-agent processing stages |
| Policy Library | Access the policy knowledge base |
| Supervisor Review | Review, approve, or reject generated responses |

---

## 🧪 Testing

The project includes tests for important workflow components.

Run the individual test modules:

```bash
python test_approval.py
python test_routing.py
python test_validator.py
```

The approval, routing, and validation checks have been executed successfully.

Some integration tests require running services and appropriate configuration. Run those tests separately in the required environment.

---

## 💡 Example Use Case

**Customer Query:**

> I purchased a product 45 days ago and would like a refund. Please help me.

**SupportSphere AI Process:**

1. Retrieves the relevant billing and refund policy.
2. Uses AI agents to analyze the customer's request.
3. Generates a policy-aware response.
4. Runs deterministic policy validation.
5. Sends the response for supervisor review.
6. Records the supervisor's approval.
7. Triggers the n8n automation workflow.
8. Sends the approved response to the customer through email.

**Result:** A human-approved customer response is successfully delivered through the automated email workflow.

---

## 🔐 Responsible AI & Safety

SupportSphere AI is designed with controlled AI-assisted decision-making.

- Policy validation provides an additional check beyond LLM-generated responses.
- Human approval is required before the configured email delivery step.
- The system avoids treating an AI-generated response as automatically authorized.
- API keys, SMTP credentials, and other secrets should be stored in environment variables.
- The project is intended as a development and demonstration system, not a production-ready customer support deployment.

---

## 🛣️ Future Enhancements

- [ ] Add authentication and role-based access control.
- [ ] Expand the policy knowledge base.
- [ ] Add conversation history and customer context.
- [ ] Improve monitoring, logging, and audit trails.
- [ ] Add more specialist agents for billing, returns, and technical support.
- [ ] Add deployment support using Docker.
- [ ] Introduce analytics for support performance and escalation trends.

---

## 👩‍💻 Author

**Smruthi**

GitHub: [@Smruthi0508](https://github.com/Smruthi0508)

**Project Repository:**  
[SupportSphere AI](https://github.com/Smruthi0508/SupportSphere-AI)

---

<p align="center">
  <strong>SupportSphere AI</strong><br/>
  Intelligent Support. Policy-Driven Decisions. Human-Controlled Automation.
</p>