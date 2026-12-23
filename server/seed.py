#!/usr/bin/env python3

from app import app
from models import *
from datetime import date

with app.app_context():

    # reset data and add new example data, committing to db
    WorkoutExercises.query.delete()
    Workout.query.delete()
    Exercise.query.delete()
    db.session.commit()

    exercises = [
        Exercise(name="Running", category="Cardio", equipment_needed=False),
        Exercise(name="Push-ups", category="Strength", equipment_needed=False),
        Exercise(name="Cycling", category="Cardio", equipment_needed=True),
        Exercise(name="Squats", category="Strength", equipment_needed=False)
    ]

    db.session.add_all(exercises)
    db.session.commit()

    workouts = [
        Workout(date=date(2026, 12, 20), duration_minutes=45, notes="Morning cardio"),
        Workout(date=date(2026, 12, 21), duration_minutes=60, notes="Full body workout"),
        Workout(date=date(2026, 12, 22), duration_minutes=30, notes="Quick workout")
    ]

    db.session.add_all(workouts)
    db.session.commit()

    workout_exercises = [
        WorkoutExercises(workout=workouts[0], exercise=exercises[0], reps=1, sets=1, duration_seconds=1800),
        WorkoutExercises(workout=workouts[0], exercise=exercises[1], reps=12, sets=3),
        WorkoutExercises(workout=workouts[1], exercise=exercises[2], reps=1, sets=1, duration_seconds=1200),
        WorkoutExercises(workout=workouts[1], exercise=exercises[3], reps=15, sets=3),
        WorkoutExercises(workout=workouts[2], exercise=exercises[1], reps=10, sets=3)
    ]

    db.session.add_all(workout_exercises)
    db.session.commit()
