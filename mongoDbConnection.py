from pymongo import MongoClient
import certifi


def create_connection() -> MongoClient:
    return MongoClient(
        'mongodb+srv://cseresnyesferenc_db_user:5PunLwEEsXyGHKhK@cluster0.3x5d97c.mongodb.net/?appName=Cluster0',
        tlsCAFile=certifi.where())

