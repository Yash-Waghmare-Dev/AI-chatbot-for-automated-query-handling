import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from ..utils.db_helper import DatabaseConnection


class NLPService:

    def __init__(self):
        self.threshold = 0.3
        self.stop_words = list(stopwords.words('english'))
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words=self.stop_words,
            ngram_range=(1, 2)
        )

    def preprocess_text(self, text):
        token = word_tokenize(text.lower())
        return ' '.join([word for word in token if word.isalnum() and word not in self.stop_words])
    
    def tfidf_similarity(self, customer_question, faq_questions):
        all_texts = [customer_question] + faq_questions

        tfidf_matrix = self.vectorizer.fit_transform(all_texts)

        customer_vector = tfidf_matrix[0]
        similarities = cosine_similarity(customer_vector, tfidf_matrix[1:])

        return similarities[0]
    
    def find_relavent_faq(self, customer_question):
        try:
            query = 'SELECT id, question, answer FROM adminFaq'
            faqs = DatabaseConnection.execute_query(query, fetch=True)

            if not faqs:
                return None, 0
            
            faq_questions = [faq[1] for faq in faqs]

            similarites = self.tfidf_similarity(customer_question, faq_questions)

            best_index = similarites.argmax()
            best_score = similarites[best_index]

            if best_score >= self.threshold:
                faq_answer = faqs[best_index][2]
                return faq_answer, best_score
            
            return None, 0
        
        except Exception as e:
            print(f'NLP Service Error : {str(e)}')
            return None, 0