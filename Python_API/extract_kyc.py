
import sys
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# PDF location
if len(sys.argv) > 1:
    pdf_path = Path(sys.argv[1])
else:
    pdf_path = Path("sample_doc/01_alpenblick_technik_gmbh_company_record.pdf")

if not pdf_path.exists():
    raise FileNotFoundError(f"PDF not found: {pdf_path}")

# Upload PDF to Gemini
print("Uploading company PDF to Gemini...")
uploaded_file = client.files.upload(file=str(pdf_path))

# KYC extraction instructions
prompt = """
You are an AI assistant supporting a corporate KYC verification process.

Read the uploaded company document and extract the following information.

Return valid JSON only, using this structure:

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
    "shareholders": [
      {
        "name": null,
        "ownership_percentage": null
      }
    ]
  },
  "document_review": {
    "document_name": null,
    "extraction_successful": true,
    "missing_or_unclear_information": []
  }
}

Rules:
1. Extract only information explicitly stated in the document.
2. Never invent or assume missing information.
3. Use null for unavailable individual fields.
4. List missing or unclear fields in missing_or_unclear_information.
5. Preserve ownership percentages as stated.
6. Return valid JSON without Markdown formatting.
"""

# Ask Gemini to extract KYC information
print("Extracting KYC information...")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=[uploaded_file, prompt],
    config=types.GenerateContentConfig(
        response_mime_type="application/json"
    )
)

# Display extracted information
print("\n========== SMARTKYC EXTRACTION RESULT ==========\n")
output_path = Path("kyc_extraction_result.json")

output_path.write_text(
    response.text,
    encoding="utf-8"
)

print(f"Extraction result saved to: {output_path}")
print(response.text)
