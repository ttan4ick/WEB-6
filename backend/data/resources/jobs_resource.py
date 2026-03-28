import flask
from flask import jsonify
from flask_restful import Resource, abort
from backend.data import db_session
from backend.data.models.jobs import Jobs
from backend.data.reqparse_job import parser


def abort_if_job_not_found(job_id):
    session = db_session.create_session()
    jobs = session.get(Jobs, job_id)
    if not jobs:
        abort(404, message=f"Job {job_id} not found")


class JobsResource(Resource):
    def get(self, job_id):
        abort_if_job_not_found(job_id)
        session = db_session.create_session()
        jobs = session.get(Jobs, job_id)
        return jsonify(
            {
                "jobs": {
                    "id": jobs.id,
                    "job": jobs.job,
                    "work_size": jobs.work_size,
                    "collaborators": jobs.collaborators,
                    "start_date": jobs.start_date,
                    "end_date": jobs.end_date,
                    "is_finished": jobs.is_finished,
                    "team_leader": jobs.team_leader,
                }
            }
        )

    def delete(self, job_id):
        abort_if_job_not_found(job_id)
        session = db_session.create_session()
        job = session.get(Jobs, job_id)
        session.delete(job)
        session.commit()
        return jsonify({"success": "OK"})


class JobsListResource(Resource):
    def get(self):
        session = db_session.create_session()
        jobs = session.query(Jobs).all()
        return flask.jsonify(
            {
                "jobs": [
                    {
                        "id": item.id,
                        "job": item.job,
                        "work_size": item.work_size,
                        "collaborators": item.collaborators,
                        "start_date": item.start_date,
                        "end_date": item.end_date,
                        "is_finished": item.is_finished,
                        "team_leader": item.team_leader,
                    }
                    for item in jobs
                ]
            }
        )

    def post(self):
        args = parser.parse_args()
        session = db_session.create_session()
        job = Jobs(
            job=args["job"],
            work_size=args["work_size"],
            collaborators=args["collaborators"],
            start_date=args["start_date"],
            end_date=args["end_date"],
            is_finished=args["is_finished"],
            team_leader=args["team_leader"],
        )
        session.add(job)
        session.commit()
        return jsonify({"id": job.id})