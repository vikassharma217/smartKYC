# SmartKYC – Setup Guide

## 1. Prerequisites

Before setting up the project, make sure you have:

- Python installed (the project was tested with Python 3.14).
- Git installed.
- A Dropbox account and configured Dropbox app.
- A Gemini API key.
- Access to Microsoft Power Apps and Power Automate.

Please note that Microsoft connector availability and licensing depend on the environment.

## 2. Clone the Repository

Clone the project from GitHub:

```bash
git clonehttps://github.com/vikassharma217/smartKYC.git
cd BankAustria
```

## 3. Set Up Python

Navigate to the Python_API folder:

```bash
cd Python_API
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/Scripts/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## 4. Configure API Credentials

Create a `.env` file inside the `Python_API` folder eith following variables.

GEMINI_API_KEY=
DROPBOX_ACCESS_TOKEN=

Add your own Gemini API key and Dropbox access credentials.



Do not upload this file or any API credentials to GitHub. The `.env` file is excluded through `.gitignore`.

## 5. Dropbox Configuration

Create and configure a Dropbox app with the required permissions.

The project expects the following folder structure:

```text
/Apps/SmartKYC/
    Archive/
    Incoming/
    Processed/
    KYC_Reports/
```

The Python scripts and Power Automate flows must use the same Dropbox account and folder structure.

## 6. Power Platform Setup

The Power Apps application and Power Automate flows are cloud-based components and are not automatically deployed by cloning this repository.

They require access to a suitable Microsoft environment, the necessary connectors and appropriate licensing.

## 7. Notes

- The Python document-processing component runs locally.
- The current prototype uses Dropbox for file storage.
- Fictional sample documents should be used for testing.
- Do not use real customer or banking information.
- This guide covers the development setup, not production deployment.