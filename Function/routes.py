from flask import Flask, render_template, request
from Connection.connection import Connect 


db = Connect() 
#connecting to the database
conn = db.get_connection()
curr = conn.cursor()

conn.close()
app = Flask("Unisource-Pipeline")

@app.route("/")
def home():
    pass

@app.route("/syllabi", methods=['GET'])
def get_syllabi(): 
    syllabus = []
    syllabus.append(curr.execute("SELECT * FROM syllabus"))
    
    return syllabus, 200

@app.route("/syllabi/<id>", methods=['DELETE'])
def delete_syllabus(id):
    curr.execute("DELETE FROM syllabus WHERE pk_id= %s",(id))
    conn.commit() 
    
    return {"message":"Delete Syallbus {id}"}, 200 

    
    
    

    
    

