# ShopAssist AI: An Evaluated Customer Support Agent

ShopAssist AI is an AI-powered e-commerce customer support agent designed to handle order-related queries, return requests, and refund eligibility decisions through secure, policy-driven workflows.

The project combines Large Language Models (LLMs), deterministic business rules, database security, and agent evaluation techniques to build a reliable customer support system.

## Project Objectives

- Automate customer support conversations using a local LLM.
- Retrieve customer-specific order information securely.
- Handle return and refund requests using predefined business rules.
- Simulate product damage evidence verification.
- Protect customer data from unauthorized access.
- Evaluate agent reliability, tool selection, and policy compliance.

## Current Progress

The project is currently under active development.

### Working Now

- SQLite database with 100 synthetic customers and 500 synthetic orders.
- Order retrieval using customer-specific filtering.
- Protection against cross-customer order retrieval.
- Return request storage with customer and order relationships.
- Automatic assignment of pending verification status.
- Initial simulated evidence lookup workflow.

### In Progress

- Simulated evidence verification.
- Return request status updates.
- Refund eligibility and policy enforcement.

## Architecture

```text
Customer Query
      |
      v
  LLM (Planned)
      |
      v
LangGraph Agent (Planned)
      |
      v
Customer Support Tools
      |
      +---- Order Retrieval
      |
      +---- Return Requests
      |
      +---- Evidence Verification
      |
      +---- Refund Eligibility
      |
      v
SQLite Database
```

## Database Design

The current database contains three primary tables.

| Table | Purpose |
|---|---|
| customers | Stores customer information |
| orders | Stores purchase and delivery information |
| return_requests | Stores complaints and submitted evidence |

The database uses primary keys and foreign key relationships to maintain data consistency.

## Security

The project is being designed around the principle that an LLM should not independently make sensitive business decisions.

### Implemented

- Customer-specific order filtering.
- Parameterized SQL queries.
- Foreign key relationships.
- Restricted order retrieval using customer and order identifiers.

### Planned

- Backend-based customer authentication.
- Protection against prompt injection.
- Unauthorized data access detection.
- Deterministic refund policy enforcement.
- Security-focused agent evaluation.

## Evidence Verification

The current implementation uses synthetic evidence records to simulate damage verification.

Each return request begins with a `Pending` verification status. The verification workflow is being developed to retrieve evidence associated with a request and simulate an independent review decision.

This allows the refund workflow to be tested without relying on actual customer photographs.

Future improvements may include image-based damage detection.

## Evaluation Framework

A major objective of this project is to evaluate the agent rather than simply build an LLM-powered chatbot.

The planned evaluation framework will test:

- Correct tool selection.
- Task completion.
- Refund policy compliance.
- Unauthorized data access.
- Hallucination prevention.
- Prompt injection resistance.
- Evidence verification handling.

The evaluation dataset will contain approximately 100–200 synthetic test cases covering normal, edge-case, and adversarial scenarios.

## Tech Stack

| Technology | Purpose | Status |
|---|---|---|
| Python | Core application logic | Implemented |
| SQLite | Customer and order database | Implemented |
| Ollama | Local LLM inference | Planned |
| LangGraph | Agent orchestration | Planned |
| FastAPI | Backend API | Planned |
| Pytest | Automated testing | Planned |
| MLflow | Experiment tracking | Planned |
| Pandas | Evaluation data analysis | Planned |
| Matplotlib | Evaluation visualization | Planned |

## Project Structure

```text
Agent-Evals/
├── app/
│   ├── agent/
│   ├── database/
│   │   ├── db.py
│   │   ├── generate_data.py
│   │   └── test_db.py
│   ├── tools/
│   │   └── evidence_verifier.py
│   └── main.py
├── evaluators/
├── tests/
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd Agent-Evals
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Initialize the database

```bash
python -m app.database.db
```

### 5. Generate synthetic data

```bash
python -m app.database.generate_data
```

## Roadmap

- [x] Initialize Python project
- [x] Create SQLite database
- [x] Generate synthetic customer and order data
- [x] Implement customer-specific order filtering
- [x] Create return requests table
- [ ] Complete evidence verification
- [ ] Implement refund business rules
- [ ] Integrate Ollama LLM
- [ ] Build LangGraph agent
- [ ] Develop FastAPI backend
- [ ] Implement authentication
- [ ] Build evaluation dataset and graders
- [ ] Add automated security testing
- [ ] Generate evaluation reports

## Key Design Principle

The LLM is responsible for understanding customer intent and communicating responses. Sensitive operations, authorization checks, and refund decisions are controlled by deterministic application logic rather than unrestricted model reasoning.

## Author

Computer Science Engineering graduate building projects in Generative AI, LLM agents, and AI evaluation systems.
