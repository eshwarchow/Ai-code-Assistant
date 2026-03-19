from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from openai import OpenAI

# ✅ Create FastAPI app
app = FastAPI()

# ✅ Enable CORS (for frontend connection)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Replace with your OpenRouter API key
client = OpenAI(
    api_key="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",
    base_url="https://openrouter.ai/api/v1"
)

# ✅ Request format
class Request(BaseModel):
    prompt: str

# ✅ API endpoint
@app.post("/generate")
def generate_code(req: Request):
    try:
        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": req.prompt}
            ]
        )
        return {"output": response.choices[0].message.content}

    except Exception as e:
        return {"error": str(e)}


@app.post("/explain")
def explain_code(req: Request):
    try:
        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": "Explain this code:\n" + req.prompt}
            ]
        )
        return {"output": response.choices[0].message.content}

    except Exception as e:
        return {"error": str(e)}
    