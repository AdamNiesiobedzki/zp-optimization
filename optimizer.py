import random
from typing import override
from employee import FullTimeEmployee, PartTimeEmployee
from strategy import Strategy
from task import Task
from task_service import get_tasks
from employee_service import get_employees
import csv

class SimulationResult:
    total_cost: float
    total_days: int
    months: int
    week: int
    day: int
    finished: bool
    
    def __init__(
        self,
        total_cost: float,
        total_days: int,
        months: int,
        week: int,
        day: int,
        finished: bool = True
    ):
        self.total_cost = total_cost
        self.total_days = total_days
        self.months = months
        self.week = week
        self.day = day
        self.finished = finished
    
    @override
    def __repr__(self) -> str:
        status: str = "Finished" if self.finished else "Not finished"
        return (
            f"{status} | Cost: {self.total_cost:,.0f} | "
            f"Time: {self.total_days} days "
            f"(Month {self.months}, Week {self.week}, Day {self.day})"
        )


def _init_simulation(config: str = "default") -> tuple[list[Task], list[FullTimeEmployee | PartTimeEmployee]]:
    tasks = [t.copy() for t in get_tasks()]
    employees = get_employees(config)
    return tasks, employees


def _reset_monthly_work(employees: list[FullTimeEmployee | PartTimeEmployee]) -> None:
    for emp in employees:
        emp.reset_monthly_work()


def _is_blocked_fast(task: Task, task_map: dict[int, Task]) -> bool:
    for dep_id in task.dependencies:
        dep = task_map.get(dep_id)
        if dep is not None and not dep.is_finished():
            return True
    return False


def _get_ready_task_ids(tasks: list[Task], task_map: dict[int, Task]) -> set[int]:
    return {
        t.taskid for t in tasks
        if not t.is_finished() and not _is_blocked_fast(t, task_map)
    }


def _collect_daily_assignments(
    strategy: Strategy,
    employees: list[FullTimeEmployee | PartTimeEmployee],
    tasks: list[Task],
    week: int,
    task_map: dict[int, Task],
) -> list[tuple[FullTimeEmployee | PartTimeEmployee, Task, str]]:
    ready_task_ids = _get_ready_task_ids(tasks, task_map)
    assignments: list[tuple[FullTimeEmployee | PartTimeEmployee, Task, str]] = []
    for emp in employees:
        assignment = strategy.get_assignment(emp, tasks, week, ready_task_ids, task_map)
        if assignment is not None:
            task, team = assignment
            assignments.append((emp, task, team))
    return assignments


def _apply_assignments(
    assignments: list[tuple[FullTimeEmployee | PartTimeEmployee, Task, str]],
    week: int,
) -> None:
    for emp, task, team in assignments:
        task.work_on_task(team, emp.work_efficiency_per_day)
        emp.work(week)


def _all_tasks_complete(tasks: list[Task]) -> bool:
    return all(t.is_finished() for t in tasks)


def _sum_employee_costs(employees: list[FullTimeEmployee | PartTimeEmployee]) -> float:
    return sum(e.calculate_cost() for e in employees)


def _build_finished_result(
    total_cost: float,
    total_days: int,
    month: int,
    week: int,
    day: int,
) -> SimulationResult:
    return SimulationResult(total_cost, total_days, month, week, day, finished=True)


def _build_unfinished_result(
    total_cost: float,
    total_days: int,
    max_months: int,
) -> SimulationResult:
    return SimulationResult(total_cost, total_days, max_months, 3, 4, finished=False)

def simulate(strategy: Strategy, max_months: int = 24, config: str = "default") -> SimulationResult:
    tasks, employees = _init_simulation(config)
    task_map: dict[int, Task] = {t.taskid: t for t in tasks}
    total_cost: float = 0.0
    total_days: int = 0

    for month in range(1, max_months + 1):
        _reset_monthly_work(employees)

        for week in range(4):
            for day in range(5):
                assignments = _collect_daily_assignments(strategy, employees, tasks, week, task_map)
                _apply_assignments(assignments, week)
                total_days += 1

                if _all_tasks_complete(tasks):
                    total_cost += _sum_employee_costs(employees)
                    return _build_finished_result(total_cost, total_days, month, week, day)

        total_cost += _sum_employee_costs(employees)

    return _build_unfinished_result(total_cost, total_days, max_months)


