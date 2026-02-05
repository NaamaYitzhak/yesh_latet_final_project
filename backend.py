from flask import Flask, request, jsonify
import pymysql
import hashlib

app = Flask(__name__)

DB_CONFIG = {
    "host": "orcale2.kokodevs.me:3306",
    "user": "u25_WA9TySFnpp",        
    "password": "d+v2he7ooRpn4O1Nu=qgx!lh",
    "database": "s25_yeshlatet",
    "cursorclass": pymysql.cursors.Cursor
}

def get_db():
    return pymysql.connect(**DB_CONFIG)

def hash_password(password: str):
    return hashlib.sha256(password.encode()).hexdigest()

def is_valid_email(email: str) -> bool:
    return "@" in email and "." in email

def getFood():
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM food")
        food_items = cur.fetchall()
        return jsonify({"status": "success", "data": food_items})
    except pymysql.err.Error:
        return jsonify({"error": "Database error"}), 500
    finally:
        cur.close()
        conn.close()

















@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")
    email = data.get("email")

    if not username or not password or not email:
        return jsonify({"status": "error", "message": "Missing fields"}), 400

    if not is_valid_email(email):
        return jsonify({"status": "error", "message": "not a legit email"}), 400
    try:
        conn = get_db()
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO users (username, password_hash, email) VALUES (%s, %s, %s)",
            (username, hash_password(password), email)
        )

        conn.commit()
        cur.close()
        conn.close()

        return jsonify({"status": "Account created"})

    except pymysql.err.IntegrityError:
        return jsonify({"error": "Username or email exists"}), 409


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"status": "error", "message": "Missing fields"}), 400
    try:
        conn = get_db()
        cur = conn.cursor()

        cur.execute("SELECT password_hash FROM users WHERE username = %s", (username,))
        row = cur.fetchone()

        if not row:
            return jsonify({"status": "error", "message": "Invalid username or password"}), 401

        stored_pass = row[0]
        if stored_pass != hash_password(password):
            return jsonify({"status": "error", "message": "Invalid username or password"}), 401

        return jsonify({"status": "success", "message": "Login successful"})
    
    except pymysql.err.Error:
        return jsonify({"error": "Database error"}), 500
    finally:
        cur.close()
        conn.close()



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

