
class ConversationSession:
    def __init__(self):
        self.active_conversation_id = None

    def set_active(self, conversation_id: int):
        self.active_conversation_id = conversation_id

    def get_active(self):
        return self.active_conversation_id


conversation_session = ConversationSession()
