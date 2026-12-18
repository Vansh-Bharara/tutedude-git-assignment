import json
import os
from flask import Flask, jsonify

app = Flask(__name__)

backend_data_file_path = os.path.join(os.path.dirname(__file__),'backend_file_data.json')

@app.route('/api',methods=["GET"])
def get_api():
    file = open(backend_data_file_path,'r')
    data = json.load(file)
    return jsonify(data)

if __name__=="__main__":
    app.run(debug=True)