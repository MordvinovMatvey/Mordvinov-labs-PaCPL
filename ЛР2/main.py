import sys
from colorama import init, Fore, Style
from lab_python_oop.employee import Employee
from lab_python_oop.hourly_employee import HourlyEmployee
from lab_python_oop.staff_employee import StaffEmployee
from lab_python_oop.part_time_employee import PartTimeEmployee

def main():
    init(autoreset=True)
    employees = []

    while True:
        print(Fore.CYAN + "\n=== Меню ===")
        print("1. Добавить служащего с почасовой оплатой")
        print("2. Добавить служащего в штате")
        print("3. Добавить служащего-совместителя")
        print("4. Вывести информацию о всех работниках")
        print("5. Выход")

        choice = input("Выберите действие: ")

        try:
            if choice == '1':
                name = input("ФИО: ")
                hours = float(input("Часы за месяц: "))
                rate = float(input("Оплата за час: "))
                emp = HourlyEmployee(name, hours, rate)
                employees.append(emp)
                print(Fore.GREEN + "Работник добавлен.")
            elif choice == '2':
                name = input("ФИО: ")
                salary = float(input("Оклад: "))
                emp = StaffEmployee(name, salary)
                employees.append(emp)
                print(Fore.GREEN + "Работник добавлен.")
            elif choice == '3':
                name = input("ФИО: ")
                salary = float(input("Оклад: "))
                percent = float(input("Процентная ставка (%): "))
                emp = PartTimeEmployee(name, salary, percent)
                employees.append(emp)
                print(Fore.GREEN + "Работник добавлен.")
            elif choice == '4':
                print(Fore.YELLOW + "\n--- Список работников ---")
                if not employees:
                    print("Список пуст.")
                for emp in employees:
                    print(Fore.MAGENTA + str(emp))
                    emp.display_info()
                    print(f"Зарплата: {emp.calculate_salary():.2f}")
                    print(f"Бонус: {emp.calculate_bonus():.2f}")
                    print(Style.RESET_ALL + "-" * 20)
            elif choice == '5':
                print(Fore.RED + "Выход из программы.")
                sys.exit()
            else:
                print(Fore.RED + "Неверный выбор.")
        except ValueError as e:
            print(Fore.RED + f"Ошибка ввода: {e}")


if __name__ == "__main__":
    main()