
import os
import json

from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, File, HTTPException, Security
from fastapi.security import APIKeyHeader
from google import genai
from google.genai import types

# Load environment variables from this file's directory
from pathlib import Path
load_dotenv(Path(__file__).resolve().parent / ".env")

gemini_api_key = os.getenv("GEMINI_API_KEY")
smartkyc_api_key = os.getenv("SMARTKYC_API_KEY")

if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

if not smartkyc_api_key:
    raise ValueError("SMARTKYC_API_KEY not found in .env file")

# Initialise Gemini
client = genai.Client(api_key=gemini_api_key)

# Create FastAPI application
app = FastAPI(title="SmartKYC API")

# API authentication
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


async def verify_api_key(api_key: str = Security(api_key_header)):
    if not api_key or api_key != smartkyc_api_key:
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API key."
        )
    return api_key


KYC_PROMPT = """
You are an AI assistant supporting a corporate KYC process.

Read the uploaded company PDF and extract the following information.

Return JSON with this structure:

{
  "company_identification": {
    "legal_company_name": null,
    "registration_number": null,
    "legal_form": null,
    "incorporation_date": null,
    "vat_id": null,
    "registered_address": null,
    "country_of_registration": null
  },
  "business_information": {
    "primary_business_activity": null,
    "company_website": null,
    "share_capital": null
  },
  "management_and_ownership": {
    "managing_director": null,
    "shareholders": []
  },
  "document_review": {
    "document_name": null,
    "extraction_successful": true,
    "missing_or_unclear_information": []
  }
}

Rules:
1. Extract only information explicitly stated in the document.
2. Never invent missing information.
3. Use null for unavailable individual fields.
4. Identify missing or unclear fields.
5. Preserve ownership percentages as stated.
6. Return valid JSON only.
"""


@app.get("/")
def home():
    return {"message": "SmartKYC API is running"}


@app.post("/extract-kyc")
async def extract_kyc(
    file: UploadFile = File(...),
    api_key: str = Security(verify_api_key)
):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF document."
        )

    pdf_bytes = await file.read()

    if not pdf_bytes:
        raise HTTPException(
            status_code=400,
            detail="The uploaded PDF is empty."
        )

    try:
        pdf_part = types.Part.from_bytes(
            data=pdf_bytes,
            mime_type="application/pdf"
        )

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=[pdf_part, KYC_PROMPT],
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            )
        )

        extracted_data = json.loads(response.text)
        return extracted_data

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"KYC extraction failed: {str(error)}"
        )
