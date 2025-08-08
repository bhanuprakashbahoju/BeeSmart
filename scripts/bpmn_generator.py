# In a new file, e.g., bpmn_generator.py

from pydantic import BaseModel, Field
from typing import List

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