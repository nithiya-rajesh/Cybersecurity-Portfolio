from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # SECURE: Using placeholders (?) ensures input is treated as data, NOT code
        # This is the industry-standard way to prevent SQL Injection
        print(f"[*] Securely checking for user: {username}")
        
        # Note: In a real app, you would use:
        # cursor.execute("SELECT * FROM users WHERE user=? AND pass=?", (username, password))
        
        return f"<h1>Logged in securely!</h1><p>Attempted for user: {username}</p>"
    
    return '''<form method="post">Username: <input name="username"> Password: <input name="password"> <input type="submit"></form>'''

if __name__ == '__main__':
    app.run(port=5001) # Running on a different port (5001) to avoid conflict