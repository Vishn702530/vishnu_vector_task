from fastapi import APIRouter
from .schemas import PipelineData, PipelineResponse
from .service import is_dag

router = APIRouter()

@router.post('/pipelines/parse', response_model=PipelineResponse)
def parse_pipeline(pipeline: PipelineData):
    num_nodes = len(pipeline.nodes)
    num_edges = len(pipeline.edges)
    is_dag_result = is_dag(pipeline.nodes, pipeline.edges)
    return PipelineResponse(
        num_nodes=num_nodes,
        num_edges=num_edges,
        is_dag=is_dag_result
    )
