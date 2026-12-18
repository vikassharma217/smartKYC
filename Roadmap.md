# SmartKYC – Project Roadmap & Task Tracker

**Project:** AI-Powered KYC Automation  
**Platform:** Microsoft Power Platform  
**Status:** Planning / Not Started  
**Repository:** SmartKYC

---

# 1. Planned Features

## A. Mandatory Features (MVP)

These features must be completed for the first working version of SmartKYC.

### 1. KYC Case Initiation
- [ ] Create a new KYC request.
- [ ] Capture basic customer/company information.
- [ ] Generate a unique KYC Case ID.
- [ ] Save the KYC request.
- [ ] Display existing KYC cases.

### 2. Document Upload
- [ ] Upload scanned PDF documents.
- [ ] Store uploaded documents.
- [ ] Associate documents with the relevant KYC Case ID.
- [ ] Display uploaded document details.

### 3. AI-Based Document Processing
- [ ] Configure AI Builder document processing.
- [ ] Extract relevant information from scanned PDFs.
- [ ] Identify available customer/company information.
- [ ] Convert extracted information into structured fields.
- [ ] Handle missing or unrecognised information.

### 4. Automatic KYC Form Filling
- [ ] Create a sample corporate KYC questionnaire.
- [ ] Map extracted information to KYC form fields.
- [ ] Automatically populate available information.
- [ ] Highlight fields that could not be populated.
- [ ] Display the pre-filled KYC form for review.

### 5. Employee Assignment
- [ ] Create an employee master list.
- [ ] Define a basic employee availability/status field.
- [ ] Assign KYC cases to available employees.
- [ ] Store employee assignment details.
- [ ] Notify the assigned employee.

### 6. Employee Verification
- [ ] Display assigned KYC cases.
- [ ] Allow employees to open and review cases.
- [ ] Allow employees to correct extracted information.
- [ ] Allow employees to fill missing information manually.
- [ ] Save employee changes.
- [ ] Update KYC case status.
- [ ] Mark cases as completed after verification.

### 7. Case Status Management
- [ ] New
- [ ] Processing
- [ ] Pending Verification
- [ ] In Progress
- [ ] Completed

### 8. Power BI Dashboard
- [ ] Connect Power BI to the application data source.
- [ ] Display total KYC cases.
- [ ] Display pending cases.
- [ ] Display completed cases.
- [ ] Display cases assigned to each employee.
- [ ] Display basic processing statistics.

---

## B. Bonus Features (After Mandatory MVP)

These features will be considered only after the complete mandatory workflow is working.

### 1. Enhanced Document Processing
- [ ] Support multiple PDF documents per KYC case.
- [ ] Support image uploads (JPG/PNG).
- [ ] Experiment with different document layouts.
- [ ] Display AI extraction confidence scores, if available.
- [ ] Highlight low-confidence extracted fields.

### 2. Improved Workflow Automation
- [ ] Automatic assignment based on employee workload.
- [ ] Reassignment of cases.
- [ ] Reminder notifications for pending cases.
- [ ] Escalation of overdue cases.
- [ ] Maintain detailed case activity history.

### 3. Enhanced KYC Form
- [ ] Support multiple KYC questionnaire templates.
- [ ] Add field-level validation.
- [ ] Display source document references for extracted information.
- [ ] Generate downloadable PDF output.
- [ ] Generate editable Word output.

### 4. Enhanced Power BI Dashboard
- [ ] Average KYC processing time.
- [ ] Employee-wise performance.
- [ ] Pending cases by status.
- [ ] Monthly KYC processing trends.
- [ ] AI automation rate.
- [ ] Manual correction rate.

### 5. Additional AI Capabilities
- [ ] Compare extracted information with existing customer information.
- [ ] Identify conflicting information.
- [ ] Experiment with additional AI extraction models.
- [ ] Explore automated document classification.

---

# 2. Development Activities – Sequential Checklist

The following activities will be performed in sequence. Each phase should be completed and tested before moving to the next major phase.

## Phase 1 – Project Planning & Requirements

- [ ] Finalise project scope.
- [ ] Finalise mandatory and bonus features.
- [ ] Define the basic KYC business workflow.
- [ ] Identify information required in the KYC questionnaire.
- [ ] Define customer/company information fields.
- [ ] Define employee information fields.
- [ ] Define KYC case statuses.
- [ ] Create the initial project workflow diagram.
- [ ] Update GitHub README.
- [ ] Create and maintain this project roadmap.

**Expected outcome:** Clear project scope and development plan.

## Phase 2 – Prepare Sample Documents

### A. Sample Corporate Document

