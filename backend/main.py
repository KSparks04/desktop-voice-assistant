
import asyncio
import threading

from contextlib import asynccontextmanager
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from database.database import init_db
from routers.conversations import router as conversations_router
from event_manager import event_manager
from assistant_bridge import AssistantBridge
from assistant_main import main as assistant_main


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()

    loop = asyncio.get_running_loop()

    bridge = AssistantBridge(loop, event_manager)
    stop_event = threading.Event()

    assistant_thread = threading.Thread(
        target=assistant_main,
        kwargs={
            "bridge": bridge,
            "stop_event": stop_event
        },
        daemon=True
    )

    assistant_thread.start()

    yield

    stop_event.set()

    await asyncio.to_thread(
        assistant_thread.join,
        2
    )


app = FastAPI(lifespan=lifespan)
app.include_router(
    conversations_router,
    prefix="/api",
    tags=["Conversations"],
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {"message": "Assistant API is running!"}


@app.get("/status")
async def get_status():
    return {"status": "idle"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await event_manager.connect(websocket)

    await websocket.send_json({
        "event": "connected",
        "status": "idle",
        "message": "Connected to assistant!"
    })

    try:
        while True:
            await websocket.receive_text()

    except WebSocketDisconnect:
        event_manager.disconnect(websocket)
