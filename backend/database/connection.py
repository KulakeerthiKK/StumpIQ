import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from dotenv import load_dotenv

# Load environment variables (will find .env in current or parent dirs)
load_dotenv()

# Get environment variables
MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "stumpiq")

# Initialize client and database variables
client = None
db = None

def connect_to_mongodb():
    """Connect to MongoDB Atlas and initialize the database."""
    global client, db
    try:
        # Create a new client and connect to the server
        client = MongoClient(MONGODB_URI)
        
        # Send a ping to confirm a successful connection
        client.admin.command('ping')
        print("Pinged your deployment. You successfully connected to MongoDB!")
        
        # Select the database
        db = client[DATABASE_NAME]
    except ConnectionFailure as e:
        print(f"Failed to connect to MongoDB: {e}")
        db = None

def get_database():
    """Returns the database instance."""
    return db
