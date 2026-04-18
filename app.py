from flask import Flask, render_template, request
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/result')
def result():
    a = int(request.args.get('a'))
    b = int(request.args.get('b'))
    return render_template('result.html', result=a+b)

app.run(debug=True)
