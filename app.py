
from app import create_app
from app.utils.db_helper import DatabaseConnection


app = create_app()

with app.app_context():
    try:
        conn = DatabaseConnection.get_connection()

        if conn:
            cursor = conn.cursor()
            cursor.execute('SELECT 1') 
            cursor.close()
            conn.close()
            print('Database conn seccessfully')

        else:
            print('Database not conn')
    
    except Exception as e:
        print('Database Error:', str(e))

if __name__ == '__main__':
    app.run(debug=True, host='localhost')