from requests import get, post, delete
from pprint import pprint

pprint(
    get("http://127.0.0.1:8080/api/v2/jobs").json()
)  # корректный запрос на получение всех работ
pprint(
    get("http://127.0.0.1:8080/api/v2/jobs/1").json()
)  # корректный запрос на получение одной работы
pprint(get("http://127.0.0.1:8080/api/v2/jobs/100").json())  # работы нет в бд
pprint(get("http://127.0.0.1:8080/api/v2/jobs/q").json())  # неккоректный тип данных

pprint(post("http://127.0.0.1:8080/api/v2/jobs", json={}).json())  # пустой запрос
pprint(
    post("http://127.0.0.1:8080/api/v2/jobs", json={"job": "testing job"}).json()
)  # не все поля
pprint(
    post(
        "http://127.0.0.1:8080/api/v2/jobs",
        json={
            "job": "testing job",
            "work_size": 15,
            "collaborators": "1,2",
            "start_date": "2023-02-05 15:23:24.206534",
            "end_date": "2023-02-05 15:23:24.206535",
            "is_finished": 1,
            "team_leader": 1,
        },
    ).json()
)  # корректный запрос на добавление работы

pprint(delete("http://127.0.0.1:8080/api/v2/jobs/999").json())  # работы нет в бд
pprint(delete("http://127.0.0.1:8080/api/v2/jobs/7").json())  # корректный запрос