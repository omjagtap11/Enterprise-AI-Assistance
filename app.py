from fastapi import FastAPI, HTTPException
from model import QuestionRequest, ResponseModel
from agent import ask_agent

app = FastAPI(
    title="Enterprise AI Assistant",
    description="AI-powered enterprise assistant with ticket creation capability",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Enterprise AI Assistant is running!",
        "docs": "/docs"
    }


@app.post("/ask", response_model=ResponseModel)
def ask(request: QuestionRequest):
    """
    Main endpoint for asking questions or performing business actions.
    """

    try:
        response = ask_agent(request.question)

        return ResponseModel(
            response=response
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal Server Error: {str(e)}"
        )