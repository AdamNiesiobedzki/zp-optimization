import random
from task import Task
from employee import Employee, FullTimeEmployee, PartTimeEmployee


class Strategy:
    
    def __init__(
        self,
        priorities: dict[str, list[tuple[int, str]]],
        part_time_schedule: dict[str, list[bool]]
    ):
        self.priorities = priorities
        self.part_time_schedule = part_time_schedule
    
    def get_assignment(
        self,
        employee: Employee,
        tasks: list[Task],
        week: int,
        ready_task_ids: set[int] | None = None,
        task_map: dict[int, Task] | None = None,
    ) -> tuple[Task, str] | None:
        if employee.name in self.part_time_schedule:
            if not self.part_time_schedule[employee.name][week]:
                return None
        
        if employee.name not in self.priorities:
            return None
        
        for task_id, team in self.priorities[employee.name]:
            if ready_task_ids is not None and task_id not in ready_task_ids:
                continue
            
            if not employee.can_work_for_team(team):
                continue
            
            if task_map is not None:
                task = task_map.get(task_id)
            else:
                task = next((t for t in tasks if t.taskid == task_id), None)
            
            if task is None or task.is_finished():
                continue
            
            if ready_task_ids is None and task.is_blocked(tasks):
                continue
            
            remaining = _get_remaining(task, team)
            if remaining > 0:
                return task, team
        
        return None
    
    @staticmethod
    def create_random(employees: list[FullTimeEmployee | PartTimeEmployee], tasks: list[Task], objective: str = "time") -> "Strategy":
        priorities: dict[str, list[tuple[int, str]]] = {}
        
        for emp in employees:
            pairs: list[tuple[int, str]] = []
            for task in tasks:
                for team in emp.teams:
                    if _get_remaining(task, team) > 0:
                        pairs.append((task.taskid, team))
            random.shuffle(pairs)
            priorities[emp.name] = pairs
        
        part_time_schedule: dict[str, list[bool]] = {}
        for emp in employees:
            if isinstance(emp, PartTimeEmployee):
                prob = 0.9 if objective == "cost" else 1.0
                part_time_schedule[emp.name] = [
                    random.random() < prob for _ in range(4)
                ]
        
        return Strategy(priorities, part_time_schedule)
    
    def mutate(self, mutation_rate: float = 0.15) -> "Strategy":
        new_priorities = {name: list(plist) for name, plist in self.priorities.items()}
        new_schedule = {name: list(sched) for name, sched in self.part_time_schedule.items()}
        
        for _, plist in new_priorities.items():
            n = len(plist)
            if n < 2:
                continue
            
            r = random.random()
            if r < mutation_rate:
                i, j = random.sample(range(n), 2)
                plist[i], plist[j] = plist[j], plist[i]
            
            if random.random() < mutation_rate:
                i = random.randint(0, n - 2)
                j = random.randint(i + 1, min(i + max(3, n // 3), n))
                plist[i:j] = plist[i:j][::-1]
            
            if random.random() < mutation_rate * 0.5:
                i = random.randint(0, n - 2)
                j = random.randint(i + 1, min(i + max(3, n // 4), n))
                segment = plist[i:j]
                random.shuffle(segment)
                plist[i:j] = segment
        
        for _, schedule in new_schedule.items():
            for week_idx in range(len(schedule)):
                if random.random() < mutation_rate:
                    schedule[week_idx] = not schedule[week_idx]
        
        return Strategy(new_priorities, new_schedule)
    
    @staticmethod
    def crossover(parent1: "Strategy", parent2: "Strategy") -> "Strategy":
        child_priorities: dict[str, list[tuple[int, str]]] = {}
        all_names = set(parent1.priorities.keys()) | set(parent2.priorities.keys())
        
        for name in all_names:
            p1_list = parent1.priorities.get(name, [])
            p2_list = parent2.priorities.get(name, [])
            
            if not p1_list:
                child_priorities[name] = list(p2_list)
            elif not p2_list:
                child_priorities[name] = list(p1_list)
            else:
                size = len(p1_list)
                mask = [random.random() < 0.5 for _ in range(size)]
                child: list[tuple[int, str] | None] = [None] * size
                taken: set[tuple[int, str]] = set()
                
                for i in range(size):
                    if mask[i]:
                        child[i] = p1_list[i]
                        taken.add(p1_list[i])
                
                p2_remaining = [x for x in p2_list if x not in taken]
                j = 0
                for i in range(size):
                    if child[i] is None and j < len(p2_remaining):
                        child[i] = p2_remaining[j]
                        j += 1
                
                child_priorities[name] = [x for x in child if x is not None]
        
        child_schedule: dict[str, list[bool]] = {}
        all_pt = set(parent1.part_time_schedule.keys()) | set(parent2.part_time_schedule.keys())
        
        for name in all_pt:
            s1 = parent1.part_time_schedule.get(name, [True] * 4)
            s2 = parent2.part_time_schedule.get(name, [True] * 4)
            child_schedule[name] = [
                s1[w] if random.random() < 0.5 else s2[w]
                for w in range(4)
            ]
        
        return Strategy(child_priorities, child_schedule)


def _get_remaining(task: Task, team: str) -> float:
    if team == "A":
        return task.workload_A
    elif team == "B":
        return task.workload_B
    elif team == "C":
        return task.workload_C
    return 0
