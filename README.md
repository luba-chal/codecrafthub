Project Overview and Description
CodeCraftHub is a simple personalized learning platform for developers. It allows developers to track courses they want to learn and provides a REST API for course management.

Features List
Use Python with Flask framework
Store course data in a simple JSON text file
No authentication or user management needed
Focus on learning REST API basics
Add, edit, delete, and view courses
View course details
Filter courses by status
Sort courses by name
Installation Instructions
To install CodeCraftHub, follow these steps:

Clone the repository:
$ git clone https://github.com/username/codecrafthub.git

Change directory to the project folder:
$ cd codecrafthub

Install the required dependencies:
$ pip install flask

Run the application:
$ python app.py

How to Run the Application
To run the application, follow these steps:

Clone the repository:
$ git clone https://github.com/username/codecrafthub.git

Change directory to the project folder:
$ cd codecrafthub

Install the required dependencies:
$ pip install flask

Run the application:
$ python app.py

API Endpoints Documentation
Here is a list of API endpoints for CodeCraftHub:

POST /api/courses - Add a new course
GET /api/courses - Get all courses
GET /api/courses/{id} - Get a specific course
PUT /api/courses/{id} - Update a course
DELETE /api/courses/{id} - Delete a course
To use these endpoints, send HTTP requests to the appropriate URLs. For example:

To add a new course, send a POST request to /api/courses with a JSON payload containing the course details.
To get all courses, send a GET request to /api/courses.
To get a specific course, send a GET request to /api/courses/{id}, where {id} is the ID of the course you want to retrieve.
To update a course, send a PUT request to /api/courses/{id} with a JSON payload containing the updated course details.
To delete a course, send a DELETE request to /api/courses/{id}.
Testing Instructions
To test the CodeCraftHub API, you can use cURL commands to send HTTP requests to the appropriate endpoints. You can also use a tool like Postman to send HTTP requests.

Here are some example cURL commands to test the API:

Add a new course:
$ curl -X POST -H "Content-Type: application/json" -d '{"name": "React Native App Development", "description": "Learn how to build mobile applications using React Native", "target_date": "2023-04-01", "status": "Not Started"}' localhost:5000/api/courses

Get all courses:
$ curl localhost:5000/api/courses

Get a specific course:
$ curl localhost:5000/api/courses/2

Update a course:
$ curl -X PUT -H "Content-Type: application/json" -d '{"name": "Django Web Development", "description": "Learn how to build web applications using Django", "target_date": "2023-03-01", "status": "Completed"}' localhost:5000/api/courses/2

Delete a course:
$ curl -X DELETE localhost:5000/api/courses/2

Troubleshooting Common Issues
If you get an error message saying "No module named 'flask'", you may need to install Flask using pip:
$ pip install flask

If you get an error message saying "No module named 'os'", you may need to install the os module using pip:
$ pip install os

If you get an error message saying "No module named 'json'", you may need to install the json module using pip:
$ pip install json

Project Structure Explanation
The app.py file is the main application file that runs the Flask server.
The api folder contains the courses.py file that defines the course data and the course API endpoints.
The test folder contains the test_courses.py file that defines the test cases for the course API endpoints.
The README.md file is this document that explains how to install, use, and test the CodeCraftHub project.