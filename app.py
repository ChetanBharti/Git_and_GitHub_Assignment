from flask import Flask, jsonify, request, render_template_string, json

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>TO-DO List</h2>

    <form>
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

    return f"Sucessfully submitted: {item_name} - {item_description}"

if __name__ == "__main__":
    app.run(debug=True)
