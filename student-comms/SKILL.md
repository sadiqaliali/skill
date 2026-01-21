---
name: student-comms
description: Handles student-related university emails, including verification requests and general queries. Use this skill to parse incoming emails, follow checklists, and generate professional email responses from templates.
---

# Student Communications Assistant

## Overview

This skill provides a complete workflow for managing student-related email communications at a university. It helps categorize incoming emails, follow a standardized process for verifications, and draft professional responses using a set of predefined templates.

## Workflow

Follow this workflow when you receive an email related to student queries or verifications.

### 1. Parse the Incoming Email

First, use the `parse_email.py` script to analyze the email content. This will help you categorize the request and extract key information like Student ID or name.

**Usage:**

```bash
python scripts/parse_email.py "email body text here"
```

The script will output a JSON object with the category and any extracted entities.

### 2. Follow the Appropriate Path

Based on the category identified by the `parse_email.py` script, and considering whether the request originated via a direct email or a portal notification, proceed as follows:

#### For 'verification' Category:

1.  **Consult the Checklist**: Open `references/verification-checklist.md`.
    *   **For Email-Based Verifications**: Refer to `Workflow 1: Email-Based Verification` in the checklist and follow its stages.
    *   **For Portal-Based Verifications (e.g., ECFMG, FCVS)**: Refer to `Workflow 2: Portal-Based Verification` in the checklist and follow its stages. This workflow involves initial portal checks, followed by document/fee collection from the student via email (using templates like `1-request-for-documents.md` and `2-send-fee-voucher.md`), and then finalization on the portal.
2.  **Select a Template**: Choose the appropriate template from `assets/email-templates/student-verification/` based on the current stage of the process (e.g., `1-request-for-documents.md`, `4-verification-complete.md`, `portal-verification-complete.md`).
    *   **Note**: When using `4-verification-complete.md` for a portal-based verification, remember to replace `[Portal Name]` if the verification report/document is on a portal.

#### For 'admission_query' or other General Queries:

1.  **Determine if Forwarding is Needed**: If the query is best handled by a specific department (like Admissions), select the `assets/email-templates/general-queries/forward-to-department.md` template.
2.  **Draft a Custom Response**: If the query can be answered directly, draft a professional response. You can use the other templates as a base or for style guidance.

### 3. Draft the Response Email

Once you have selected a template and gathered the necessary information (e.g., from the parsed email or from the user), use the `fill_template.py` script to generate the final email draft.

**Usage:**

The script takes the path to the template and a JSON string with the data to fill in.

```bash
python scripts/fill_template.py "path/to/template.md" '{"requester_name": "John Doe", "student_name": "Jane Smith"}'
```

**Example:** To draft a "verification complete" email:

```bash
python scripts/fill_template.py "assets/email-templates/student-verification/4-verification-complete.md" '{"requester_name": "ABC Corp", "student_name": "John Doe", "Optional": "The details confirm that John Doe graduated in 2022 with a degree in Computer Science."}'
```

The script will print the final, ready-to-send email body. Review it for accuracy before sending.

## Resources

This skill contains the following resources to assist you:

### Scripts (`scripts/`)
-   **`parse_email.py`**: Analyzes email content for category and key info.
-   **`fill_template.py`**: Populates email templates with specific data.

### References (`references/`)
-   **`verification-checklist.md`**: A step-by-step guide for the entire student verification process.

### Email Templates (`assets/email-templates/`)
-   **`student-verification/`**: Contains templates for each stage of the verification process.
-   **`general-queries/`**: Contains templates for handling general questions.