# SupportSphere AI

**Multi-Agent Customer Support and Escalation System**

SupportSphere AI is an AI-powered customer support and escalation system that uses multiple specialized agents, Retrieval-Augmented Generation (RAG), and human-in-the-loop approval to generate policy-grounded customer responses.

## Key Features

- **Multi-Agent Architecture:** Uses CrewAI agents for query classification, customer support, and policy review.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant information from company policy documents using ChromaDB and Sentence Transformers.
- **Policy Validation:** Applies deterministic checks to detect unsupported claims and policy violations.
- **LangGraph Workflow:** Coordinates agents and manages workflow execution, routing, and approval.
- **A2A Communication:** Connects to a separate warranty specialist service using the Agent2Agent protocol.
- **Human-in-the-Loop:** Pauses the workflow for supervisor approval or rejection before finalizing a response.
- **Streamlit Interface:** Provides a simple interface for submitting customer queries and reviewing results.
- **n8n Integration:** Sends approved response data to an n8n webhook for downstream automation.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Multi-Agent Framework | CrewAI |
| Workflow Orchestration | LangGraph |
| Retrieval-Augmented Generation | LangChain, ChromaDB |
| Embeddings | Sentence Transformers |
| Local Language Model | Ollama |
| Agent Communication | A2A SDK |
| User Interface | Streamlit |
| Automation | n8n |
| API Framework | FastAPI |

## Architecture

```mermaid
flowchart TD
    A[Customer Query] --> B[Streamlit Interface]
    B --> C[LangGraph Workflow]
    C --> D[RAG Policy Retrieval]
    D --> E[A2A Warranty Specialist]
    E --> F[CrewAI Multi-Agent System]
    F --> G[Policy Validation]
    G --> H{Validation Passed?}
    H -->|Yes| I[Supervisor Approval]
    H -->|No| J[Rejected / Review Required]
    I -->|Approve| K[Approved Response]
    I -->|Reject| J
    K --> L[n8n Webhook]
```

## Project Structure

```text
SupportSphere-AI/
├── app.py
├── index_documents.py
├── requirements.txt
├── documents/
├── evidence/
├── src/
│   ├── agents/
│   ├── a2a/
│   ├── integrations/
│   ├── rag/
│   ├── utils/
│   └── workflow/
├── tests/
├── n8n/
├── .env.example
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/Smruthi0508/SupportSphere-AI.git
cd SupportSphere-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and configure the required settings.

Do not commit your `.env` file or API credentials.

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

### 7. Start the A2A specialist service

In a separate terminal:

```bash
python -m src.a2a.specialist_server
```

### 8. Launch the application

```bash
streamlit run app.py
```

Open the local Streamlit URL displayed in the terminal.

## Testing

Run the project tests using:

```bash
pytest -q
```

Individual test modules cover policy validation, approval decisions, workflow routing, and support workflow execution.

## Example Use Case

A customer reports that their laptop is defective and requests a refund 45 days after purchase.

SupportSphere AI:

1. Retrieves the relevant refund and warranty policies.
2. Consults the warranty specialist through A2A communication.
3. Uses CrewAI agents to analyze the query and draft a response.
4. Checks the response using deterministic policy validation.
5. Pauses for supervisor approval.
6. Sends approved response data to the configured n8n webhook.

## Current Implementation Notes

- The demonstration uses a sample billing and refund policy document.
- The local Ollama model is used for language-model operations.
- The n8n webhook integration has been tested.
- Gmail OAuth configuration and actual email delivery require additional setup.
- The system is an academic demonstration and should be adapted and tested before production use.

## Security

- Environment credentials are stored in `.env`.
- `.env` is excluded through `.gitignore`.
- `.env.example` provides configuration placeholders.

## Author

**SupportSphere AI — Multi-Agent Systems Project**