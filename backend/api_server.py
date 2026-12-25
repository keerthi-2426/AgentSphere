
from contextlib import asynccontextmanager
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from starlette.concurrency import run_in_threadpool

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.types import Command

from agentsphere.orchestrator.graph import build_graph


DB_PATH = Path(__file__).resolve().parent / "agentsphere_checkpoints.sqlite"


@asynccontextmanager
async def lifespan(app: FastAPI):
    with SqliteSaver.from_conn_string(str(DB_PATH)) as checkpointer:
        app.state.graph = build_graph(checkpointer)
        yield


app = FastAPI(
    title="AgentSphere API",
    description="Multi-Agent Data Intelligence Platform",
    version="1.0.0",
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ResearchRequest(BaseModel):
    topic: str = Field(min_length=3)


class ReviewRequest(BaseModel):
    approved: bool
    feedback: str = ""


def get_workflow_response(graph, config, result):
    state = graph.get_state(config).values
    interrupts = result.get("__interrupt__", [])

    if interrupts:
        interrupt_data = interrupts[0].value

        return {
            "status": "awaiting_approval",
            "thread_id": config["configurable"]["thread_id"],
            "topic": state.get("topic", ""),
            "verification": interrupt_data.get("verification", "")
        }

    if state.get("approved"):
        return {
            "status": "completed",
            "thread_id": config["configurable"]["thread_id"],
            "topic": state.get("topic", ""),
            "final_report": state.get("final_report", ""),
            "quality_status": state.get("quality_status", ""),
            "improvement_status": state.get("improvement_status", ""),
            "quality_check": state.get("quality_check", {})
        }

    return {
        "status": "rejected_or_stopped",
        "thread_id": config["configurable"]["thread_id"],
        "feedback": state.get("feedback", "")
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "AgentSphere API"
    }


@app.post("/api/research")
async def start_research(request: ResearchRequest):
    graph = app.state.graph

    thread_id = str(uuid4())

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    initial_state = {
        "topic": request.topic,
        "revision_count": 0
    }

    try:
        result = await run_in_threadpool(
            graph.invoke,
            initial_state,
            config
        )

        return get_workflow_response(graph, config, result)

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Research workflow failed: {str(error)}"
        )


@app.post("/api/research/{thread_id}/review")
async def review_research(thread_id: str, request: ReviewRequest):
    graph = app.state.graph

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    try:
        snapshot = await run_in_threadpool(
            graph.get_state,
            config
        )

        if not snapshot.values:
            raise HTTPException(
                status_code=404,
                detail="Research workflow not found."
            )

        if not snapshot.tasks or not any(
            task.interrupts for task in snapshot.tasks
        ):
            raise HTTPException(
                status_code=409,
                detail="This workflow is not waiting for approval."
            )

        decision = {
            "approved": request.approved,
            "feedback": request.feedback
        }

        result = await run_in_threadpool(
            graph.invoke,
            Command(resume=decision),
            config
        )

        return get_workflow_response(graph, config, result)

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Review failed: {str(error)}"
        )
