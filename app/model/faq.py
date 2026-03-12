from datetime import datetime

class FAQ:

    TABLE_NAME = 'adminFaq'

    def __init__(self, id, question, answer, created_at=None, updated_at=None):
        self.id = id
        self.question = question
        self.answer = answer
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()

        