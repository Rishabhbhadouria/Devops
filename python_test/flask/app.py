from flask import Flask , request ,render_template
from datetime import datetime
app = Flask(__name__)
@app.route('/')
def home():
    day_of_week = datetime.now().strftime("%A")
    return render_template('index.html', day_of_week=day_of_week)
@app.route('/about')
def about():
    name=request.values.get('name')
 
    age=request.values.get('age')
    
    # ans={
    #     'Name':name,
    #     'Age':age
    # } 
    result='Name: '+name+' Age: '+age
    return result

if __name__=='__main__':
    app.run(debug=True)
