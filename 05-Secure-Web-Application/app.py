from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

# Vulnerable Login Page (The "Before" state)
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # VULNERABLE: Direct string formatting (SQL Injection risk!)
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        
        return f"Executing Query: {query}" 
    
    return '''<form method="post">Username: <input name="username"> Password: <input name="password"> <input type="submit"></form>'''

if __name__ == '__main__':
    app.run(debug=True)