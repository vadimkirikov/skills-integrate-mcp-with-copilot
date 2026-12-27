# Mergington High School Activities API

A FastAPI application that lets students view extracurricular activities and lets authenticated teachers manage enrollment.

## Features

- View all available extracurricular activities
- View current participants
- Teacher-only student registration and unregistration

## Getting Started

1. Install the dependencies:

   ```
   pip install fastapi uvicorn
   ```

2. Configure the teacher account in the server environment. Do not commit credentials:

   ```
   export TEACHER_USERNAME=teacher
   export TEACHER_PASSWORD='<assigned-password>'
   ```

   Set a strong, unique password. Basic authentication encodes credentials but does not encrypt them, so use HTTPS outside local development.

3. Run the application:

   ```
   uvicorn app:app --app-dir src --reload
   ```

4. Open your browser and go to:
   - API documentation: http://localhost:8000/docs
   - Alternative documentation: http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint                                                          | Description                                                            |
| ------ | ----------------------------------------------------------------- | ---------------------------------------------------------------------- |
| GET    | `/activities`                                                     | Get all activities and current participants (public)                   |
| POST   | `/teacher/login`                                                  | Validate teacher credentials                                           |
| POST   | `/activities/{activity_name}/signup?email=student@mergington.edu` | Register a student (teacher credentials required)                      |
| DELETE | `/activities/{activity_name}/unregister?email=student@mergington.edu` | Unregister a student (teacher credentials required)                 |

The website keeps teacher credentials in page memory only; logging out or reloading the page clears them. Teacher credentials are configured with `TEACHER_USERNAME` and `TEACHER_PASSWORD` on the server and are not stored in the repository.

## Data Model

The application uses a simple data model with meaningful identifiers:

1. **Activities** - Uses activity name as identifier:

   - Description
   - Schedule
   - Maximum number of participants allowed
   - List of student emails who are signed up

2. **Students** - Uses email as identifier:
   - Name
   - Grade level

All data is stored in memory, which means data will be reset when the server restarts.
