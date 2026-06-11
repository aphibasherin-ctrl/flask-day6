from flask import Flask, request, jsonify

app = Flask(__name__)

# Route 1: Student Information
@app.route('/student')
def student():
    return jsonify({
        "name": "James",
        "age": 20,
        "college": "ABC College"
    })

# Route 2: Course Information
@app.route('/course')
def course():
    return jsonify({
        "course_name": "Python Full Stack",
        "duration": "6 Months"
    })

# Route 3: Trainer Information
@app.route('/trainer')
def trainer():
    return jsonify({
        "trainer_name": "John",
        "experience": "5 Years"
    })

# Route 4: Add Student
@app.route('/add-student', methods=['POST'])
def add_student():
    data = request.json

    return jsonify({
        "message": "Student Added Successfully",
        "student": data
    })

if __name__ == '__main__':
    app.run(debug=True)
