from .employee import Employee

class PartTimeEmployee(Employee):
    def __init__(self, name: str, salary: float, percent_rate: float):
        super().__init__(name)
        self.salary = salary
        self.percent_rate = percent_rate

    @property
    def salary(self) -> float:
        return self.__salary

    @salary.setter
    def salary(self, value: float) -> None:
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Оклад должен быть неотрицательным числом.")
        self.__salary = float(value)

    @property
    def percent_rate(self) -> float:
        return self.__percent_rate

    @percent_rate.setter
    def percent_rate(self, value: float) -> None:
        if not isinstance(value, (int, float)) or value < 0 or value > 100:
            raise ValueError("Процентная ставка должна быть числом от 0 до 100.")
        self.__percent_rate = float(value)

    def display_info(self) -> None:
        super().display_info()
        print(f"Оклад: {self.salary}, Процентная ставка: {self.percent_rate}%")

    def calculate_salary(self) -> float:
        return self.salary * (self.percent_rate / 100.0)