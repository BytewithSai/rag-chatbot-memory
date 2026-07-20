import os

import faiss
import numpy as np

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker


load_dotenv()

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# =====================================================
# DATABASE SETUP
# =====================================================

# SQLite Database URL
DATABASE_URL = "sqlite:///database.db"

# Create Database Engine
engine = create_engine(DATABASE_URL)

# Create Session Factory
Session = sessionmaker(bind=engine)

# Base Class for ORM Models
Base = declarative_base()


# =====================================================
# CHAT TABLE
# =====================================================

class Chat(Base):
    __tablename__ = "chat"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    role = Column(String)
    message = Column(String)


# Create Table (if it doesn't already exist)
Base.metadata.create_all(engine)

# =====================================================
# VECTOR DATABASE (FAISS)
# =====================================================

# all-MiniLM-L6-v2 generates 384-dimensional embeddings
EMBEDDING_DIMENSION = 384

# Maximum L2 distance allowed for a memory to be considered relevant
SIMILARITY_THRESHOLD = 1.2

# Create FAISS Index
index = faiss.IndexFlatL2(EMBEDDING_DIMENSION)

# Maps FAISS vector IDs to chat metadata
vector_map = {}

# Keeps track of the next vector ID
curr_vector_map_id = 0


# =====================================================
# CREATE EMBEDDING
# =====================================================

def create_embedding(text):
    """
    Converts text into a FAISS-ready embedding.
    """

    embedding = embedding_model.encode(text)

    embedding = np.array([embedding]).astype("float32")

    return embedding


# =====================================================
# LOAD EXISTING DATABASE INTO FAISS
# =====================================================

def load_data_to_vector():

    global curr_vector_map_id

    db = Session()

    chats = db.query(Chat).all()

    db.close()

    print(f"Loading {len(chats)} chats into FAISS...")

    for chat in chats:

        vector = create_embedding(chat.message)

        index.add(vector)

        vector_map[curr_vector_map_id] = {
            "db_id": chat.id,
            "user_id": chat.user_id,
            "role": chat.role,
            "message": chat.message
        }

        curr_vector_map_id += 1

    print("FAISS loaded successfully.")



# =====================================================
# SAVE MESSAGE
# =====================================================

def save_message(user_id, role, message):

    global curr_vector_map_id

    db = Session()

    chat = Chat(
        user_id=user_id,
        role=role,
        message=message
    )

    db.add(chat)
    db.commit()

    db.refresh(chat)

    # -------------------------------
    # Add the new message to FAISS
    # -------------------------------

    vector = create_embedding(message)

    index.add(vector)

    vector_map[curr_vector_map_id] = {
        "db_id": chat.id,
        "user_id": chat.user_id,
        "role": chat.role,
        "message": chat.message
    }

    curr_vector_map_id += 1

    db.close()


# =====================================================
# SEARCH SIMILAR MESSAGES
# =====================================================

def search_similar_message(user_id, query, top_k=3):

    query_vector = create_embedding(query)

    distances, indices = index.search(query_vector, top_k)

    print("\n========== FAISS Search ==========")

    for rank, idx in enumerate(indices[0]):
        print(
            f"Rank: {rank+1} | "
            f"Index: {idx} | "
            f"Distance: {distances[0][rank]:.4f}"
        )

    print("==================================\n")

    results = []

    for rank, idx in enumerate(indices[0]):

        if idx == -1:
            continue

        distance = float(distances[0][rank])

        # Ignore unrelated memories
        if distance > SIMILARITY_THRESHOLD:
            continue

        chat_data = vector_map.get(idx)

        if chat_data is None:
            continue

        # Ignore memories from other users
        if chat_data["user_id"] != user_id:
            continue

        results.append({
            "role": chat_data["role"],
            "message": chat_data["message"],
            "distance": distance
        })

    return results


# =====================================================
# DELETE CHAT HISTORY
# =====================================================

def delete_chat_history(user_id):

    global index
    global vector_map
    global curr_vector_map_id

    db = Session()

    db.query(Chat).filter(Chat.user_id == user_id).delete()

    db.commit()
    db.close()

    # Reset FAISS
    index = faiss.IndexFlatL2(EMBEDDING_DIMENSION)

    vector_map = {}

    curr_vector_map_id = 0

    # Reload remaining chats
    load_data_to_vector()