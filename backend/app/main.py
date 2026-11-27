import os
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from app.services.message_detector import analyze_message
from app.services.url_detector import analyze_url
from app.services.image_ocr import (
    extract_text_from_image,
    MAX_IMAGE_BYTES
)

app = FastAPI(
    title="SmartShield AI",
    description="Multi-Channel Scam Detection and Risk Explanation Engine",
    version="0.3.0"
)
cors_origins = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", "*").split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)


class MessageRequest(BaseModel):
    message: str = Field(min_length=1, max_length=10000)


class URLRequest(BaseModel):
    url: str = Field(min_length=1, max_length=2048)


@app.get("/")
def root():
    return {
        "project": "SmartShield AI",
        "status": "running",
        "version": "0.3.0"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/api/analyze/message")
def analyze_message_endpoint(request: MessageRequest):
    try:
        return analyze_message(request.message)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/analyze/url")
def analyze_url_endpoint(request: URLRequest):
    try:
        return analyze_url(request.url)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/analyze/screenshot")
async def analyze_screenshot_endpoint(file: UploadFile = File(...)):
    try:
        image_data = await file.read(MAX_IMAGE_BYTES + 1)

        if len(image_data) > MAX_IMAGE_BYTES:
            raise HTTPException(
                status_code=413,
                detail="Image exceeds the 5 MB upload limit."
            )

        extracted_text = extract_text_from_image(image_data)

        return {
            "extracted_text": extracted_text,
            "analysis": analyze_message(extracted_text),
            "ocr_language": "eng"
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except RuntimeError as error:
        raise HTTPException(status_code=503, detail=str(error))

    finally:
        await file.close()
