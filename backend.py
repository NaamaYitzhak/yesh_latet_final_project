from flask import Flask, request, jsonify
import pymysql
import hashlib

app = Flask(__name__)
DB_NAME = "db.db"