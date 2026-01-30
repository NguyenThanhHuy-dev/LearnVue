from flask import Flask
from flask_cors import CORS
from flask import request


app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, Flask!"

CORS(app)

posts = [
    {"id": 1, "title": "First Post", "body": "This is the first post."},
    {"id": 2, "title": "Second Post", "body": "This is the second post."},
]

@app.route('/posts', methods=['GET', 'POST'])
def handlePosts():
    if request.method == 'POST':
        data = request.json
        posts.append(data)
        return {"message": "Post created", "data": data}, 201
    
    return {"posts": posts}

@app.route('/posts/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    global posts
    posts = [post for post in posts if post['id'] != post_id]
    return {"message": "Post deleted"}, 200



if __name__ == '__main__':
    app.run(debug=True)
    