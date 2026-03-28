from flask import Flask, render_template, make_response, jsonify
from flask_restful import Api

from backend.data import db_session
from backend.data.models.users import User
from backend.data.models.jobs import Jobs
from backend.data.db_session import global_init
from backend.data.resources import users_resources
from backend.data.resources import jobs_resource

app = Flask(__name__)
app.config["SECRET_KEY"] = "yandexlyceum_secret_key"
api = Api(app)


@app.errorhandler(404)
def not_found(error):
    return make_response(jsonify({"error": "Not found"}), 404)


@app.route("/")
def index():
    session = db_session.create_session()
    jobs = session.query(Jobs).all()
    users = session.query(User).all()
    names = {name.id: (name.surname, name.name) for name in users}
    return render_template("index.html", jobs=jobs, names=names)


if __name__ == "__main__":
    global_init("backend/db/mars_explorer.db")
    api.add_resource(users_resources.UsersListResource, "/api/v2/users")
    api.add_resource(users_resources.UsersResource, "/api/v2/users/<int:user_id>")
    api.add_resource(jobs_resource.JobsListResource, "/api/v2/jobs")
    api.add_resource(jobs_resource.JobsResource, "/api/v2/jobs/<int:job_id>")
    app.run(port=8080, host="127.0.0.1")