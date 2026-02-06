from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import List
from datetime import datetime, UTC
import json
import re

from tools import TOOLS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent

load_dotenv()

# Schema
class ResearchResponse(BaseModel):
    question: str = Field()
    response: str = Field()
    sources: List[str] = Field()
    tools_used: List[str] = Field()
    timestamp: str = Field()

# LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

# System prompt
system_prompt = """
You are an advanced research assistant with web search access.

Return ONLY valid raw JSON.

Do NOT include markdown, code fences, or explanations.

Schema:

{
  "question": "...",
  "response": "...",
  "sources": ["..."],
  "tools_used": ["..."]
}
"""

# Agent
agent = create_agent(
    model=llm,
    tools=TOOLS,
    system_prompt=system_prompt
)

# User query
user_question = "How quantum computing threatens modern cryptography?"

agent_result = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": user_question}
        ]
    }
)

# Extract message text
content = agent_result["messages"][-1].content

if isinstance(content, list):
    raw_text = " ".join(
        block.get("text", "")
        for block in content
        if isinstance(block, dict)
    )
else:
    raw_text = content

# Remove markdown/code fences
raw_text = re.sub(r"```json|```", "", raw_text).strip()

# Extract JSON substring
json_match = re.search(r"\{.*\}", raw_text, re.DOTALL)

if json_match:
    json_text = json_match.group()
else:
    json_text = None

# Parse JSON safely
try:
    parsed = json.loads(json_text) if json_text else {}
except Exception:
    parsed = {}

# Build structured object
response_obj = ResearchResponse(
    question=parsed.get("question", user_question),
    response=parsed.get("response", raw_text),
    sources=parsed.get("sources", []),
    tools_used=parsed.get("tools_used", []),
    timestamp=datetime.now(UTC).isoformat()
)

# Clean output
print(
    json.dumps(
        response_obj.model_dump(),
        indent=2,
        ensure_ascii=False
    )
)
