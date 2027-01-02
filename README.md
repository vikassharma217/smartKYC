# SmartKYC – AI-Assisted KYC Document Processing

## 1. Project Overview

SmartKYC is a proof of concept exploring how AI and low-code technologies can simplify the preparation of corporate KYC questionnaires.

The idea is to reduce repetitive manual data entry by extracting company information from uploaded documents and using it to pre-fill a KYC questionnaire.

The prototype was developed around the KYC automation use case presented by Bank Austria as an independent portfolio project.

## 2. Business Problem

Preparing corporate KYC questionnaires often involves manually reviewing company documents and entering information that may already be available.

This takes time and can lead to repeated data entry and mistakes.

SmartKYC explores how document processing and workflow automation can help employees prepare these questionnaires more efficiently, while keeping employee review and verification as part of the process.

## 3. Implemented Workflow

The current prototype demonstrates the following process:

1. **Initiate KYC:** Start a new KYC process through the Power Apps interface.
2. **Document Upload:** Upload a fictional company document in PDF format.
3. **Document Processing:** Python and Gemini extract relevant company information from the document.
4. **Structured Data:** Extracted information is organised into JSON format.
5. **KYC Form Filling:** The processed information is retrieved and displayed in the Power Apps questionnaire.
6. **Employee Review:** Review, correct and complete the extracted information.
7. **Final Submission:** Generate a PDF report and save it in Dropbox.

**Note:** The Python document-processing step is manually triggered in the current POC.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Microsoft Power Apps | Employee interface and KYC questionnaire |
| Microsoft Power Automate | File transfer, result retrieval and report submission |
| Python | Document processing and data handling |
| Google Gemini API | AI-based document information extraction |
| Dropbox | File storage for documents, results and reports |
| JSON | Structured data exchange |

## 5. Key Features Demonstrated

- Company document upload through Power Apps.
- AI-assisted information extraction from PDF documents.
- Structured JSON data generation.
- Automatic population of available KYC fields.
- Employee review and manual correction.
- Validation of required questionnaire fields.
- Final review before submission.
- PDF report generation and storage in Dropbox.

## 6. Project Structure

- `Documentation/` – Architecture, setup guide and future scope.
- `Python_API/` – Python scripts for document processing and API connections.
- `PowerApps/` – Application screenshots and related materials.
- `Assets/` – Project assets and sample documents.

## 7. Future Improvements

The prototype can be extended further to support the actual business requirements, including:

- Integration with approved core banking systems and existing customer data.
- Automatic selection of the appropriate KYC questionnaire.
- Improved extraction from different document formats and layouts.
- Generation of editable KYC questionnaires.
- Automated document-processing triggers.
- Live case tracking, reporting and monitoring.
- Stronger security, access control and audit capabilities.

Further details are available in [Future Scope](Documentation/FutureScope.md).

## 8. Project Documentation

- [Architecture](Documentation/Architecture.md)
- [Setup Guide](Documentation/SetupGuide.md)
- [Future Scope](Documentation/FutureScope.md)

## 9. Project Demonstration

- **Demo Video:** https://drive.google.com/file/d/1sjWnnBEglpVDwggYhEAycyepWSb1XeyX/view?usp=drive_link
- **Project Presentation:** https://drive.google.com/file/d/13Oc9IcUQS9nduTAgyIP644iuGMa9Fbv6/view?usp=drive_link

## 10. Disclaimer

This is an independently developed portfolio proof of concept, not offically corelated to any Banking system.

All sample company information and documents used in the project are fictional. No real customer or confidential banking information is used.