def simulate_with_worklog(strategy: Strategy, max_months: int = 36, config: str = "default") -> tuple[SimulationResult, dict[str, list[str]]]:
    tasks, employees = _init_simulation(config)
    task_map: dict[int, Task] = {t.taskid: t for t in tasks}
    total_cost: float = 0.0
    total_days: int = 0
    worklog: dict[str, list[str]] = {emp.name: [] for emp in employees}

    for month in range(1, max_months + 1):
        _reset_monthly_work(employees)

        for week in range(4):
            for day in range(5):
                assignments = _collect_daily_assignments(strategy, employees, tasks, week, task_map)
                daily_log: dict[str, str] = {emp.name: "" for emp in employees}
                for emp, task, team in assignments:
                    daily_log[emp.name] = f"{task.taskid}({team})"
                _apply_assignments(assignments, week)

                for emp in employees:
                    worklog[emp.name].append(daily_log[emp.name])

                total_days += 1

                if _all_tasks_complete(tasks):
                    total_cost += _sum_employee_costs(employees)
                    return _build_finished_result(total_cost, total_days, month, week, day), worklog

        total_cost += _sum_employee_costs(employees)

    return _build_unfinished_result(total_cost, total_days, max_months), worklog


def export_worklog_csv(worklog: dict[str, list[str]], filename: str) -> None:
    
    
    if not worklog:
        return
    
    total_days = max(len(days) for days in worklog.values())
    
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f, delimiter=";")
        header = ["Employee"] + [f"Day {d + 1}" for d in range(total_days)]
        writer.writerow(header)
        for name, assignments in worklog.items():
            row = [name] + assignments
            writer.writerow(row)


def optimize(
    objective: str = "cost",
    population_size: int = 150,
    generations: int = 400,
    mutation_rate: float = 0.15,
    config: str = "default",
) -> tuple[Strategy, SimulationResult]:

    tasks_template: list[Task] = get_tasks()
    employees_template: list[FullTimeEmployee | PartTimeEmployee] = get_employees(config)
    population: list[Strategy] = []
    
    while len(population) < population_size:
        population.append(Strategy.create_random(employees_template, tasks_template, objective))
    
    best_strategy: Strategy | None = None
    best_result: SimulationResult | None = None
    
    def fitness(result: SimulationResult) -> float:
        penalty: int = 0 if result.finished else 10_000_000
        if objective == "cost":
            return result.total_cost + result.total_days * 0.01 + penalty
        else:
            return result.total_days + penalty
    
    elite_count = max(2, population_size // 20)
    tournament_size = 3
    immigrant_count = max(2, population_size // 5)
    stagnation_counter = 0
    stagnation_threshold = 10
    
    for gen in range(generations):
        adaptive_rate = min(0.6, mutation_rate * (1 + stagnation_counter / stagnation_threshold))
        
        results: list[tuple[Strategy, SimulationResult]] = [
            (s, simulate(s, config=config)) for s in population
        ]
        results.sort(key=lambda x: fitness(x[1]))
        
        current_best = results[0]
        if best_result is None or fitness(current_best[1]) < fitness(best_result):
            best_strategy = current_best[0]
            best_result = current_best[1]
            stagnation_counter = 0
        else:
            stagnation_counter += 1
        
        if gen % 10 == 0 or gen == generations - 1:
            print(f"  Gen {gen:>4}: Best = {results[0][1]}  (mut={adaptive_rate:.2f})")
        
        survivors = [s for s, r in results[:elite_count]]
        new_population: list[Strategy] = list(survivors)
        
        actual_immigrants = immigrant_count * (2 if stagnation_counter > stagnation_threshold else 1)
        for _ in range(actual_immigrants):
            new_population.append(
                Strategy.create_random(employees_template, tasks_template, objective)
            )
        
        while len(new_population) < population_size:
            p1 = _tournament_select(results, tournament_size)
            p2 = _tournament_select(results, tournament_size)
            
            child = Strategy.crossover(p1, p2).mutate(adaptive_rate)
            new_population.append(child)
        
        population = new_population
    
    return best_strategy, best_result  # pyright: ignore[reportReturnType]


def _tournament_select(
    results: list[tuple[Strategy, SimulationResult]],
    tournament_size: int
) -> Strategy:
    indices = random.sample(range(len(results)), min(tournament_size, len(results)))
    return results[min(indices)][0]
