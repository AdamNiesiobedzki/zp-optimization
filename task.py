class Task:
    taskid: int
    workload_A: float
    workload_B: float
    workload_C: float
    dependencies: list[int]

    def __init__(
            self,
            taskid: int,
            workload_A: float, 
            workload_B: float, 
            workload_C: float, 
            dependencies: list[int]
            ):
        self.taskid = taskid
        self.workload_A = workload_A
        self.workload_B = workload_B
        self.workload_C = workload_C
        self.dependencies = dependencies

    def copy(self) -> "Task":
        """Lightweight copy — shares dependencies (never mutated), copies scalar fields by value."""
        return Task(self.taskid, self.workload_A, self.workload_B, self.workload_C, self.dependencies)

    def is_finished(self) -> bool:
        return self.workload_A <= 0 and self.workload_B <= 0 and self.workload_C <= 0

    def work_on_task(self, team: str, efficiency: float) -> None:
        if team == "A":
            self.workload_A = max(0, self.workload_A - efficiency)
        elif team == "B":
            self.workload_B = max(0, self.workload_B - efficiency)
        elif team == "C":
            self.workload_C = max(0, self.workload_C - efficiency)

    def is_blocked(self, tasks: list["Task"]) -> bool:
        if not self.dependencies:
            return False
        for dep_id in self.dependencies:
            dep_task = next((t for t in tasks if t.taskid == dep_id), None)
            if dep_task and not dep_task.is_finished():
                return True
        return False
