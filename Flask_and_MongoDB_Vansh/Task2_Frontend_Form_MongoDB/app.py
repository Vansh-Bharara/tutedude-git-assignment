from dotenv import load_dotenv
from flask import Flask, request, render_template, redirect, url_for
import os
import pymongo
from pymongo.errors import PyMongoError

load_dotenv()

app = Flask(__name__)
MONGO_URI = os.getenv('MONGO_URI')

client = pymongo.MongoClient(MONGO_URI)
db = client.test
collection = db['form-data']

@app.route('/', methods=["GET", "POST"])
def index():
    if request.method=="GET":
        return render_template('form.html')

    form_data = dict(request.form)
    print(form_data)
    
    try:
        if not MONGO_URI:
            raise ValueError("MONGO_URI is missing in .env")
        
        collection.insert_one(form_data)
        return redirect(url_for('success'))
    except (PyMongoError, ValueError) as exc :
        return render_template('form.html', error=f"Failed to upload data : {exc}"),500

@app.route('/todo')
def todopage():
    return render_template('todo.html')

@app.route('/success', methods=["GET"])
def success():
    return render_template('success.html')

if __name__=="__main__":
    app.run(debug=True)