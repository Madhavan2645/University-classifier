from flask import Flask, render_template, request
import pickle
import numpy as np
import pandas as pd

# Load model globally
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

app = Flask(__name__)

@app.route("/", methods=['GET', 'POST'])
def index():
    prediction = None
    
    if request.method == "POST":
        squery = request.form["student-query"]
        department = request.form["department"]
        deadline = float(request.form["deadline"])
        
        input_data = pd.DataFrame({
            'Student_Query': [squery],
            'Department': [department],
            'Days_To_Deadline': [deadline]
        })
        
        prediction = model.predict(input_data)[0]
    
    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=False)
