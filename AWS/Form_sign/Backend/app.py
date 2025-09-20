from flask import Flask , request 
from dotenv import load_dotenv
import os
import pymongo

app = Flask(__name__)
MONGO_URI = os.getenv('MONGO_URI')
client=pymongo.MongoClient(MONGO_URI)
db = client.test1
collection = db['Form_Sign']
@app.route('/submit', methods=['POST'])
def submit():
    
    form_data=dict(request.json)
    collection.insert_one(form_data)
    return "Data submitted successfullly!  "

@app.route('/view_data')
def view_data():
    data = collection.find()
    data=list(data)
    for item in data:
        print(item)
        del item['_id']
    data={
        'form_data': data
    }
    return data

if __name__=='__main__':
    app.run(host='0.0.0.0',port=9000,debug=True)
