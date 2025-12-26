from flask import Flask
from dotenv import load_dotenv
from app.extensions.mongo import mongo

load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config.from_object("app.config.config.Config")

    mongo.init_app(app)

    from app.routes.todo_routes import todo_bp
    app.register_blueprint(todo_bp, url_prefix="/api/todos")

    return app