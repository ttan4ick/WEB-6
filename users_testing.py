from requests import get, post, delete
from pprint import pprint

pprint(
    get("http://127.0.0.1:8080/api/v2/users").json()
)  # корректный запрос на получение всех пользователей
pprint(
    get("http://127.0.0.1:8080/api/v2/users/1").json()
)  # коррекстный запрос на получение одного пользователя
pprint(get("http://127.0.0.1:8080/api/v2/users/100").json())  # пользователя нет в бд
pprint(get("http://127.0.0.1:8080/api/v2/users/q").json())  # неккоректный тип данных

pprint(post("http://127.0.0.1:8080/api/v2/users", json={}).json())  # пустой запрос
pprint(
    post("http://127.0.0.1:8080/api/v2/users", json={"name": "testing user"}).json()
)  # не все поля
pprint(
    post(
        "http://127.0.0.1:8080/api/v2/users",
        json={
            "name": "testing user",
            "position": "testing",
            "surname": "testing",
            "age": 20,
            "address": "testing",
            "speciality": "testing",
            "hashed_password": "testing",
            "email": "testing@mars.org",
        },
    ).json()
)  # корректный запрос на добавление пользователя

pprint(delete("http://127.0.0.1:8080/api/v2/users/999").json())  # пользователя нет в бд
pprint(delete("http://127.0.0.1:8080/api/v2/users/7").json())  # корректный запрос