from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates

db = SQLAlchemy()

# Define Models here
class Exercise(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)
    category = db.Column(db.String)
    equipment_needed = db.Column(db.Boolean)

    # Model Relationships
    workout_exercises = db.relationship('WorkoutExercises', back_populates='exercise')
    workouts = db.relationship(
        'Workout',
        secondary='workout_exercises',
        viewonly=True
    )

    # Validations
    @validates('name')
    def validate_name(self, key, value):
        if not value or not value.strip():
            raise ValueError("Exercise name cannot be empty")
        return value

    @validates('category')
    def validate_category(self, key, value):
        if not value or not value.strip():
            raise ValueError("Exercise category cannot be empty")
        return value

class Workout(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)

    # Model Relationships
    workout_exercises = db.relationship('WorkoutExercises', back_populates = 'workout')
    exercises = db.relationship(
        'Exercise',
        secondary='workout_exercises',
        viewonly=True
    )

    # Constraints
    __table_args__ = (
        db.CheckConstraint('duration_minutes > 0'),
    )


class WorkoutExercises(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey('workout.id'))
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercise.id'))
    reps = db.Column(db.Integer, nullable=False)
    sets = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)

    # Model Relationships
    workout = db.relationship('Workout', back_populates = 'workout_exercises')
    exercise = db.relationship('Exercise', back_populates='workout_exercises')

    # Constraints
    __table_args__ = (
        db.CheckConstraint('reps > 0'),
    )