# Enterprise AI Assistant

## Overview

Enterprise AI Assistant is a FastAPI-based AI application that answers business-related questions and performs enterprise actions through a REST API. The application integrates Google's Gemini Large Language Model (LLM) for intelligent responses and uses AI-based intent detection to determine when a business action should be executed.

As part of this prototype, the assistant can create IT support tickets using mock storage while maintaining conversation history to provide contextual responses.

This project was developed as part of an AI Solutions Engineer coding challenge.

---

## Features

* FastAPI REST API
* POST `/ask` endpoint
* Gemini 2.5 Flash integration
* AI-powered intent detection
* Business action: Create IT Support Ticket
* Conversation memory
* Request validation using Pydantic
* Error handling
* Mock ticket database using JSON
* Modular and maintainable architecture

---

## Project Structure

```
enterprise-ai-assistant/
│
├── app.py                 # FastAPI application
├── agent.py               # AI workflow and intent detection
├── config.py              # Environment configuration
├── memory.py              # Conversation memory
├── models.py              # Request/response models
├── ticket_service.py      # Ticket creation service
├── tickets.json           # Mock ticket database
├── requirements.txt
├── .env
└── README.md
```

---

## Architecture

```
                Client
                   │
             POST /ask
                   │
             FastAPI Server
                   │
          Request Validation
                   │
        Gemini Intent Detection
                   │
        ┌──────────┴──────────┐
        │                     │
        │                     │
      CHAT            CREATE_TICKET
        │                     │
 Gemini Response      Ticket Service
        │                     │
        └──────────┬──────────┘
                   │
         Conversation Memory
                   │
             JSON Response
```

---

## AI Workflow

1. The client sends a POST request to `/ask`.
2. FastAPI validates the request using Pydantic.
3. Gemini classifies the user's intent.
4. If the intent is **CREATE_TICKET**, the application creates a new support ticket and stores it in `tickets.json`.
5. Otherwise, the assistant generates an intelligent response using Gemini.
6. Every interaction is stored in conversation memory for contextual conversations.
7. The API returns the final response.

---

## Business Action

The assistant supports creating IT support tickets.

Example request:

```json
{
  "question": "My laptop is not working. Please create a ticket."
}
```

Example response:

```json
{
  "response": "Ticket created successfully!

Ticket ID: TKT-001
Status: Open"
}
```

The ticket is stored in the mock database (`tickets.json`).

---

## Engineering Improvement Implemented

### Conversation Memory

The assistant maintains a short conversation history during execution.

Benefits:

* Supports follow-up questions
* Provides conversational context
* Improves response quality
* Demonstrates stateful AI interaction

---

## Technologies Used

* Python 3.x
* FastAPI
* Google Gemini 2.5 Flash
* Pydantic
* Uvicorn
* JSON (Mock Database)
* Python Dotenv

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd enterprise-ai-assistant
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment.

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```text
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

Run the application:

```bash
uvicorn app:app --reload
```

---

## API Endpoint

### POST `/ask`

Request

```json
{
    "question": "What is Artificial Intelligence?"
}
```

Response

```json
{
    "response": "Artificial Intelligence is..."
}
```

---

## Sample Test Cases

### Test Case 1 – General Business Query

Input

```json
{
    "question":"What is Artificial Intelligence?"
}
```

Expected Result

The assistant returns an AI-generated response.

---

### Test Case 2 – Business Action

Input

```json
{
    "question":"My Outlook is crashing. Please create a support ticket."
}
```

Expected Result

A new ticket is created and stored in `tickets.json`.

---

## Error Handling

The application includes:

* Request validation using Pydantic
* Exception handling with FastAPI
* Intent classification fallback
* JSON read/write protection
* Graceful API error responses

---

## Future Improvements

* User authentication
* Persistent database (PostgreSQL/MySQL)
* Role-based access control
* Retrieval-Augmented Generation (RAG)
* Vector database integration
* Multi-tool AI agent
* Email/Slack ticket notifications
* Ticket status updates
* Docker deployment
* Unit and integration testing

---

## Design Tradeoff

For this prototype, a JSON file was used as the ticket store instead of a relational database. This simplified implementation and reduced development time while still demonstrating the complete AI workflow. In a production environment, the JSON storage would be replaced with a scalable database such as PostgreSQL or MongoDB.

---

## Author

**Ashish Ramrav Jadhav**

AI Engineer | Generative AI Engineer

Skills: Python, FastAPI, LLMs, RAG, Agentic AI, LangChain, Prompt Engineering, Machine Learning, Deep Learning
