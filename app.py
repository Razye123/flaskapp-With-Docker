from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'mysql_db'),
        user=os.environ.get('DB_USER', 'root'),
        password=os.environ.get('DB_PASSWORD', 'password123'),
        database=os.environ.get('DB_NAME', 'myapp')
    )

@app.route('/')
def home():
    return '''
    <h1>🐳 Flask + MySQL Docker App</h1>
    <p>App is running successfully!</p>
    <p>Connected to MySQL Database</p>
    '''

@app.route('/health')
def health():
    try:
        db = get_db()
        return '''
        <h2>✅ Database Connected!</h2>
        <p>Everything working perfectly</p>
        '''
    except Exception as e:
        return f'<h2>❌ DB Error: {str(e)}</h2>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
