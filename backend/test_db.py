from database.conversation_repository import ConversationRepository

repository = ConversationRepository()

conversations = repository.get_all_conversations()

for conversation in conversations:
    print(f"\nConversation: {conversation['title']}")
    print(f"ID: {conversation['id']}")

    messages = repository.get_messages(conversation["id"])

    for message in messages:
        print(f"{message['role']}: {message['content']}")