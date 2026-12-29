# SmartKYC – Solution Architecture

## 1. Project Overview

SmartKYC is an AI-assisted Know Your Customer (KYC) workflow prototype designed to simplify the collection and review of company information during the KYC process.

The application allows an employee to upload a company document, extract relevant information using AI, review and correct the extracted data, and generate a final KYC report.

The prototype combines Microsoft Power Apps, Power Automate, Python, Google Gemini AI and Dropbox.

## 2. Architecture Overview

The solution consists of four main components:

1. **User Interface – Microsoft Power Apps**
2. **Workflow Automation – Microsoft Power Automate**
3. **AI Processing – Python and Google Gemini**
4. **Document Storage – Dropbox**

### Architecture Flow

```text
          EMPLOYEE
              |
              v
    +----------------------+
    |   Microsoft          |
    |   Power Apps         |
    |                      |
    | - Upload PDF         |
    | - Review KYC data    |
    | - Edit information   |
    | - Validate fields    |
    | - Generate report    |
    +----------------------+
              |
              v
    +----------------------+
    |   Power Automate     |
    |                      |
    | - Receive document   |
    | - Save to Dropbox    |
    | - Retrieve results   |
    | - Submit final PDF   |
    +----------------------+
              |
              v
    +----------------------+
    |       Dropbox        |
    |                      |
    | - Incoming           |
    | - Processed          |
    | - Archive            |
    | - KYC_Reports        |
    +----------------------+
              |
              v
    +----------------------+
    |   Python Processing  |
    |                      |
    | - Read PDF           |
    | - Call Gemini API    |
    | - Process JSON       |
    | - Upload results     |
    +----------------------+
              |
              v
    +----------------------+
    |   Google Gemini AI   |
    |                      |
    | - Extract company    |
    |   information        |
    | - Structure results  |
    +----------------------+
```

## 3. Application Workflow

### Step 1 – Initiate KYC Process

The employee opens the SmartKYC application and starts a new KYC process.

A sample company PDF document is uploaded through the Power Apps interface.

### Step 2 – Document Upload

Power Apps calls a Power Automate flow named `SmartKYC_DocProcess`.

The flow receives the uploaded PDF and saves it in the Dropbox `Incoming` folder.

### Step 3 – AI Document Processing

A Python script named `process_dropbox.py` checks the Dropbox Incoming folder for PDF documents.

For each document:

- The Python application downloads the PDF.
- The document is passed to the extraction script.
- The extraction script sends the PDF to Google Gemini using its API.
- Gemini identifies relevant company information and returns structured JSON.
- The JSON result is uploaded to the Dropbox `Processed` folder.
- After successful processing and upload, the original PDF is moved to the `Archive` folder.

The processing script is currently started manually for the proof of concept.

### Step 4 – Retrieve Extracted Information

The employee uses the Power Apps interface to load the extraction results.

Power Apps calls another flow named `SmartKYC_GetResult`.

The flow retrieves the corresponding JSON file from Dropbox and returns its contents to Power Apps.

The application parses the JSON and displays the extracted information in the KYC questionnaire.

### Step 5 – Employee Review and Verification

The questionnaire is organised into seven sections:

- A – KYC Case Information
- B – Company Identification
- C – Business Information
- D – Management and Ownership
- E – Document Review
- F – Employee Verification
- G – Internal Case Tracking

Extracted information is automatically populated where available.

The employee can review and edit the information, complete missing fields and update verification details.

Mandatory-field validation helps ensure that required information is completed before proceeding.

### Step 6 – Final Review and Report Generation

After completing the questionnaire, the employee is taken to a final review screen.

All seven sections are displayed together on one scrollable page.

The employee can review the information before submission.

Power Apps uses its PDF function to generate a PDF report from the final review screen.

### Step 7 – Report Submission

Power Apps calls the `SmartKYC_SubmitKYC` Power Automate flow.

The flow receives the generated PDF and saves it in the Dropbox `KYC_Reports` folder.

The final KYC report is therefore available as a stored document.

## 4. Technology Stack

| Component | Technology | Purpose |
|---|---|---|
| Frontend | Microsoft Power Apps | Employee interface and KYC questionnaire |
| Workflow automation | Microsoft Power Automate | Document transfer and report submission |
| Backend processing | Python | PDF processing and integration logic |
| AI model | Google Gemini API | Company information extraction |
| File storage | Dropbox | Store uploaded documents, JSON results and final reports |
| API framework | FastAPI | Expose the Python extraction service for API-based processing |
| Development tools | VS Code, Git and GitHub | Development and source-code management |

## 5. Document Storage Structure

The Dropbox application folder contains the following folders:

| Folder | Purpose |
|---|---|
| Incoming | Uploaded company PDF documents awaiting processing |
| Processed | JSON files containing extracted KYC information |
| Archive | Original documents moved after successful processing |
| KYC_Reports | Final KYC reports generated by Power Apps |

## 6. Current Implementation Scope

The current prototype demonstrates:

- PDF document upload.
- AI-based extraction of company information.
- Structured JSON output.
- Integration between Power Apps, Power Automate, Python and Dropbox.
- Automatic population of KYC questionnaire fields.
- Employee editing and verification.
- Mandatory-field validation.
- Final review of all questionnaire sections.
- PDF report generation and submission to Dropbox.

## 7. Future Enhancements

The following capabilities are outside the current proof-of-concept scope but could be considered in a future implementation:

- Automatic document-processing triggers instead of manual script execution.
- Centralised database for storing and tracking KYC cases.
- Automatic case assignment based on employee availability.
- Live dashboard and reporting using Power BI.
- Improved error handling and retry mechanisms.
- Secure enterprise authentication and access management.
- Production-grade API security and monitoring.

## 8. Conclusion

SmartKYC demonstrates how AI and low-code technologies can be combined to simplify a business compliance workflow.

The prototype connects document upload, AI-based information extraction, employee verification and final report generation into one integrated process.

It demonstrates a practical approach to reducing manual data entry while keeping an employee involved in reviewing and validating the extracted information.