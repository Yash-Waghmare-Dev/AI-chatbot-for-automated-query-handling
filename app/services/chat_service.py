from .nlp_service import NLPService
from .gemini_service import GeminiService
from ..utils.db_helper import DatabaseConnection

class ChatService:

    def __init__(self):
        self.nlp_service = NLPService()
        self.gemini_service = GeminiService()

    def process_customer_query(self, user_id, customer_question):

        faq_answer, confidence = self.nlp_service.find_relavent_faq(customer_question)

        if faq_answer and confidence >= 0.6:
            answer = faq_answer
            answer_source = 'FAQ'

        else:
            answer = self.gemini_service.generate_response(customer_question)
            answer_source = 'GEMINI'

        self.save_chat_history(user_id, customer_question, answer, answer_source)

        return {
            'answer' : answer,
            'source' : answer_source,
            'confidence' : confidence if answer_source == 'FAQ' else None
        }
    

    def save_chat_history(self, user_id, customer_question, chatbot_answer, answer_source):
        try:
            query = 'INSERT INTO chat_history (user_id, customer_question, chatbot_answer, answer_source) VALUES (%s, %s, %s, %s)'


            DatabaseConnection.execute_query(query, (user_id, customer_question, chatbot_answer, answer_source), fetch=False)

        except Exception as e:
            print(f'Error saving chat history : {str(e)}')