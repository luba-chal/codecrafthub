from flask import Flask, jsonify, request
import json
import os
from datetime import datetime

app = Flask(__name__)

DATA_FILE = "courses.json"

def load_courses():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump([], f)
        return []

    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_courses(courses):
    with open(DATA_FILE, "w") as f:
        json.dump(courses, f, indent=2)

def get_next_id(courses):
    if not courses:
        return 1
    return max(course["id"] for course in courses) + 1


@app.route("/api/courses", methods=["GET"])
def get_all_courses():
    courses = load_courses()
    return jsonify(courses)


@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    courses = load_courses()
    course = next((c for c in courses if c["id"] == course_id), None)

    if course:
        return jsonify(course)

    return jsonify({"error": "Course not found"}), 404


@app.route("/api/courses", methods=["POST"])
def add_course():
    data = request.get_json()

    required = ["name", "description", "target_date", "status"]
    for field in required:
        if field not in data:
            return jsonify({"error": f"Missing field {field}"}), 400

    courses = load_courses()

    new_course = {
        "id": get_next_id(courses),
        "name": data["name"],
        "description": data["description"],
        "target_date": data["target_date"],
        "status": data["status"],
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    courses.append(new_course)
    save_courses(courses)

    return jsonify(new_course), 201


@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    data = request.get_json()
    courses = load_courses()

    for course in courses:
        if course["id"] == course_id:
            course.update(data)
            save_courses(courses)
            return jsonify(course)

    return jsonify({"error": "Course not found"}), 404


@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    courses = load_courses()

    for course in courses:
        if course["id"] == course_id:
            courses.remove(course)
            save_courses(courses)
            return jsonify({"message": "Course deleted"})

    return jsonify({"error": "Course not found"}), 404


if __name__ == "__main__":
    print("CodeCraftHub API is starting...")
    app.run(debug=True, port=5000)