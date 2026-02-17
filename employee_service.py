from employee import FullTimeEmployee, PartTimeEmployee


def get_employees(config: str = "default") -> list[FullTimeEmployee | PartTimeEmployee]:
    employees = [
        *get_team_a(),
        *get_team_b(),
        *get_team_c(),
        *get_universal_employees(),
    ]

    if config == "no_specialists":
        employees = _make_all_universal_half_efficiency(employees)

    return employees


def _make_all_universal_half_efficiency(
    employees: list[FullTimeEmployee | PartTimeEmployee],
) -> list[FullTimeEmployee | PartTimeEmployee]:
    all_teams = ["A", "B", "C"]
    for emp in employees:
        emp.teams = list(all_teams)
        emp.work_efficiency_per_day = 0.5
    return employees

def get_team_a() -> list[FullTimeEmployee | PartTimeEmployee]:
    return [
        FullTimeEmployee(name="Adam", teams=["A"], base_salary=7000),
        FullTimeEmployee(name="Anna", teams=["A"], base_salary=8000),
        PartTimeEmployee(name="Arkadiusz", teams=["A"], base_salary=6000),
        PartTimeEmployee(name="Arleta", teams=["A"], base_salary=5000),
    ]
    
def get_team_b() -> list[FullTimeEmployee | PartTimeEmployee]:
    return [
        FullTimeEmployee(name="Bartlomiej", teams=["B"], base_salary=6000),
        FullTimeEmployee(name="Bogna", teams=["B"], base_salary=4500),
        PartTimeEmployee(name="Boguslaw", teams=["B"], base_salary=10000),
        PartTimeEmployee(name="Brajan", teams=["B"], base_salary=8000),
    ]

def get_team_c() -> list[FullTimeEmployee | PartTimeEmployee]:
    return [
        FullTimeEmployee(name="Cezary", teams=["C"], base_salary=5000),
        FullTimeEmployee(name="Constance", teams=["C"], base_salary=8000),
        PartTimeEmployee(name="Czeslaw", teams=["C"], base_salary=9000),
    ]

def get_universal_employees() -> list[FullTimeEmployee | PartTimeEmployee]:
    return [
        FullTimeEmployee(name="Gawel", teams=["A", "B", "C"], base_salary=12000),
        FullTimeEmployee(name="Pawel", teams=["A", "B", "C"], base_salary=14000),
    ]