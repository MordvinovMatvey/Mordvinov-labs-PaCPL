from .employee import Employee

class StaffEmployee(Employee):
    def __init__(self, name: str, salary: float):
        super().__init__(name)
        self.salary = salary

    @property
    def salary(self) -> float:
        return self.__salary

    @salary.setter
    def salary(self, value: float) -> None:
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Оклад должен быть неотрицательным числом.")
        self.__salary = float(value)

    def display_info(self) -> None:
        super().display_info()
        print(f"Оклад: {self.salary}")

    def calculate_salary(self) -> float:
        return self.salary

    def calculate_bonus(self) -> float:
        return self.salary * 0.10