"""Информация о бумагах"""
class Security:
    """Класс для хранения информации о ценных бумагах"""
    def __init__(self, name, min_amount, rating, quote, yield_rate):
        """Инициализация введенных данных о ценной бумаге"""
        self.name = name
        self.min_amount = min_amount
        self.rating = rating
        self.quote = quote
        self.yield_rate = yield_rate

    def __str__(self):
        """Вывод информации о ценной бумаге"""
        return (f"Ценная бумага: {self.name}\n"
                f"Минимальная сумма: {self.min_amount} руб.\n"
                f"Рейтинг: {self.rating}\n"
                f"Котировка: {self.quote} руб.\n"
                f"Доходность: {self.yield_rate}%")
    def calculate_income(self, amount, years):
        """Расчет дохода от инвестиции за заданный срок"""
        return amount * (self.yield_rate / 100) * years
