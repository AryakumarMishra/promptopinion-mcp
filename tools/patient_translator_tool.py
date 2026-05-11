from typing import Annotated
from pydantic import Field

# Import utilities
from mcp_utilities import create_text_response

async def translate_to_layman(
    clinical_text: Annotated[
        str,
        Field(description="The medical text, diagnosis, or medications to be translated into plain English."),
    ]
) -> str:
    """
    Translates clinical jargon into an 8th-grade reading level patient care plan.
    """
    
    # Our "Literacy Collection" hardcoded as a dictionary for perfect retrieval
    glossary = {
        "hypertension": "High blood pressure",
        "tachycardia": "A fast heart rate",
        "dyspnea": "Shortness of breath",
        "spirometry": "A simple breathing test to check how well your lungs are working",
        "inhaled corticosteroid": "A daily 'preventer' inhaler that reduces swelling in your lungs",
        "albuterol": "A fast-acting 'reliever' inhaler to quickly open your airways",
        "fluticasone": "Your daily maintenance inhaler to prevent asthma attacks",
        "cyanosis": "Bluish tint to the lips or fingernails (Go to the ER immediately)"
    }

    translated_text = clinical_text

    # Search the input text for jargon and append definitions
    detected_jargon = []
    for term, definition in glossary.items():
        if term.lower() in clinical_text.lower():
            detected_jargon.append(f"- **{term.capitalize()}**: {definition}")

    # Build the Patient-Friendly Template
    patient_plan = "### YOUR DAILY RECOVERY PLAN\n\n"
    
    patient_plan += "**What Your Doctor Says:**\n"
    # We ask the LLM to read this output and summarize the rest nicely
    patient_plan += "(LLM_INSTRUCTION: Briefly summarize the patient's status here in simple terms)\n\n"
    
    patient_plan += "**Medical Terms Explained:**\n"
    if detected_jargon:
        for item in detected_jargon:
            patient_plan += f"{item}\n"
    else:
        patient_plan += "- No complex medical terms detected.\n"

    patient_plan += "\n**When to Call 911 (Red Flags):**\n"
    patient_plan += "- Extreme difficulty breathing or 'sucking in' of the skin around your ribs.\n"
    patient_plan += "- Bluish tint to your lips or fingernails.\n"
    patient_plan += "- Unable to speak in full sentences."

    return create_text_response(patient_plan)