
import os
import json

from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, File, HTTPException
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Initialise Gemini
client = genai.Client(api_key=api_key)

# Create FastAPI application
app = FastAPI(title="SmartKYC API")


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
async def extract_kyc(file: UploadFile = File(...)):

    # Validate file type
    if not file.filename.lower().endswith(".pdf"):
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
        # Send PDF directly to Gemini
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

        # Convert Gemini response into JSON
        extracted_data = json.loads(response.text)

        return extracted_data

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"KYC extraction failed: {str(error)}"
        )
