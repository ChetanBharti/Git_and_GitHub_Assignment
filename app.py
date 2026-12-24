from flask import Flask, jsonify, request, render_template_string, json
import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

app = Flask(__name__)

MONGO_URL = os.getenv("MONGO_URL")

client = MongoClient(MONGO_URL)

db = client["git_github_assignment"]

collection = db['todo_items']

@app.route("/")
def home():
    return """


    <h2>To-Do List</h2>

    <form action="/submittodoitem" method="POST">
    <label>Item Name:</label>
    <input type="text" name="itemName" required>
    <br><br>

     <label>Item ID:</label>
        <input type="text" name="itemID" required>
        <br><br>

    <label>Item UUID:</label>
            <input type="text" name="itemUUID" required>
            <br><br>
    
    <label>Item Hash:</label>
            <input type="text" name="itemHash" required>
            <br><br>

    <label>Item Description:</label>
    <textarea name="itemDescription" required></textarea>
    <br><br>


    <button type="submit">submit</button>
    </form>
    """    
@app.route("/api")
def api():
   with open("data.json","r") as file:
       data = json.load(file)
       return jsonify(data)
   
@app.route("/submittodoitem", methods =["POST"])
def sumit_todo():
    item_name = request.form.get("itemName")
    item_description = request.form.get("itemDescription")

    collection.insert_one({
        "itemName": item_name,
        "itemDescription" : item_description
    })

    return "TO-Do item submitted sucessfully!"

if __name__ == "__main__":
    app.run(debug=True)
