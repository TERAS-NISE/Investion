"""Информация о портфеле клиента"""
class Portfolio:
    """Класс для хранения информации об инвестиционном портфеле клиента"""
    def __init__(self, client):
        """Инициализация введенных данных о портфолио клиента"""
        self.client = client
        self.investments = []

    def add_security(self, security, amount, years):
        """Добавление ценной бумаги в инвестиционном портфеле клиента"""
        self.investments.append((security, amount, years))

    def __str__(self):
        """Вывод информации об инвестиционном портфеле клиента"""
        investments_text = "\n".join(f"{security}"
                                     f" - {amount} руб."
                                     for security, amount, years
                                     in self.investments)
        return (f"ИНВЕСТИЦИОННЫЙ ПОРТФЕЛЬ\n"
                f"Клиент: {self.client.name}\n"
                f"Адрес: {self.client.address}\n"
                f"Телефон: {self.client.phone}\n"
                f"\n"
                f"Инвестиции:\n"
                f"{investments_text}")

    def calculate_total_investment(self):
        """Расчет суммы инвестиций"""
        total_investment = 0
        for security, amount, years in self.investments:
            total_investment += amount
        return total_investment

    def calculate_total_profit(self):
        """Расчет общей суммы прибыли от всех инвестиций"""
        total_profit = 0
        for security, amount, years in self.investments:
            total_profit += security.calculate_income(amount, years)
        return total_profit

    def calculate_profitability(self):
        """Расчет доходности инвестиционного портфеля клиента"""
        try: profitability = (self.calculate_total_profit()
                              / self.calculate_total_investment()) * 100
        except ZeroDivisionError:
            return "У пользователя нет акций"

        return profitability
