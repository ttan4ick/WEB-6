import flask
from flask import jsonify
from flask_restful import Resource, abort
from werkzeug.security import generate_password_hash
from backend.data import db_session
from backend.data.models.users import User
from backend.data.reqparse_user import parser


def abort_if_user_not_found(user_id):
    session = db_session.create_session()
    users = session.get(User, user_id)
    if not users:
        abort(404, message=f"User {user_id} not found")


def set_password(password):
    return generate_password_hash(password)


class UsersResource(Resource):
    def get(self, user_id):
        abort_if_user_not_found(user_id)
        session = db_session.create_session()
        users = session.get(User, user_id)
        return jsonify(
            {
                "users": {
                    "id": users.id,
                    "surname": users.surname,
                    "name": users.name,
                    "age": users.age,
                    "position": users.position,
                    "speciality": users.speciality,
                    "address": users.address,
                    "email": users.email,
                    "hashed_password": users.hashed_password,
                    "modified_date": users.modified_date,
                }
            }
        )

    def delete(self, user_id):
        abort_if_user_not_found(user_id)
        session = db_session.create_session()
        user = session.get(User, user_id)
        session.delete(user)
        session.commit()
        return jsonify({"success": "OK"})


class UsersListResource(Resource):
    def get(self):
        session = db_session.create_session()
        users = session.query(User).all()
        return flask.jsonify(
            {
                "users": [
                    {
                        "id": item.id,
                        "surname": item.surname,
                        "name": item.name,
                        "age": item.age,
                        "position": item.position,
                        "speciality": item.speciality,
                        "address": item.address,
                        "email": item.email,
                        "hashed_password": item.hashed_password,
                        "modified_date": item.modified_date,
                    }
                    for item in users
                ]
            }
        )

    def post(self):
        args = parser.parse_args()
        session = db_session.create_session()
        user = User(
            name=args["name"],
            surname=args["surname"],
            age=args["age"],
            address=args["address"],
            email=args["email"],
            position=args["position"],
            speciality=args["speciality"],
            hashed_password=set_password(args["hashed_password"]),
        )
        session.add(user)
        session.commit()
        return jsonify({"id": user.id})