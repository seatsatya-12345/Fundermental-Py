from src.config.mongo import collection
from bson import ObjectId
from datetime import datetime
import math

def insert_teacher(first_name, last_name, email):
    now = datetime.utcnow()
    result = collection("teachers").insert_one({
        "first_name": first_name,
        "last_name": last_name,
        "photo": None,
        "email": email,
        "created_at": now,
        "updated_at": now
    })
    return result.inserted_id

def find_teacher(oid):
    return collection("teachers").find_one({"_id": oid})

def find_teachers(page, size, search_email):
    skip = size * (page - 1)

    query = {}
    if search_email:
        query = {"email": {"$regex": search_email, "$options": "i"}}

    return list(
        collection("teachers")
        .find(query)
        .sort("created_at", -1)
        .skip(skip)
        .limit(size)
    )

def paginate(size, search_email):
    query = {}
    if search_email:
        query = {"email": {"$regex": search_email, "$options": "i"}}

    total = collection("teachers").count_documents(query)
    pages = math.ceil(total / size)
    return total, pages

def delete_teacher(oid):
    collection("teachers").delete_one({"_id": oid})

def update_teacher(oid, first_name, last_name, email):
    collection("teachers").update_one(
        {"_id": oid},
        {"$set": {
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "updated_at": datetime.utcnow()
        }}
    )

def update_teacher_photo(oid, url):
    collection("teachers").update_one(
        {"_id": oid},
        {"$set": {"photo": url}}
    )
