import random
import string


def _random_lower_string(length: int = 10) -> str:
    letters = string.ascii_lowercase
    return "".join(random.choice(letters) for _ in range(length))


def generate_courier_payload() -> dict:

    return {
        "login": _random_lower_string(10),
        "password": _random_lower_string(10),
        "firstName": _random_lower_string(10),
    }


ERROR_NOT_ENOUGH_DATA_CREATE = "Недостаточно данных для создания учетной записи"
ERROR_LOGIN_ALREADY_USED = "Этот логин уже используется"

ERROR_NOT_ENOUGH_DATA_LOGIN = "Недостаточно данных для входа"
ERROR_ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
