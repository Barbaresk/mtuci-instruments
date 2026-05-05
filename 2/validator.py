import re

class EmailValidator:
    def __init__(self):
        # Простое регулярное выражение для проверки формата email
        self.pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'

    def validate(self, email: str) -> bool:
        """Возвращает True, если email валиден, иначе False."""
        if not isinstance(email, str):
            return False
        return bool(re.match(self.pattern, email))
