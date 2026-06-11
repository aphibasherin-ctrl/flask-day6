from flask import Flask

app = Flask(__name__)

# Route: /hello/<name>
@app.route('/hello/<name>')
def hello(name):
    return f"Hello {name}"

# Route: /student/<student_name>
@app.route('/student/<student_name>')
def student(student_name):
    return f"Welcome {student_name}"

if __name__ == '__main__':
    app.run(debug=True)