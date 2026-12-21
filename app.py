import pickle
from pathlib import Path
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)
FEATURES = ['math score', 'reading score', 'writing score']
with open(Path(__file__).resolve().parent / 'model.pkl', 'rb') as f:
    model = pickle.load(f)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = error = None
    if request.method == 'POST':
        try:
            scores = [float(request.form[key]) for key in ['math', 'reading', 'writing']]
            if not all(0 <= score <= 100 for score in scores):
                raise ValueError('Invalid score')
            result = model.predict(pd.DataFrame([scores], columns=FEATURES))[0]
        except (ValueError, KeyError):
            error = 'Enter all three scores between 0 and 100.'
    return render_template('index.html', result=result, error=error), 400 if error else 200

if __name__ == '__main__':
    app.run()
