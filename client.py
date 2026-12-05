"""Информация о клиенте"""
class Client:
    """Класс для хранения информации о клиенте"""
    def __init__(self, name, address, phone):
        """Инициализация введенных данных о клиенте"""
        self.name = name
        self.address = address
        self.phone = phone

    def __str__(self):
        """Вывод информации о клиенте"""
        return (f"Имя: {self.name}\n"
                f"Адрес: {self.address}\n"
                f"Телефон: {self.phone}")
