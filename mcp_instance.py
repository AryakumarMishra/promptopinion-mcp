from mcp.server.fastmcp import FastMCP
from tools.patient_age_tool import get_patient_age
from tools.patient_allergies_tool import get_patient_allergies
from tools.patient_id_tool import find_patient_id
from tools.discharge_extractor_tool import extract_discharge_data
from tools.compliance_auditor_tool import audit_discharge_compliance
from tools.patient_translator_tool import translate_to_layman

mcp = FastMCP("Python Template", stateless_http=True, host="0.0.0.0")

_original_get_capabilities = mcp._mcp_server.get_capabilities

def _patched_get_capabilities(notification_options, experimental_capabilities):
    caps = _original_get_capabilities(notification_options, experimental_capabilities)
    caps.model_extra["extensions"] = {
        "ai.promptopinion/fhir-context": {
            "scopes": [
                {"name": "patient/Patient.rs", "required": True},
                {"name": "patient/Observation.rs"},
                {"name": "patient/MedicationStatement.rs"},
                {"name": "patient/Condition.rs"},
            ]
        }
    }
    return caps

mcp._mcp_server.get_capabilities = _patched_get_capabilities



mcp.tool(name="GetPatientAge", description="Gets the age of a patient.")(get_patient_age)
mcp.tool(name="GetPatientAllergies", description="Gets the known allergies of a patient.")(get_patient_allergies)
mcp.tool(name="FindPatientId", description="Finds a patient id given a first name and last name")(find_patient_id)

mcp.add_tool(extract_discharge_data, name="extract_discharge_data", description="Fetches structured vitals and meds from FHIR.")
mcp.add_tool(audit_discharge_compliance, name="audit_discharge_compliance", description="Checks clinical text against hospital rules.")
mcp.add_tool(translate_to_layman, name="translate_to_layman", description="Translates clinical text into a patient-friendly care plan.")