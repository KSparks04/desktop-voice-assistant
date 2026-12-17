
import asyncio


class AssistantBridge:
    def __init__(self, loop, event_manager):
        self.loop = loop
        self.event_manager = event_manager

    def publish(self, event, status, message, **extra):
        data = {
            "event": event,
            "status": status,
            "message": message,
            **extra
        }

        return asyncio.run_coroutine_threadsafe(
            self.event_manager.broadcast(data),
            self.loop
        )
