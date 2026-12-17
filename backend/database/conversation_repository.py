
from database.database import get_connection


class ConversationRepository:

    def create_conversation(self, title="New Conversation"):
        connection = get_connection()

        try:
            cursor = connection.execute(
                """
                INSERT INTO conversations (title)
                VALUES (?)
                """,
                (title,)
            )

            connection.commit()

            return cursor.lastrowid

        finally:
            connection.close()

    def save_message(self, conversation_id, role, content):
        connection = get_connection()

        try:
            connection.execute(
                """
                INSERT INTO messages (
                    conversation_id,
                    role,
                    content
                )
                VALUES (?, ?, ?)
                """,
                (conversation_id, role, content)
            )

            connection.execute(
                """
                UPDATE conversations
                SET updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
                """,
                (conversation_id,)
            )

            connection.commit()

        finally:
            connection.close()

    def get_messages(self, conversation_id):
        connection = get_connection()

        try:
            rows = connection.execute(
                """
                SELECT id, conversation_id, role, content, timestamp
                FROM messages
                WHERE conversation_id = ?
                ORDER BY id ASC
                """,
                (conversation_id,)
            ).fetchall()

            return [dict(row) for row in rows]

        finally:
            connection.close()

    def get_all_conversations(self):
        connection = get_connection()

        try:
            rows = connection.execute(
                """
                SELECT id, title, created_at, updated_at
                FROM conversations
                ORDER BY updated_at DESC
                """
            ).fetchall()

            return [dict(row) for row in rows]

        finally:
            connection.close()

    def delete_conversation(self, conversation_id):
        connection = get_connection()

        try:
            connection.execute(
                """
                DELETE FROM conversations
                WHERE id = ?
                """,
                (conversation_id,)
            )

            connection.commit()

        finally:
            connection.close()
