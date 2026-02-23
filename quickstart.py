from pymongo import MongoClient
import datetime
from flask import Flask, request, render_template, redirect
from bson.objectid import ObjectId

app = Flask(__name__)

connect = MongoClient("mongodb://localhost:27017/")
db = connect["database"]
user = db["collection"]

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        try:
            task_content = request.form['content']
            user.insert_one({
                "task": task_content,
                "time": datetime.datetime.now(datetime.timezone.utc)
            })
            return redirect('/')
        except Exception as e:
            return f' Problem adding task: {e} '
    else:
        all_task = user.find()
        return render_template('welcome.html', all_tasks=all_task)
    
@app.route("/delete/<id>/")
def delete(id):
    try:
        user.delete_one({"_id":ObjectId(id)})
        return redirect('/')
    except Exception as e:
        return f'problem is {e}'

@app.route('/update/<_id>/',methods=['GET','POST'])
def update(_id):
    if request.method=='POST':
        try:
            task_to_update=request.form['content']
            newvalue={"$set":{"task":task_to_update}}
            user.update_one({"_id":ObjectId(_id)},newvalue)
            return redirect('/')
        except Exception as e:
            return f'problem in adding {e}'
    else:
        task=user.find_one({"_id":ObjectId(_id)})
        return render_template('updating.html',taski=task)
            



if __name__ == "__main__":
    app.run(debug=True)
    