import json
import os
from flask import Flask, jsonify, request
from dotenv import load_dotenv
from flask import Flask, request, render_template, redirect, url_for
import pymongo
from pymongo.errors import PyMongoError

load_dotenv()

app = Flask(__name__)

MONGO_URI = os.getenv('MONGO_URI')

client = pymongo.MongoClient(MONGO_URI)
db = client.test
collection = db['form-data']

backend_data_file_path = os.path.join(os.path.dirname(__file__),'backend_file_data.json')

@app.route('/api',methods=["GET"])
def get_api():
    file = open(backend_data_file_path,'r')
    data = json.load(file)
    return jsonify(data)

@app.route('/submittodoitem', methods=["POST"])
def submit_todo_item():
    form_data = dict(request.form)
    try:
        collection.insert_one(form_data)
        return "Data updated successfully"
    except:
        return "Failed to upload data"


if __name__=="__main__":
    app.run(debug=True)