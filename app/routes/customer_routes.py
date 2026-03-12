from flask import Blueprint, request, jsonify, redirect, render_template, flash, abort
from flask_login import login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from ..model.user import User
from ..utils.decorators import role_required
from ..utils.db_helper import DatabaseConnection
from ..services.chat_service import ChatService


customer_bp = Blueprint(
    'customer',
    __name__,
    url_prefix='/customer'
)

chat_service = ChatService()



@customer_bp.route('/customer-dashboard', methods=['GET'])
@login_required
@role_required(['customer'])
def customer_dashboard():
    return render_template('customer_panal.html')


@customer_bp.route('/send-message', methods=['POST'])
@login_required
@role_required(['customer'])
def send_message():
    try:
        data = request.get_json()
        customer_question = data.get('message')

        if not customer_question:
            return jsonify({"error": "Message can't empty"}), 400

        result = chat_service.process_customer_query(current_user.id, customer_question)

        return jsonify({
            'answer' : result['answer'],
            'source': result['source'],
            'confidence': result['confidence']
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    


@customer_bp.route('/get-chat-history', methods=['GET'])
@login_required
@role_required(['customer'])
def get_chat_history():
    try:
        query = '''SELECT id, customer_question, chatbot_answer, answer_source, created_at
                    FROM chat_history WHERE user_id = %s
                    ORDER BY created_at DESC LIMIT 50
                '''
        chats = DatabaseConnection.execute_query(query, (current_user.id,), fetch=True)

        chat_list = [
            {
                'id': chat[0],
                'question': chat[1],
                'answer' : chat[2],
                'source': chat[3],
                'timestamp' : str(chat[4])
            }
            for chat in chats
        ]

        return jsonify({'chats': chat_list}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500