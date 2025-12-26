from app.extensions.mongo import mongo
from app.models.todo_model import todo_serializer
from bson.objectid import ObjectId

def create_todo(data):
    todo = {
        "title": data["title"],
        "completed": False
    }

    result = mongo.db.todos.insert_one(todo)
    todo["_id"] =  result.inserted_id
    return todo_serializer(todo)

def get_all_todos():
    todos = mongo.db.todos.find()
    return [todo_serializer(todo) for todo in todos]

def update_todo(todo_id, data):
    mongo.db.todos.update_one(
        {"_id": ObjectId(todo_id)},
        {"$set": data}
    )

    todo = mongo.db.todos.find_one({"_id": ObjectId(todo_id)})
    return todo_serializer(todo)

def delete_todo(todo_id):
    mongo.db.todos.delete_one(
        {"_id": ObjectId(todo_id)}
    )
    return {"message": "Todo deleted"}
