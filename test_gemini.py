# Create a new file, e.g., final_bpmn_generator.py

import instructor
import google.generativeai as genai
import os
from pydantic import BaseModel, Field
from typing import List, Optional

# --- Final Pydantic Models ---
# These models now include fields for incoming and outgoing flow IDs
class BpmnTask(BaseModel):
    id: str
    name: str
    incoming: Optional[List[str]] = Field(default_factory=list, description="List of incoming sequence flow IDs.")
    outgoing: Optional[List[str]] = Field(default_factory=list, description="List of outgoing sequence flow IDs.")

class BpmnGateway(BaseModel):
    id: str
    name: Optional[str] = ""
    incoming: Optional[List[str]] = Field(default_factory=list)
    outgoing: Optional[List[str]] = Field(default_factory=list)

class BpmnEvent(BaseModel):
    id: str
    name: Optional[str] = ""
    incoming: Optional[List[str]] = Field(default_factory=list)
    outgoing: Optional[List[str]] = Field(default_factory=list)

class BpmnSequenceFlow(BaseModel):
    id: str
    name: Optional[str] = ""
    sourceRef: str
    targetRef: str

class BpmnProcess(BaseModel):
    id: str
    name: str
    start_events: List[BpmnEvent]
    end_events: List[BpmnEvent]
    tasks: Optional[List[BpmnTask]] = Field(default_factory=list)
    gateways: Optional[List[BpmnGateway]] = Field(default_factory=list)
    flows: List[BpmnSequenceFlow]

# --- Final XML Generation Function ---
def to_bpmn_xml(process: BpmnProcess) -> str:
    """Converts a BpmnProcess object to a complete, logic-only BPMN 2.0 XML string."""

    def format_flows(flows: List[str], direction: str) -> str:
        return "\n".join([f"      <bpmn:{direction}>{flow_id}</bpmn:{direction}>" for flow_id in flows])

    xml_elements = []
    for event in process.start_events:
        xml_elements.append(f'    <bpmn:startEvent id="{event.id}" name="{event.name}">\n{format_flows(event.outgoing, "outgoing")}\n    </bpmn:startEvent>')
    for task in process.tasks:
        xml_elements.append(f'    <bpmn:task id="{task.id}" name="{task.name}">\n{format_flows(task.incoming, "incoming")}\n{format_flows(task.outgoing, "outgoing")}\n    </bpmn:task>')
    for gateway in process.gateways:
         xml_elements.append(f'    <bpmn:exclusiveGateway id="{gateway.id}" name="{gateway.name}">\n{format_flows(gateway.incoming, "incoming")}\n{format_flows(gateway.outgoing, "outgoing")}\n    </bpmn:exclusiveGateway>')
    for event in process.end_events:
        xml_elements.append(f'    <bpmn:endEvent id="{event.id}" name="{event.name}">\n{format_flows(event.incoming, "incoming")}\n    </bpmn:endEvent>')
    
    xml_flows = "\n".join([f'    <bpmn:sequenceFlow id="{flow.id}" name="{flow.name}" sourceRef="{flow.sourceRef}" targetRef="{flow.targetRef}" />' for flow in process.flows])
    
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL"
                  targetNamespace="http://bpmn.io/schema/bpmn">
  <bpmn:process id="{process.id}" name="{process.name}" isExecutable="true">
{''.join(xml_elements)}
{xml_flows}
  </bpmn:process>
</bpmn:definitions>"""

def generate_bpmn_process(description: str) -> BpmnProcess:
    """Generates a complete BPMN process object including all flow cross-references."""
    genai.configure(api_key="")
    client = instructor.from_gemini(
        client=genai.GenerativeModel(model_name="models/gemini-2.0-flash"),
        mode=instructor.Mode.GEMINI_JSON,
    )
    print("Generating complete logical BPMN process...")

    prompt = f"""
    Model the following business process in BPMN 2.0.
    1.  Define all start events, end events, tasks, and exclusive gateways.
    2.  Define all sequence flows connecting the elements.
    3.  For each element (event, task, gateway), you MUST explicitly list the IDs of its incoming and outgoing sequence flows in the 'incoming' and 'outgoing' fields. This is critical.

    Process Description: {description}
    """
    
    bpmn_response = client.messages.create(
        messages=[{"role": "user", "content": prompt}],
        response_model=BpmnProcess,
        max_retries=2,
    )
    print("Process generation complete!")
    return bpmn_response

# --- Run the script ---
if __name__ == "__main__":
    input_description = "create ecomap representing of a simple business like paperboy rounds, taking the paper from the paper company, making rounds etc"
    
    generated_process = generate_bpmn_process(input_description)
    bpmn_xml_output = to_bpmn_xml(generated_process)

    print("\n--- Generated Complete BPMN 2.0 XML ---")
    print(bpmn_xml_output)

    file_path = "final_process.bpmn"
    with open(file_path, "w") as f:
        f.write(bpmn_xml_output)
    print(f"\nSaved to {file_path}. Use this file with the auto-layout tool.")