
class EventManager:
    def __init__(self):
        self.connections = []

    async def connect(self, websocket):
        await websocket.accept()
        self.connections.append(websocket)

    def disconnect(self, websocket):
        if websocket in self.connections:
            self.connections.remove(websocket)

    async def broadcast(self, event):
        for connection in self.connections.copy():
            try:
                await connection.send_json(event)
            except Exception:
                self.disconnect(connection)


event_manager = EventManager()
