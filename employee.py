from abc import ABC, abstractmethod
from typing import override


class Employee(ABC):
    name: str
    teams: list[str]
    base_salary: float
    work_efficiency_per_day: float
    work_days_per_week: int
    worked_weeks_in_month: set[int]
    
    def __init__(self, name: str, teams: list[str], base_salary: float):
        self.name = name
        self.teams = teams
        self.base_salary = base_salary
        self.work_efficiency_per_day = 1
        self.work_days_per_week = 5
        self.worked_weeks_in_month = set()
    
    @abstractmethod
    def calculate_cost(self) -> float:
        pass

    def work(self, week_number: int) -> None:
        self.worked_weeks_in_month.add(week_number)

    def reset_monthly_work(self) -> None:
        self.worked_weeks_in_month = set()
    
    def can_work_for_team(self, team: str) -> bool:
        return team in self.teams


class FullTimeEmployee(Employee):
    
    def __init__(self, name: str, teams: list[str], base_salary: float):
        super().__init__(name, teams, base_salary)
    
    @override
    def calculate_cost(self) -> float:
        return self.base_salary


class PartTimeEmployee(Employee):
    
    def __init__(self, name: str, teams: list[str], base_salary: float):
        super().__init__(name, teams, base_salary)
    
    @override
    def calculate_cost(self) -> float:
        total_weeks_worked = len(self.worked_weeks_in_month)
        if total_weeks_worked >= 4:
            efficiency_factor = 1.2
        else:
            efficiency_factor = 1.0
        return self.base_salary * (total_weeks_worked / 4) * efficiency_factor
        