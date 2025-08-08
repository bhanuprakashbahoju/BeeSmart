import instructor
import google.generativeai as genai
import os
from dotenv import load_dotenv
from .models import EcosystemMap, BpmnProcess

load_dotenv()

def get_gemini_client():
    """Configures and returns an instructor-patched Gemini client."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in environment variables.")
    
    genai.configure(api_key=api_key)
    
    client = instructor.from_gemini(
        client=genai.GenerativeModel(model_name="models/gemini-1.5-flash-latest"),
        mode=instructor.Mode.GEMINI_JSON,
    )
    return client

def generate_ecosystem_map(description: str) -> EcosystemMap:
    # ... (this function is correct and remains unchanged) ...
    client = get_gemini_client()
    print("Generating ecosystem map...")
    
    map_response = client.messages.create(
        messages=[{
            "role": "user",
            "content": f"You are an expert business analyst. Based on the following description, create a complete ecosystem map with all relevant nodes and the edges connecting them. Ensure all node IDs are unique so they can be linked by the edges.\n\nDescription: {description}"
        }],
        response_model=EcosystemMap
    )
    print("Map generation complete!")
    return map_response

def generate_bpmn_process(description: str) -> BpmnProcess:
    """Takes a process description and generates a structured BpmnProcess object."""
    client = get_gemini_client()
    print("Generating BPMN process...")

    # --- THE FIX IS HERE ---
    # Get default values directly from the model fields instead of creating an instance
    start_event_id = BpmnProcess.model_fields['startEventId'].get_default()
    end_event_id = BpmnProcess.model_fields['endEventId'].get_default()
    # -----------------------

    bpmn_response = client.messages.create(
        messages=[{
            "role": "user",
            # Use the variables in the f-string
            "content": f"Model the following business process. Create all necessary tasks and sequence flows. Ensure all IDs are unique. The first task must connect from '{start_event_id}' and the last task must connect to '{end_event_id}'.\n\nProcess: {description}"
        }],
        response_model=BpmnProcess
    )
    print("Process generation complete!")
    return bpmn_response

def to_bpmn_xml(process: BpmnProcess) -> str:
    # ... (this function is correct and remains unchanged) ...
    xml_tasks = "\n".join([f'    <task id="{task.id}" name="{task.name}" />' for task in process.tasks])
    xml_flows = "\n".join([f'    <sequenceFlow id="{flow.id}" sourceRef="{flow.sourceRef}" targetRef="{flow.targetRef}" />' for flow in process.flows])
    
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<definitions xmlns="http://www.omg.org/spec/BPMN/20100524/MODEL" 
             targetNamespace="http://bpmn.io/schema/bpmn">
  <process id="{process.id}" name="{process.name}" isExecutable="true">
    <startEvent id="{process.startEventId}" />
{xml_tasks}
    <endEvent id="{process.endEventId}" />
{xml_flows}
  </process>
</definitions>
"""