- [ ] Create a fictional company profile.
- [ ] Prepare a sample company registration document in PDF format.
- [ ] Include company name.
- [ ] Include company registration number.
- [ ] Include registered address.
- [ ] Include legal form.
- [ ] Include registration date.
- [ ] Include other relevant company details.
- [ ] Ensure the document resembles a scanned PDF.

### B. Sample KYC Questionnaire

- [ ] Design a sample corporate KYC questionnaire.
- [ ] Define approximately 15–20 KYC fields.
- [ ] Identify fields available in the sample PDF.
- [ ] Identify fields intentionally missing from the PDF.
- [ ] Define the mapping between PDF information and KYC fields.
- [ ] Save the questionnaire as a project artifact.
- [ ] Document the field-mapping structure.

**Expected outcome:** A sample document and KYC form that can be used to test AI extraction and automatic form filling.

## Phase 3 – Microsoft Power Platform Environment Setup

- [ ] Reactivate Microsoft 365 Business subscription.
- [ ] Verify Microsoft 365 account access.
- [ ] Access Power Apps.
- [ ] Verify available Power Platform environments.
- [ ] Check Power Apps licensing.
- [ ] Check Dataverse availability.
- [ ] Check AI Builder availability and capacity.
- [ ] Check Power Automate licensing.
- [ ] Check Power BI availability.
- [ ] Select the development environment.
- [ ] Create the SmartKYC application environment.
- [ ] Decide whether to use SharePoint or Dataverse for initial storage.
- [ ] Document environment and licensing decisions.

**Expected outcome:** Working development environment with the required Power Platform services.

## Phase 4 – Design Application UI/UX

### A. Application Structure

- [ ] Define application navigation.
- [ ] Decide application theme and colour scheme.
- [ ] Define screen layouts.
- [ ] Define reusable UI components.

### B. Home Screen

- [ ] Design SmartKYC home screen.
- [ ] Add application title and branding.
- [ ] Add navigation menu.
- [ ] Add New KYC Request button.
- [ ] Add View All Cases section.
- [ ] Add basic case summary cards.

### C. KYC Request Screen

- [ ] Design new KYC request screen.
- [ ] Add customer/company information fields.
- [ ] Add Save and Cancel buttons.
- [ ] Add basic field validation.

### D. Document Upload Screen

- [ ] Design document upload interface.
- [ ] Add PDF upload functionality.
- [ ] Display uploaded document name.
- [ ] Add document processing action.

### E. KYC Review Screen

- [ ] Design extracted information display.
- [ ] Display automatically populated fields.
- [ ] Highlight missing fields.
- [ ] Add editable input fields.
- [ ] Add Save and Submit buttons.

### F. Employee Case Management Screen

- [ ] Design employee case list.
- [ ] Display assigned cases.
- [ ] Display case status.
- [ ] Add case review action.

**Expected outcome:** Application UI design ready for implementation.

## Phase 5 – Build Power Apps Application

- [ ] Create Canvas Power App.
- [ ] Configure application navigation.
- [ ] Build Home Screen.
- [ ] Build New KYC Request Screen.
- [ ] Build Document Upload Screen.
- [ ] Build KYC Review Screen.
- [ ] Build Employee Case Management Screen.
- [ ] Connect application to the selected data source.
- [ ] Implement basic navigation and screen actions.
- [ ] Test application navigation.

**Expected outcome:** Functional Power Apps frontend.

## Phase 6 – Data Storage and Data Structure

- [ ] Create KYC Case data structure.
- [ ] Create Customer/Company data structure.
- [ ] Create Employee data structure.
- [ ] Create Document data structure.
- [ ] Define relationships between entities.
- [ ] Configure unique KYC Case ID.
- [ ] Configure case status fields.
- [ ] Connect data source to Power Apps.
- [ ] Test create, read and update operations.

**Expected outcome:** Application can store and retrieve KYC information.

## Phase 7 – AI Builder Document Processing

- [ ] Explore AI Builder document processing.
- [ ] Select the appropriate document processing approach.
- [ ] Configure the extraction model.
- [ ] Upload sample company PDF.
- [ ] Identify required extraction fields.
- [ ] Train/configure the model if required.
- [ ] Test document extraction.
- [ ] Review extraction results.
- [ ] Improve extraction accuracy.
- [ ] Document extraction limitations.

**Expected outcome:** AI Builder can extract relevant information from the sample PDF.

## Phase 8 – Automatic KYC Form Population

