# Workout Application Backend


## Users can:
- View all workouts or retrieve an individual workout
- Create and delete workouts
- View all exercises or retrieve an individual exercise
- Create and delete exercises
- Add exercises to workouts while tracking repetitions, sets, and duration


## Technologies Used:
- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite


## Installation
1) Clone the repository
```bash
git clone https://github.com/vanessamzuniga-beep/Flask-SQLAlchemy-Workout-Application-Backend.git
```

2) Navigate to project
```bash
cd Flask-SQLAlchemy-Workout-Application-Backend
```

3) Install project dependencies
```bash
pipenv install
```

4) Activate virtual environment
```bash
pipenv shell
```


## Database Setup
1) Navigate to the server directory
```bash
cd server
```

2) Apply database migrations
```bash
pipenv run flask --app app db upgrade
```

3) Populate the database with sample data
```bash
pipenv run python seed.py
```


## Running the Application
- Start the Flask development server
```bash
pipenv run python app.py
```


## API Endpoints
|Method|Endpoint|Description|
|---|---|---|
| GET | `/workouts` | Retrieve all workouts |
| GET | `/workouts/<id>` | Retrieve a workout by ID |
| POST | `/workouts` | Create a workout |
| DELETE | `/workouts/<id>` | Delete a workout |
| GET | `/exercises` | Retrieve all exercises |
| GET | `/exercises/<id>` | Retrieve an exercise by ID |
| POST | `/exercises` | Create an exercise |
| DELETE | `/exercises/<id>` | Delete an exercise |
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout |
