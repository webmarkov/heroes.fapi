from fastapi import FastAPI, Response, status, HTTPException
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional

# simulate id generator
from random import randrange

# Database connection
import pymysql.cursors

from . import models
from .database import engine, create_db_and_tables, SessionDep

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Connect to the database
while True:
    try:
        connection = pymysql.connect(host='localhost',
                                    user='root',
                                    password='t00r',
                                    database='fastapidb',
                                    charset='utf8mb4',
                                    cursorclass=pymysql.cursors.DictCursor)
        cursor = connection.cursor()
        print("Database connection successful")
        break
    except Exception as e:
        print("Database connection failed:", e)
        time.sleep(5)  # Wait for 5 seconds before retrying

# pydantic model
class Post(BaseModel):
    title: str
    content: str
    published: bool = False
    # rating: Optional[int] = None

# temporary posts storage in a dictionary
my_posts = [{"title": "title of post 1", "content": "content of post 1", "id": 1}]

@app.get("/")
def root():
    return {"message": "Hello World"}

# grabbing all the parameters from body
@app.post("/posts/create-body")
def create_post(payload: dict = Body(...)):
    print("Received payload:", payload)
    return {"message": "Item created", "payload": payload}

@app.post("/posts/create")
def create_post(post: Post):
    print("Received post:", post)
    print(post.dict())
    return {"message": "Post created", "post": post}

# Implementing crud operations
# Read all
@app.get("/posts")
def get_posts():
    cursor.execute(""" SELECT * FROM posts """)
    posts = cursor.fetchall()
    print("Posts from database:", posts)
    return {"data": posts}

def find_post(id):
    for post in my_posts:
        if post["id"] == id:
            return post
    return None

# Read one
@app.get("/posts/{id}")
def get_post(id: int, response: Response):
    # post = find_post(id)
    cursor.execute(""" SELECT * FROM posts WHERE id = %s """, (str(id),))
    post = cursor.fetchone()
    if not post:
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {"message": f"Post with id {id} not found"}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id {id} not found")
    return {"post_detail": post}

# Create, set the correct status code for the response
@app.post("/posts", status_code=status.HTTP_201_CREATED)
def create_post(post: Post):
    # post_dict = post.dict()
    # post_dict["id"] = randrange(0, 1000000)
    # my_posts.append(post_dict)
    # return {"message": "Post created", "post": post_dict}
    cursor.execute(""" INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) """, 
                    (post.title, post.content, post.published))
    new_post = cursor.fetchone()

    connection.commit()

    return {"data": new_post}

# Delete
def find_index_post(id):
    for index, post in enumerate(my_posts):
        if post["id"] == id:
            return index
    return None

@app.delete("/posts/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int):
    # index = find_index_post(id)
    # if index is None:
    #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id {id} not found")
    # my_posts.pop(index)

    cursor.execute(""" DELETE FROM posts WHERE id = %s """, (str(id),))
    deleted_post = cursor.fetchone()
    connection.commit()

    if deleted_post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id {id} not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

# Update the post title
@app.put("/posts/{id}")
def update_post_title(id: int, post: Post):
    # index = find_index_post(id)
    # if index is None:
    #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id {id} not found")
    
    # post_dict = post.dict()
    # post_dict["id"] = id
    # my_posts[index] = post_dict

    cursor.execute(""" UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s """,
                    (post.title, post.content, post.published, str(id)))
    updated_post = cursor.fetchone()
    connection.commit()
    if updated_post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id {id} not found")
    # return {"message": "Post updated", "post": post_dict}
    return {"message": "Post updated", "post": updated_post}