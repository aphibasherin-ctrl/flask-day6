from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/student')
def student():
    return jsonify({
        "name": "Hiba sherin",
        "age": 19,
        "branch": "B.Voc Mobile application development"
    })

if __name__ == "__main__":
    app.run(debug=True)
    from flask import Flask

app = Flask(__name__)

@app.route('/hello/<name>')
def hello(name):
    return f"Hello {hiba}"

@app.route('/student/<student_name>')
def student(student_name):
    return f"Welcome {hiba}"

if __name__ == '__main__':
    app.run(debug=True)