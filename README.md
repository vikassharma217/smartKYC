# SmartKYC – AI-Powered KYC Automation

An AI-powered application to simplify corporate KYC form preparation using Microsoft Power Platform.


## 1. Project Overview

SmartKYC is a small prototype application designed to automate the initial preparation of corporate Know Your Customer (KYC) forms.

The application uses AI to extract customer information from uploaded documents and automatically populate a standardised KYC form.

It also includes a simple employee assignment and verification process to handle missing or incorrect information.

The project is being developed using Microsoft Power Platform as a practical learning and portfolio project.

## 2. Business Problem

Preparing KYC questionnaires often involves manually reading customer documents and entering the same information into standardised forms.

This process can be time-consuming and may result in manual data-entry errors.

SmartKYC aims to reduce this effort through document processing, form automation and employee-assisted verification.

## 3. Project Workflow

The proposed application will follow this workflow:

1. **Initiate KYC:** Create a new KYC request and enter basic customer details.
2. **Upload Documents:** Upload a scanned PDF containing customer or company information.
3. **AI Data Extraction:** Use AI Builder to extract relevant information from the uploaded document.
4. **Automatic Form Filling:** Populate available information into a sample KYC questionnaire.
5. **Employee Assignment:** Automatically assign the KYC case to an available employee.
6. **Verification:** Employee reviews extracted information, corrects errors and fills in missing details.
7. **Case Completion:** Update the case status after verification.
8. **Reporting:** Display KYC processing information through a Power BI dashboard.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Power Apps | Application frontend and user interface |
| AI Builder | Document processing and information extraction |
| Power Automate | Workflow automation and employee assignment |
| SharePoint / Dataverse | Store KYC cases and extracted information |
| Power BI | Reporting and dashboard |

## 5. Key Features

- Create and manage KYC requests.
- Upload scanned PDF documents.
- AI-powered information extraction.
- Automatic KYC form population.
- Highlight missing information.
- Assign cases to employees.
- Employee verification and manual corrections.
- Track case status.
- Notify assigned employees.
- Monitor processing through a Power BI dashboard.

## 6. Expected Application Screens

The application will initially include:

1. Home / Dashboard Screen
2. New KYC Request Screen
3. Document Upload Screen
4. AI-Extracted Information Screen
5. KYC Form Review Screen
6. Employee Case Management Screen


## 8. Expected Outcome

A working prototype demonstrating the following process:

**Upload Document → AI Data Extraction → Automatic KYC Form Filling → Employee Assignment → Verification → Completion**

The objective is to demonstrate how Microsoft Power Platform can be used to simplify a manual business process through AI and workflow automation.

The project will use synthetic customer information and sample documents. No confidential banking or real customer information will be used.

---

**Built with Microsoft Power Platform**
