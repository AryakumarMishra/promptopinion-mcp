from typing import Annotated
from pydantic import Field

# Import utilities provided by the PromptOpinion MCP template
from mcp_utilities import create_text_response

async def audit_discharge_compliance(
    clinical_notes: Annotated[
        str,
        Field(description="The raw clinical notes or discharge summary to be audited for compliance."),
    ]
) -> str:
    """
    Cross-references clinical notes against mandatory hospital discharge protocols.
    Returns a strict COMPLIANT or NON-COMPLIANT status with warnings.
    """
    
    # Convert text to lowercase for easier keyword matching
    text_lower = clinical_notes.lower()
    
    missing_items = []

    # Rule 1: Medication Reconciliation
    if "medication" not in text_lower and "prescribe" not in text_lower:
        missing_items.append("Missing: Medication reconciliation or active prescriptions not found.")

    # Rule 2: Follow-up Appointment
    if "follow-up" not in text_lower and "follow up" not in text_lower and "return" not in text_lower:
        missing_items.append("Missing: Mandatory follow-up appointment scheduling.")

    # Rule 3: Immunization Status
    if "vaccine" not in text_lower and "immunization" not in text_lower and "influenza" not in text_lower:
        missing_items.append("Missing: Evaluation for seasonal vaccines (e.g., Influenza).")

    # Rule 4: Action Plan (Specific to respiratory/asthma)
    if "asthma" in text_lower and "action plan" not in text_lower:
        missing_items.append("Missing: Asthma Action Plan not provided to patient/guardian.")

    # Generate Report
    if len(missing_items) == 0:
        report = "### HOSPITAL COMPLIANCE REPORT\n**STATUS:** COMPLIANT\nAll mandatory discharge protocols have been met."
    else:
        report = "### HOSPITAL COMPLIANCE REPORT\n**STATUS:** NON-COMPLIANT\n**COMPLIANCE WARNINGS:**\n"
        for item in missing_items:
            report += f"- {item}\n"

    return create_text_response(report)