- [ ] Connect AI Builder output to Power Automate.
- [ ] Convert extraction results into structured values.
- [ ] Implement field mapping.
- [ ] Map extracted information to KYC fields.
- [ ] Populate available information in the KYC form.
- [ ] Identify missing fields.
- [ ] Display populated and missing fields in Power Apps.
- [ ] Test automatic form population.

**Expected outcome:** Uploaded PDF information automatically populates the sample KYC questionnaire.

## Phase 9 – Employee Assignment and Verification

- [ ] Create employee master data.
- [ ] Add employee availability status.
- [ ] Implement basic employee assignment logic.
- [ ] Assign cases to available employees.
- [ ] Send assignment notifications using Power Automate.
- [ ] Display assigned cases in the employee interface.
- [ ] Allow employees to review extracted information.
- [ ] Allow manual correction of fields.
- [ ] Allow completion of missing information.
- [ ] Implement case status updates.
- [ ] Save employee verification details.

**Expected outcome:** Complete employee-assisted KYC verification workflow.

## Phase 10 – Power BI Dashboard

- [ ] Connect Power BI to the KYC data source.
- [ ] Import relevant case and employee information.
- [ ] Create basic data model.
- [ ] Create total KYC cases KPI.
- [ ] Create pending cases KPI.
- [ ] Create completed cases KPI.
- [ ] Create employee-wise case distribution.
- [ ] Create case status visualisation.
- [ ] Design dashboard layout.
- [ ] Test dashboard data accuracy.

**Expected outcome:** Basic operational KYC dashboard.

## Phase 11 – End-to-End Testing

- [ ] Test creation of a new KYC request.
- [ ] Test scanned PDF upload.
- [ ] Test AI document extraction.
- [ ] Test automatic KYC form population.
- [ ] Test missing information handling.
- [ ] Test employee assignment.
- [ ] Test employee notifications.
- [ ] Test manual information correction.
- [ ] Test case completion.
- [ ] Test Power BI dashboard.
- [ ] Fix identified issues.
- [ ] Capture application screenshots.

**Expected outcome:** Complete working SmartKYC MVP.

## Phase 12 – GitHub Documentation & Final Presentation

- [ ] Update README with implemented features.
- [ ] Update solution architecture.
- [ ] Document Power Apps implementation.
- [ ] Document Power Automate workflows.
- [ ] Document AI Builder configuration.
- [ ] Document data model.
- [ ] Add application screenshots.
- [ ] Add workflow screenshots.
- [ ] Document testing results.
- [ ] Document technical challenges and solutions.
- [ ] Update project development log.
- [ ] Prepare final application demonstration.

**Expected outcome:** A documented, demonstrable SmartKYC portfolio project.

---

# 3. MVP Completion Criteria

SmartKYC will be considered functionally complete when the following scenario works:

- [ ] Employee can initiate a KYC request.
- [ ] Employee can upload a scanned PDF.
- [ ] AI Builder extracts relevant information.
- [ ] Extracted information automatically populates a sample KYC form.
- [ ] Missing information is highlighted.
- [ ] KYC case is assigned to an available employee.
- [ ] Assigned employee receives a notification.
- [ ] Employee can review and correct extracted information.
- [ ] Employee can complete missing information.
- [ ] Employee can mark the case as completed.
- [ ] Power BI displays KYC processing statistics.

**Final MVP Demonstration:**

`KYC Request → PDF Upload → AI Extraction → Auto-filled KYC Form → Employee Assignment → Verification → Completion → Dashboard`

---

# 4. Development Progress Tracker

| Phase | Description | Status |
|---|---|---|
| 1 | Project Planning & Requirements | Not Started |
| 2 | Sample Documents | Not Started |
| 3 | Environment Setup | Not Started |
| 4 | UI/UX Design | Not Started |
| 5 | Power Apps Development | Not Started |
| 6 | Data Storage | Not Started |
| 7 | AI Builder Integration | Not Started |
| 8 | Automatic Form Filling | Not Started |
| 9 | Employee Assignment | Not Started |
| 10 | Power BI Dashboard | Not Started |
| 11 | End-to-End Testing | Not Started |
| 12 | Documentation & Presentation | Not Started |

---

# 5. Development Rules

1. Complete mandatory features before starting bonus features.
2. Build and test one component at a time.
3. Document important technical decisions.
4. Update this checklist as activities are completed.
5. Upload screenshots and relevant artifacts to GitHub.
6. Use synthetic customer information only.
7. Do not upload credentials, passwords or confidential information.
8. Keep the application simple and functional rather than adding unnecessary complexity.

**Project Philosophy:**

Build a small, working application that demonstrates the practical use of AI and workflow automation in a real-world business process.
