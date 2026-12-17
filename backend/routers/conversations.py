
from fastapi import APIRouter, HTTPException, Response
from pydantic import BaseModel

from database.conversation_repository import ConversationRepository
from services.conversation_session import conversation_session
router = APIRouter()
repository = ConversationRepository()


class ConversationCreate(BaseModel):
    title: str = "New Conversation"


@router.post("/conversations")
def create_conversation(data: ConversationCreate):
    conversation_id = repository.create_conversation(data.title)
    conversation_session.set_active(conversation_id)
    return {
        "id": conversation_id,
        "title": data.title,
    }
@router.post("/conversations/{conversation_id}/activate")
def activate_conversation(conversation_id: int):
    conversations = repository.get_all_conversations()

    if not any(c["id"] == conversation_id for c in conversations):
        raise HTTPException(404, detail="Conversation not found")

    conversation_session.set_active(conversation_id)

    return {"active_conversation_id": conversation_id}

@router.get("/conversations")
def get_conversations():
    return repository.get_all_conversations()


@router.get("/conversations/{conversation_id}/messages")
def get_messages(conversation_id: int):
    conversations = repository.get_all_conversations()

    if not any(c["id"] == conversation_id for c in conversations):
        raise HTTPException(
            status_code=404,
            detail="Conversation not found",
        )

    return repository.get_messages(conversation_id)


@router.delete("/conversations/{conversation_id}")
def delete_conversation(conversation_id: int):
    conversations = repository.get_all_conversations()

    if not any(c["id"] == conversation_id for c in conversations):
        raise HTTPException(
            status_code=404,
            detail="Conversation not found",
        )

    repository.delete_conversation(conversation_id)

    return Response(status_code=204)
