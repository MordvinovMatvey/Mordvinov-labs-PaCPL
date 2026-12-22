class Employee:
    def __init__(self, name: str):
        self.name = name

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("ФИО должно быть непустой строкой.")
        self.__name = value.strip()

    def display_info(self) -> None:
        print(f"ФИО: {self.name}")

    def calculate_salary(self) -> float:
        return 0.0

    def calculate_bonus(self) -> float:
        return 0.0

    def __str__(self) -> str:
        return f"{self.__class__.__name__}: {self.name}"