from fastapi import FastAPI, Response
from .models import GenerationRequest, EcosystemMap
from .services import generate_ecosystem_map, generate_bpmn_process, to_bpmn_xml

app = FastAPI(
    title="BeeSmart AI Generation Service",
    description="An API for generating structured diagrams from text.",
)

@app.get("/", summary="Root endpoint to check service status")
def read_root():
    return {"status": "BeeSmart AI Service is running"}

@app.post("/generate/ecosystem-map", response_model=EcosystemMap, summary="Generate an Ecosystem Map")
def generate_map_endpoint(request: GenerationRequest):
    """
    Accepts a text description and returns a structured Ecosystem Map in JSON format.
    """
    ecosystem_map = generate_ecosystem_map(request.description)
    return ecosystem_map

@app.post("/generate/bpmn", summary="Generate a BPMN 2.0 Diagram")
def generate_bpmn_endpoint(request: GenerationRequest):
    """
    Accepts a text description and returns a BPMN 2.0 diagram in XML format.
    """
    generated_process = generate_bpmn_process(request.description)
    bpmn_xml = to_bpmn_xml(generated_process)
    return Response(content=bpmn_xml, media_type="application/xml")