from flask import Flask, request, jsonify
import pymysql
import hashlib

app = Flask(__name__)
DB_NAME = "db.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS USERS (
            UserId INTEGER PRIMARY KEY AUTOINCREMENT,
            UserName TEXT UNIQUE NOT NULL,
            UserPassword TEXT NOT NULL,
            Mail TEXT UNIQUE NOT NULL

     CREATE TABLE IF NOT EXISTS users  (
        "username"	INTEGER,
        "password_hash"	INTEGER,
        "email"	TEXT,
        "type"	TEXT,
        PRIMARY KEY("username")
)
        );
    """)
    conn.commit()
    conn.close()
