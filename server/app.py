from flask import Flask, make_response, jsonify, request
from flask_migrate import Migrate
from schemas import WorkoutSchema, WorkoutExercisesSchema, ExerciseSchema
from marshmallow import ValidationError


from models import *

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)

db.init_app(app)

# Define Routes here
@app.route('/workouts', methods=['GET'])
def get_workouts():
    workouts = Workout.query.all()

    schema = WorkoutSchema(many=True)
    serialized_workouts = schema.dump(workouts)

    response = make_response(jsonify(serialized_workouts), 200)
    return response


@app.route('/workouts/<int:id>', methods=['GET'])
def get_workout_by_id(id):
    workout = Workout.query.filter_by(id=id).first()

    if workout is None:
        return make_response(jsonify({"error": "Workout not found"}), 404)

    serialized_workout = WorkoutSchema().dump(workout)
    serialized_workout["workout_exercises"] = WorkoutExercisesSchema(many=True).dump(workout.workout_exercises)

    response = make_response(jsonify(serialized_workout), 200)
    return response


@app.route('/workouts', methods=['POST'])
def create_workout():
    workout_data = request.get_json()
    try:
        validated_data = WorkoutSchema().load(workout_data)
    except ValidationError as error:
        return make_response(jsonify(error.messages), 400)
    new_workout = Workout(**validated_data)

    db.session.add(new_workout)
    db.session.commit()

    serialized_workout = WorkoutSchema().dump(new_workout)

    response = make_response(jsonify(serialized_workout), 201)
    return response 


@app.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    workout = Workout.query.filter_by(id=id).first()

    if workout is None:
        return make_response(jsonify({"error": "Workout not found"}), 404)

    WorkoutExercises.query.filter_by(workout_id=id).delete()

    db.session.delete(workout)
    db.session.commit()

    return make_response(jsonify({"message": "Workout deleted successfully"}), 200)


@app.route('/exercises', methods=['GET'])
def get_exercises():
    exercises = Exercise.query.all()

    schema = ExerciseSchema(many=True)
    serialized_exercises = schema.dump(exercises)

    response = make_response(jsonify(serialized_exercises), 200)
    return response


@app.route('/exercises/<int:id>', methods=['GET'])
def get_exercise_by_id(id):
    exercise = Exercise.query.filter_by(id=id).first()

    if exercise is None:
        return make_response(jsonify({"error": "Exercise not found"}), 404)

    serialized_exercise = ExerciseSchema().dump(exercise)
    serialized_exercise["workouts"] = WorkoutSchema(many=True).dump(exercise.workouts)

    response = make_response(jsonify(serialized_exercise), 200)
    return response


@app.route('/exercises', methods=['POST'])
def create_exercise():
        exercise_data = request.get_json()

        try:
            validated_data = ExerciseSchema().load(exercise_data)
        except ValidationError as error:
            return make_response(jsonify(error.messages), 400)

        new_exercise = Exercise(**validated_data)

        db.session.add(new_exercise)
        db.session.commit()

        serialized_exercise = ExerciseSchema().dump(new_exercise)

        response = make_response(jsonify(serialized_exercise), 201)
        return response


@app.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):
        exercise = Exercise.query.filter_by(id=id).first()

        if exercise is None:
            return make_response(jsonify({"error": "Exercise not found"}), 404)

        WorkoutExercises.query.filter_by(exercise_id=id).delete()

        db.session.delete(exercise)
        db.session.commit()

        return make_response(jsonify({"message": "Exercise deleted successfully"}), 200)


@app.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises', methods=['POST'])
def add_exercise_to_workout(workout_id, exercise_id):
        workout = Workout.query.filter_by(id=workout_id).first()
        exercise = Exercise.query.filter_by(id=exercise_id).first()

        if workout is None:
            return make_response(jsonify({"error": "Workout not found"}), 404)

        if exercise is None:
            return make_response(jsonify({"error": "Exercise not found"}), 404)

        workout_exercise_data = request.get_json()

        try:
            validated_data = WorkoutExercisesSchema().load({
                **workout_exercise_data,
                "workout_id": workout_id,
                "exercise_id": exercise_id
            })
        except ValidationError as error:
            return make_response(jsonify(error.messages), 400)

        new_workout_exercise = WorkoutExercises(**validated_data)

        db.session.add(new_workout_exercise)
        db.session.commit()

        serialized_workout_exercise = WorkoutExercisesSchema().dump(new_workout_exercise)

        response = make_response(jsonify(serialized_workout_exercise), 201)
        return response

if __name__ == '__main__':
    app.run(port=5555, debug=True)