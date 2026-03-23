# Task Tracker Web Application

A Flask-based web application for managing tasks with priority levels.

## Features
- Add tasks with a priority level (1-5)
- Remove tasks
- Tasks automatically sorted by priority (1 = highest, 5 = lowest)
- Tasks saved to a local file so they persist between sessions

## Prerequisites
- Python 3.x
- pip

## Installation
1. Clone or download this project
2. Navigate to the project folder:
   cd code
3. Install dependencies:
   pip install flask

## Running the App
1. Start the Flask server:
   python3 app.py
2. Open your browser and go to:
   http://127.0.0.1:5000

## Project Structure
- app.py — Flask backend, handles routes and task logic
- templates/index.html — Frontend web interface
- tasks.json — Local storage file for saved tasks
- task_tracker.py — Original CLI version of the app

## API Routes
- GET / — Display all tasks sorted by priority
- POST /add — Add a new task
- GET /remove/<index> — Remove a task by index