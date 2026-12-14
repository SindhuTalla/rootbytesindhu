import json
import os
from datetime import datetime, timezone
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Input and output files
INPUT_FILE = "data/correlated_intelligence.json"
OUTPUT_FILE = "data/ai_analysis.json"

# Gemini configuration
MODEL_NAME = "gemini-3.5-flash-lite"

# Function 1: Load correlated intelligence
def load_correlated_intelligence():

    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Error: Correlated intelligence file not found.")
        raise SystemExit(1)

    except json.JSONDecodeError:
        print("Error: Invalid correlated intelligence JSON.")
        raise SystemExit(1)

# Function 2: Build the AI analysis prompt
def build_analysis_prompt(correlated_data):

    instructions = """
You are an AI-assisted cybersecurity reconnaissance analyst.

Analyze the supplied public reconnaissance evidence.

Your responsibilities:
1. Identify meaningful patterns and relationships.
2. Explain what the observations indicate.
3. Identify potentially interesting security observations.
4. Explain the limitations of the collected data.
5. Suggest responsible, non-invasive follow-up checks.

Strict rules:
- Use only the supplied evidence.
- Do not infer website hosting, CDN usage, or perimeter protection from nameserver records alone.
- Distinguish authoritative DNS providers from website hosting providers.
- Use exact IP addresses and values from the supplied evidence.
- Never substitute previously observed values for current dataset values.
- Never invent facts, vulnerabilities, or security incidents.
- Do not treat certificate-observed subdomains as currently active.
- Do not treat missing DNS records as vulnerabilities.
- Do not treat correlations as independent confirmation.
- Distinguish verified observations from hypotheses.
- Explain uncertainty clearly.
- Do not recommend exploitation or intrusive testing.
- Do not claim that a specific product or service is used based only on related DNS records.
- Do not label subdomains as development, staging, or administrative systems based only on their names.
- Do not describe certificate-observed subdomains as accessible endpoints or interfaces.
- Frame security considerations as conditional possibilities, not confirmed weaknesses.
- Recommendations involving internal asset inventories or access controls must be explicitly directed to the authorized domain owner.
- Do not recommend checks against third-party assets without authorization.
- Check the supplied evidence before claiming that a security record or configuration is missing.
- SPF and DMARC records are included in this dataset; DKIM records or selectors have not been assessed.
- Never describe an assessed record as missing when it is present in the evidence.
- Distinguish public DNS queries from internal asset inventory reviews.
- Do not call internal inventory reviews passive DNS checks.
- Refer to observed Google MX records as Google mail exchangers; never claim Google Workspace or Google Apps usage.
- Do not infer where registrar or DNS management portals are hosted from nameserver records.

Organize your response into:
1. Executive Summary
2. Key Observations
3. Identified Patterns
4. Potential Security Considerations
5. Evidence Limitations
6. Recommended Next Steps
"""

    evidence_json = json.dumps(correlated_data, indent=2)

    return instructions + "\n\nRECONNAISSANCE EVIDENCE:\n" + evidence_json

# Function 3: Send evidence to Gemini for analysis
def analyze_with_gemini(prompt):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        print("Error: Gemini API key not found.")
        raise SystemExit(1)

    client = genai.Client(api_key=api_key)

    print("\nSending evidence to Gemini...")

    response = client.interactions.create(
        model=MODEL_NAME,
        input=prompt,
        store=False
    )

    return response.output_text

# Function 4: Save AI analysis
def save_ai_analysis(analysis):

    output = {
        "target_domain": "owasp.org",
        "model": MODEL_NAME,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "analysis": analysis
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print("\nAI analysis saved successfully!")
    print("Output file:", OUTPUT_FILE)

# Main execution
def main():

    print("\nLoading correlated intelligence...")

    correlated_data = load_correlated_intelligence()

    print("Evidence loaded successfully!")

    print("\nBuilding AI analysis prompt...")

    prompt = build_analysis_prompt(correlated_data)

    print("\nStarting AI analysis...")

    analysis = analyze_with_gemini(prompt)

    print("\n--- GEMINI AI ANALYSIS ---")
    print(analysis)

    save_ai_analysis(analysis)


if __name__ == "__main__":
    main()
