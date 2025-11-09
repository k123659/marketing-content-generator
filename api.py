from fastapi import FastAPI
from pydantic import BaseModel
from content_generator import generate_content

app = FastAPI(title="AI Marketing API", description="Generate marketing content via API")

class ContentRequest(BaseModel):
    content_type: str
    tone: str
    keywords: str
    audience: str
    prompt: str

@app.post("/generate")
def generate_content_api(req: ContentRequest):
    output = generate_content(req.content_type, req.tone, req.keywords, req.audience, req.prompt)
    return {"generated_content": output}
