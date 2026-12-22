from .employee import Employee

class HourlyEmployee(Employee):
    def __init__(self, name: str, hours_worked: float, hourly_rate: float):
        super().__init__(name)
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate

    @property
    def hours_worked(self) -> float:
        return self.__hours_worked

    @hours_worked.setter
    def hours_worked(self, value: float) -> None:
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Количество часов должно быть неотрицательным числом.")
        self.__hours_worked = float(value)

    @property
    def hourly_rate(self) -> float:
        return self.__hourly_rate

    @hourly_rate.setter
    def hourly_rate(self, value: float) -> None:
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Оплата за час должна быть положительным числом.")
        self.__hourly_rate = float(value)

    def display_info(self) -> None:
        super().display_info()
        print(f"Отработано часов: {self.hours_worked}, Ставка: {self.hourly_rate}")

    def calculate_salary(self) -> float:
        return self.hours_worked * self.hourly_rate