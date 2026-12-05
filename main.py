"""Главный модуль программы инвестирования."""
from models.security import Security
from models.client import Client
from models.portfolio import Portfolio

def show_menu():
    """Выводит главное меню программы."""
    print("ИНВЕСТИРОВАНИЕ СРЕДСТВ\n"
          "1. Создать клиента\n"
          "2. Добавить ценную бумагу\n"
          "3. Добавить инвестицию в портфель\n"
          "4. Показать портфель\n"
          "5. Показать общую прибыль\n"
          "6. Показать доходность\n"
          "0. Выход")

def main():
    """Запускает основной цикл работы программы."""
    securities = []
    client_1 = None
    portfolio_1 = None
    while True:
        show_menu()
        while True:
            try:
                choice = int(input("Выберите пункт меню: "))
                if 0 <= choice <= 6:
                    break
                print("Такого пункта нет.")
            except ValueError:
                print("Введите число.")
        if choice == 0:
            break
        if choice == 1:
            name = input("Введите имя клиента: ")
            address = input("Введите адрес клиента: ")
            phone = input("Введите телефон клиента: ")
            client_1 = Client(name, address, phone)
            portfolio_1 = Portfolio(client_1)
            print("Клиент успешно создан!")
        elif choice == 2:
            name = input("Введите название ценной бумаги: ")
            while True:
                try:
                    min_amount = float(input(
                        "Введите минимальную сумму сделки: "))
                    if min_amount > 0:
                        break
                    print("Сумма должна быть положительной.")
                except ValueError:
                    print("Введите число")
            rating = input("Введите рейтинг: ")
            while True:
                try:
                    quote = float(input("Введите котировку: "))
                    if quote > 0:
                        break
                    print("Котировка должна быть положительной.")
                except ValueError:
                    print("Введите число.")
            while True:
                try:
                    yield_rate = float(input(
                        "Введите доходность в процентах: "))
                    if yield_rate >= 0:
                        break
                    print("Доходность не может быть отрицательной.")
                except ValueError:
                    print("Введите число.")
            security = Security(name, min_amount, rating, quote, yield_rate)
            securities.append(security)
            print("Ценная бумага успешно добавлена!")
        elif choice == 3:
            if len(securities) == 0:
                print("Ценные бумаги ещё не добавлены.")
            elif client_1 is None or portfolio_1 is None:
                print("Клиент не был добавлен.")
            else:
                for number_security, security\
                        in enumerate(securities, start=1):
                    print(f"{number_security}.\n{security}")
                while True:
                    while True:
                        try:
                            choice_security = int(input(
                                "Выберите номер ценной бумаги: "))
                            break
                        except ValueError:
                            print("Введите число")
                    if 1 <= choice_security <= len(securities):
                        break
                    print("Такого номера нет.")
                security = securities[choice_security-1]
                while True:
                    while True:
                        try:
                            amount = float(input("Введите сумму вложения: "))
                            if amount > 0:
                                break
                            print("Сумма должна быть положительной.")
                        except ValueError:
                            print("Введите число.")
                    if amount >= security.min_amount:
                        break
                    print("Сумма меньше минимальной для этой бумаги.")
                while True:
                    try:
                        years = float(input("Введите срок инвестирования: "))
                        if years > 0:
                            break
                        print("Срок должен быть положительным.")
                    except ValueError:
                        print("Введите число")
                portfolio_1.add_security(security, amount, years)
        elif choice == 4:
            if client_1 is None or portfolio_1 is None:
                print("Клиент не был добавлен.")
            else:
                print(portfolio_1)
        elif choice == 5:
            if client_1 is None or portfolio_1 is None:
                print("Клиент не был добавлен.")
            else:
                print(f"Общая прибыль: "
                      f"{round(portfolio_1.calculate_total_profit(), 2)}")
        elif choice == 6:
            if client_1 is None or portfolio_1 is None:
                print("Клиент не был добавлен.")
            else:
                print(f"Общая доходность: "
                      f"{round(portfolio_1.calculate_profitability(), 2)}")
        else:
            print("Такого пункта нет :( . Попробуйте ещё раз!")

if __name__ == "__main__":
    main()
