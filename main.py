# main.py
# Your very first FastAPI application

from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr

# This creates your API application
# Think of "app" as the entire restaurant
app = FastAPI()

# This is your first ENDPOINT
# An endpoint = one specific thing your API can do
#
# @app.get("/") means:
# "When someone visits the homepage (/) using a GET request,
#  run this function"
@app.get("/")
def read_root():
    # Whatever this function returns
    # gets sent back as the response
    return {"message": "Hello! My first API is working!"}


# A second endpoint
@app.get("/about")
def about():
    return {
        "project": "FastAPI Basics",
        "author": "Ayush Sankhyan",
        "purpose": "Learning to build APIs"
    }
# ─────────────────────────────────────────────────────────
# PATH PARAMETER — part of the URL itself
# ─────────────────────────────────────────────────────────
# Example: /greet/Ayush  →  name = "Ayush"
@app.get("/greet/{name}")
def greet(name: str):
    return {"message": f"Hello, {name}! Welcome to FastAPI."}


# ─────────────────────────────────────────────────────────
# MULTIPLE PATH PARAMETERS
# ─────────────────────────────────────────────────────────
# Example: /add/5/10  →  a = 5, b = 10
@app.get("/add/{a}/{b}")
def add_numbers(a: int, b: int):
    result = a + b
    return {"a": a, "b": b, "sum": result}


# ─────────────────────────────────────────────────────────
# QUERY PARAMETER — comes after a ? in the URL
# ─────────────────────────────────────────────────────────
# Example: /search?keyword=python&limit=5
@app.get("/search")
def search(keyword: str, limit: int = 10):
    # limit: int = 10  means "default to 10 if not provided"
    return {
        "keyword": keyword,
        "limit": limit,
        "message": f"Searching for '{keyword}', max {limit} results"
    }


# ─────────────────────────────────────────────────────────
# DEFINE THE SHAPE OF DATA YOU EXPECT
# ─────────────────────────────────────────────────────────
# This is a Pydantic model — it describes exactly
# what fields the incoming data should have
class User(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(gt=0, lt=120)  # must be greater than 0, less than 120
    email: EmailStr  # must be a valid email format


# ─────────────────────────────────────────────────────────
# POST ENDPOINT — receives data in the request BODY
# ─────────────────────────────────────────────────────────
@app.post("/users")
def create_user(user: User):
    # FastAPI automatically:
    # 1. Reads the JSON sent by the user
    # 2. Validates it matches the User model
    # 3. Gives you a ready-to-use "user" object
    return {
        "message": f"User {user.name} created successfully!",
        "details": {
            "name": user.name,
            "age": user.age,
            "email": user.email
        }
    }