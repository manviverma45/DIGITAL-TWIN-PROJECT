from pymongo import MongoClient

MONGO_URI = "mongodb+srv://vermamanvi216_db_user:FAYFszXk87cAkYFp@cluster0.aiqts94.mongodb.net/smart_city?retryWrites=true&w=majority"

try:
    client = MongoClient(MONGO_URI)

    db = client["smart_city"]
    traffic_collection = db["traffic"]

    print("✅ MongoDB Atlas Connected Successfully")

except Exception as e:
    print("❌ MongoDB Error:", e)