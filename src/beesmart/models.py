from pydantic import BaseModel, Field
from typing import List, Literal

# --- Models for User Input ---
class GenerationRequest(BaseModel):
    description: str

# --- Models for Ecosystem Maps ---
class Node(BaseModel):
    id: str = Field(description="A unique identifier for the node, e.g., 'customer_segment_1'.")
    label: str = Field(description="The display name of the actor on the map.")
    node_type: Literal["Customer", "Partner", "Competitor", "Supplier", "Company"]

class Edge(BaseModel):
    source_id: str = Field(description="The unique ID of the source node for the connection.")
    target_id: str = Field(description="The unique ID of the target node for the connection.")
    label: str = Field(description="A label describing the relationship, e.g., 'delivers value to'.")

class EcosystemMap(BaseModel):
    map_title: str = Field(description="A suitable title for the entire ecosystem map.")
    nodes: List[Node]
    edges: List[Edge]

# --- Models for BPMN Diagrams ---
class BpmnTask(BaseModel):
    id: str = Field(description="A unique ID for the task, e.g., 'task_submit_expense'.")
    name: str = Field(description="The label for the task that appears on the diagram.")

class BpmnSequenceFlow(BaseModel):
    id: str = Field(description="A unique ID for the sequence flow.")
    sourceRef: str = Field(description="The ID of the source element (e.g., a task).")
    targetRef: str = Field(description="The ID of the target element (e.g., a task).")

class BpmnProcess(BaseModel):
    id: str = Field(description="A unique ID for the process, e.g., 'process_expense_approval'.")
    name: str = Field(description="The name of the overall business process.")
    startEventId: str = Field(default="start_event", description="ID for the start event.")
    endEventId: str = Field(default="end_event", description="ID for the end event.")
    tasks: List[BpmnTask]
    flows: List[BpmnSequenceFlow]