from marshmallow import Schema, fields, ValidationError

def validate_not_empty(value):
    if not value.strip():
        raise ValidationError("Field cannot be empty")

def validate_positive(value):
    if value <= 0:
        raise ValidationError("Value must be greater than zero")
    

class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate_not_empty)
    category = fields.Str(required=True, validate=validate_not_empty)
    equipment_needed = fields.Bool(required=True)

class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True)
    duration_minutes = fields.Int(required=True, validate=validate_positive)
    notes = fields.Str()

class WorkoutExercisesSchema(Schema):
    id = fields.Int(dump_only=True)
    exercise = fields.Nested(ExerciseSchema, dump_only=True)
    workout_id = fields.Int(required=True)
    exercise_id = fields.Int(required=True)
    reps = fields.Int(required=True, validate=validate_positive)
    sets = fields.Int()
    duration_seconds = fields.Int()