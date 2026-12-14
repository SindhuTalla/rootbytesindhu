# AI Recon Analyst

**AI-Assisted Reconnaissance and Public DNS Intelligence**

An educational cybersecurity project that collects publicly available domain intelligence, structures reconnaissance evidence, identifies relationships across datasets, and uses Google's Gemini API to generate evidence-based analysis.

## Project Overview

AI Recon Analyst demonstrates how Python automation and AI-assisted analysis can support the reconnaissance and security assessment preparation process.

The project uses `owasp.org` as an example target and collects information from public RDAP records, DNS queries, and Certificate Transparency logs.

Collected information is converted into structured intelligence, classified, correlated, and compiled into a Markdown report.

## Key Features

- **Domain Intelligence:** Collects domain registration details through RDAP.
- **DNS Enumeration:** Retrieves publicly available DNS records, including A, AAAA, MX, NS, TXT, SOA, CAA, and DMARC.
- **Certificate Transparency Analysis:** Extracts domain names observed in public certificate records.
- **Subdomain Analysis:** Organizes discovered subdomain names and tracks their verification status.
- **Infrastructure Analysis:** Identifies IP addresses, nameservers, and mail exchange infrastructure from collected records.
- **Email Security Analysis:** Parses available SPF and DMARC records.
- **Evidence Classification:** Categorizes observations and distinguishes missing DNS answers from observed records.
- **Evidence Correlation:** Identifies shared values across collected datasets.
- **AI-Powered Analysis:** Uses the Gemini API to summarize evidence, identify patterns, explain limitations, and suggest authorized follow-up reviews.
- **Automated Reporting:** Generates a structured Markdown reconnaissance report.

## Architecture and Workflow

1. Collect publicly available domain and DNS information.
2. Retrieve Certificate Transparency data.
3. Parse and structure collected information.
4. Analyze subdomains and infrastructure records.
5. Extract available email security configurations.
6. Consolidate findings into an evidence dataset.
7. Classify and correlate evidence.
8. Submit structured evidence to Gemini for AI-assisted analysis.
9. Generate the final Markdown report.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- dnspython
- python-dotenv
- RDAP
- DNS
- Certificate Transparency
- JSON
- Markdown
- Kali Linux

## Project Structure

```text
AI-Recon-Analyst/
├── main.py
├── requirements.txt
├── .gitignore
├── .env
├── data/
├── scripts/
├── modules/
├── reports/
└── README.md
```

## Setup and Usage

### 1. Clone the repository

```bash
git clone <repository-url>
cd AI-Recon-Analyst
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit your actual API key or `.env` file to GitHub.

### 5. Run the project

```bash
python main.py
```

The pipeline executes the collection, analysis, classification, correlation, AI analysis, and report-generation stages.

## Output

The project generates structured JSON datasets in the `data/` directory and a consolidated Markdown report:

```text
reports/reconnaissance_report.md
```

The report includes domain intelligence, DNS observations, Certificate Transparency data, infrastructure details, email security observations, evidence classification, correlation analysis, AI-assisted interpretation, and methodology.

## AI Integration and Evidence Handling

The Gemini API is used to interpret structured reconnaissance evidence.

AI-generated analysis is treated as an analytical aid, not an independent verification source.

The project distinguishes:

- **Verified observation:** Directly supported by the collected source data.
- **Not observed:** A requested record or answer was not returned during collection; this does not establish global absence.
- **Unverified hypothesis:** An interpretation that requires additional evidence or validation.

Correlated values are not treated as independent confirmations. Certificate Transparency observations do not establish that a subdomain is currently active.

## Scope and Responsible Use

This is an educational reconnaissance project focused on publicly available information and non-intrusive collection.

DNS look
