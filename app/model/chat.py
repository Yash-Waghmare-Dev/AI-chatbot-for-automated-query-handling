from datetime import datetime

class ChatHistory:
    TABLE_NAME = 'chat_history'

    def __init__(self, id, user_id, customer_question, chatbot_answer, answer_source, created_at=None):
        self.id = id
        self.user_id = user_id
        self.customer_question = customer_question
        self.chatbot_answer = chatbot_answer
        self.answer_source = answer_source
        self.created_at = created_at or datetime.utcnow()
