from flask import Flask, jsonify, request, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>My To-Do Application</h1>

    <form action="/submittodoitem" method="POST">
    <input name="itemName" placeholder="Item Name" required>
    <br><br>

    <textarea name="itemDescription" placeholder ="itemDescription" required></textarea>
    <br><br>

    <button type="submit">submit</button>
    </form>
    """    

@app.route("/api")
def api():
    return jsonify([
            {"name": "Learn Git"},
            {"name": "Practise Flask"}
        ])

@app.route("/submittodoitem", methods =["POST"])
def sumit_todo():
    item_name = request.form.get("itemName")
    item_description = request.form.get("itemDescription")

    return f"Sucessfully submitted: {item_name} - {item_description}"

if __name__ == "__main__":
    app.run(debug=True)
