from locust import HttpUser, task, between

class EmailValidatorUser(HttpUser):
    # Время ожидания между задачами одного пользователя (от 0.1 до 0.5 сек)
    # Если нужно "бомбить" максимально сильно, можно поставить 0
    wait_time = between(0.1, 0.5)

    @task
    def validate_email(self):
        # Отправляем POST запрос с JSON телом
        self.client.post("/validate", json={
            "email": "test-user@example.com"
        })