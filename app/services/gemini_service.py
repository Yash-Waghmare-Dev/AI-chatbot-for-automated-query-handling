import google.generativeai as genai
import os

class GeminiService:

    def __init__(self):
        api_key = os.getenv('GEMINI_API_KEY')
        # print(api_key)
        if not api_key:
            raise ValueError('Gemini api key not found')
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')



    def generate_response(self, customer_question):
        try:
            prompt = f''' You are the helpful customer support chatbot.
            Answer the following qesution in a clear and concise way (max 150 words):
            Question : {customer_question}
            '''

            response = self.model.generate_content(prompt)
            return response.text
        
        except Exception as e:
            print(f'Gemini Api Error : {str(e)}')
            return f"I apologize, but i couldn't generate the response. Error: {str(e)}"