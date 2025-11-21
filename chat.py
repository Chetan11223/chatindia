import os
import asyncio
from fastapi import FastAPI, Query, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

# Get API key from environment
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("Missing GEMINI_API_KEY environment variable")

MODEL = "gemini-2.0-flash-lite"
SYSTEM_PROMPT = "You are a helpful assistant. Reply in Markdown format."

prompt_template = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("human", "{user_input}")
])

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"],
)

class ChatResponse(BaseModel):
    success: bool
    error: str | None = None
    response: str | None = None

async def run_with_timeout(awaitable, timeout_sec=20):
    try:
        return await asyncio.wait_for(awaitable, timeout=timeout_sec)
    except asyncio.TimeoutError:
        return "TIMEOUT"
    except Exception:
        raise

@app.get("/api/chat")
async def chat(request: Request, q: str = Query(..., min_length=1)):
    try:
        llm = ChatGoogleGenerativeAI(
            api_key=API_KEY,
            model=MODEL,
            temperature=0.7,
        )

        chain = prompt_template | llm

        result = await run_with_timeout(
            chain.ainvoke({"user_input": q}),
            timeout_sec=25
        )

        if result == "TIMEOUT":
            return JSONResponse(
                status_code=200,
                content={"success": False, "error": "internet connection lost", "response": None}
            )

        markdown_response = result.content

        return JSONResponse(
            status_code=200,
            content={"success": True, "error": None, "response": markdown_response}
        )

    except Exception as e:
        print("Unexpected error:", e)
        return JSONResponse(
            status_code=200,
            content={"success": False, "error": "unexpected error occurred", "response": None}
        )

@app.get("/api/health")
async def health():
    return {"status": "ok"}
