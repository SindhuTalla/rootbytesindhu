# AI Recon Analyst
# Main execution controller

from modules.domain_parser import main as run_domain_collection
from modules.dns_collector import main as run_dns_collection
from scripts.ct_collector import main as run_ct_collection
from modules.ct_parser import main as run_ct_parser
from modules.subdomain_analyzer import main as run_subdomain_analysis
from modules.infrastructure_analyzer import main as run_infrastructure_analysis
from modules.email_security_analyzer import main as run_email_security_analysis
from modules.evidence_engine import main as run_evidence_engine
from modules.confidence_classifier import main as run_confidence_classifier
from modules.evidence_correlator import main as run_evidence_correlator
from modules.ai_analyzer import main as run_ai_analysis

def main():

    print("=" * 50)
    print("       AI RECON ANALYST")
    print("=" * 50)

    print("\n[1] Starting Domain Information Collection...")
    run_domain_collection()

    print("\n[2] Starting DNS Intelligence Collection...")
    run_dns_collection()

    print("\n[3] Starting Certificate Transparency Collection...")
    run_ct_collection()

    print("\n[4] Starting Certificate Transparency Parsing...")
    run_ct_parser()

    print("\n[5] Starting Subdomain Intelligence Analysis...")
    run_subdomain_analysis()

    print("\n[6] Starting Public Infrastructure Intelligence...")
    run_infrastructure_analysis()

    print("\n[7] Starting Email Security Analysis...")
    run_email_security_analysis()

    print("\n[8] Starting Evidence Intelligence Engine...")
    run_evidence_engine()

    print("\n[9] Starting Confidence Classification...")
    run_confidence_classifier()

    print("\n[10] Starting Evidence Correlation...")
    run_evidence_correlator()

    print("\n[11] Starting AI-Powered Evidence Analysis...")
    run_ai_analysis()

    print("\n[+] All reconnaissance stages completed!")


if __name__ == "__main__":
    main()
