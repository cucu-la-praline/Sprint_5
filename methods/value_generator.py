import random


class Generator:
    @staticmethod
    def generate_email():
        random_num = random.randint(10000, 99999)
        return f"testuser_{random_num}@test.ru"

    @staticmethod
    def generate_password():
        random_num = random.randint(10000, 99999)
        return f"testuser_Password_{random_num}"
