from flask import Flask, request, jsonify
from db_config import get_connection
from security import encrypt_password

app = Flask(__name__)

@app.route("/register", methods=["POST"])
def register():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    encrypted_password = encrypt_password(password)

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (%s, %s)",
            (username, encrypted_password)
        )
        conn.commit()
        return jsonify({"message": "User registered securely"})
    except:
        return jsonify({"message": "User already exists or error occurred"})

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    conn = get_connection()
    cursor = conn.cursor()

    # SAFE QUERY (prevents SQL Injection)
    cursor.execute(
        "SELECT password FROM users WHERE username = %s",
        (username,)
    )
    result = cursor.fetchone()

    if result:
        return jsonify({"message": "Login successful (SQL Injection prevented)"})
    else:
        return jsonify({"message": "Invalid credentials"})

if __name__ == "__main__":
    app.run(debug=True)