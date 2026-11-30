"""Unique test data builders."""
from faker import Faker

fake = Faker()


def employee_payload() -> dict[str, str]:
    return {"first_name": fake.first_name(), "middle_name": fake.first_name(), "last_name": fake.last_name()}
