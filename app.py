from flask import Flask
from pymongo import MongoClient

app = Flask(__name__)

client = MongoClient("mongodb://mongo:27017/")
db = client["mydatabase"]
collection = db["visits"]

@app.route('/')
def home():
    visit = {"message": "Hi!"}
    collection.insert_one(visit)
    count = collection.count_documents({})
    return f"App is connected to MongoDB. Visit count: {count}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
