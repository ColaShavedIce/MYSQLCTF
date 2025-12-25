from flask import Flask,render_template,request, jsonify
import mysql.connector

app = Flask(__name__)

conn = mysql.connector.connect(
    host="shavedice.dpdns.org",
    user="user1",
    password="cola",
    database="mydb"
)
@app.route('/')
def index():
    return render_template("hello.html")
@app.route('/input', methods=["POST"])
def input():
    data = request.get_json()
    username = data.get("username", "")
    cursor = conn.cursor(buffered=True)
    input = "SELECT * FROM users WHERE id = '" + username + "';"
    cursor.execute(input)
    for row in cursor.fetchall():
        user_id = row[0] 
        user_name = row[1] 
        user_url = row[2] 
        return jsonify({"id":user_id,"name": user_name,"url": user_url})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
