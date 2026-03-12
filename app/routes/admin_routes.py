from flask import Blueprint, request, jsonify, redirect, render_template, flash, abort
from flask_login import login_required, current_user
from ..model.user import User
from ..utils.decorators import role_required
from ..utils.db_helper import DatabaseConnection


admin_bp = Blueprint(
    'admin_user',
    __name__,
    url_prefix='/admin'
)



@admin_bp.route('/admin-dashboard', methods=['GET'])
@login_required
@role_required(['admin'])
def admin_dashboard():
    return render_template('admin_panal.html')


@admin_bp.route('/get-faqs', methods=['GET'])
@login_required
@role_required(['admin'])
def get_faqs():
    try:
        query = 'SELECT id, question, answer, created_at FROM adminFaq ORDER BY created_at DESC'
        faqs = DatabaseConnection.execute_query(query, fetch=True)

        faq_list = [
            {
                'id':faq[0],
                'question':faq[1],
                'answer':faq[2],
                'created_at':faq[3]
            }
            for faq in faqs
        ]

        return jsonify({'faqs' : faq_list}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    

@admin_bp.route('/create-faq', methods=['POST'])
@login_required
@role_required(['admin'])
def create_faq():
    try:
        data = request.get_json()
        question = data.get('question')
        answer = data.get('answer')

        if not question or not answer:
            return jsonify({'error': 'Question and answer are required'}), 400
        
        query = 'INSERT INTO adminFaq (question, answer) VALUES (%s, %s)'
        DatabaseConnection.execute_query(query, (question, answer), fetch=False)

        return jsonify({'message': 'FAQ created successfully'}), 201
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    

@admin_bp.route('/update-faq/<int:faq_id>', methods=['PUT'])
@login_required
@role_required(['admin'])
def update_faq(faq_id):
    try:
        data = request.get_json()
        question = data.get('question')
        answer = data.get('answer')

        if not answer or not question:
            return jsonify({'error': 'Question and Answer are required'}), 400
        
        query = 'UPDATE adminFaq SET question = %s, answer = %s, updated_at = CURRENT_TIMESTAMP WHERE id = %s'

        DatabaseConnection.execute_query(query, (question, answer, faq_id), fetch=False)

        return jsonify({'message': 'FAQ update successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    

@admin_bp.route('/delete-faq/<int:faq_id>', methods=['DELETE'])
@login_required
@role_required(['admin'])
def delete_faq(faq_id):
    try:
        query = 'DELETE FROM adminFaq WHERE id = %s'
        DatabaseConnection.execute_query(query, (faq_id,), fetch=False)

        return jsonify({"message": "FAQ deleted successfully"}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500