import asyncio
from fastapi import APIRouter, Depends
from starlette.responses import StreamingResponse
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter()

async def fake_agent_response():
    for i in range(10):
        yield f"data: Thinking... step {i+1}\n\n"
        await asyncio.sleep(0.5)
    yield "data: Done!\n\n"

@router.get("/agent/stream")
async def agent_stream(current_user: User = Depends(get_current_user)):
    return StreamingResponse(fake_agent_response(), media_type="text/event-stream")

