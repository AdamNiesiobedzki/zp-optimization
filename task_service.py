from task import Task

def get_tasks() -> list[Task]:
    tasks = [
        _task_1,
        _task_2,
        _task_3,
        _task_4,
        _task_5,
        _task_6,
        _task_7,
        _task_8,
        _task_9,
        _task_10,
        _task_11,
        _task_12,
    ]
    return tasks

_task_1 = Task(
        taskid=1,
        workload_A=12, 
        workload_B=0, 
        workload_C=4, 
        dependencies=[]
    )

_task_2 = Task(
        taskid=2,
        workload_A=0, 
        workload_B=13, 
        workload_C=0, 
        dependencies=[]
    )

_task_3 = Task(
        taskid=3,
        workload_A=0, 
        workload_B=8, 
        workload_C=8, 
        dependencies=[1, 2]
    )

_task_4 = Task(
        taskid=4,
        workload_A=20, 
        workload_B=0, 
        workload_C=14, 
        dependencies=[]
    )

_task_5 = Task(
        taskid=5,
        workload_A=10, 
        workload_B=15, 
        workload_C=10, 
        dependencies=[1, 2, 3]
    )

_task_6 = Task(
        taskid=6,
        workload_A=6, 
        workload_B=6, 
        workload_C=6, 
        dependencies=[1, 4]
    )

_task_7 = Task(
        taskid=7,
        workload_A=0, 
        workload_B=9, 
        workload_C=0, 
        dependencies=[1, 2, 5]
    )

_task_8 = Task(
        taskid=8,
        workload_A=6, 
        workload_B=0, 
        workload_C=0, 
        dependencies=[1]
    )

_task_9 = Task(
    taskid = 9,
    workload_A = 4,
    workload_B = 0,
    workload_C = 10,
    dependencies=[2, 5, 6, 8]
)

_task_10 = Task(
    taskid = 10,
    workload_A = 2,
    workload_B = 8,
    workload_C = 15,
    dependencies=[1, 5, 9]
)

_task_11 = Task(
    taskid = 11,
    workload_A = 3,
    workload_B = 0,
    workload_C = 5,
    dependencies=[10, 12]
)

_task_12 = Task(
    taskid = 12,
    workload_A = 12,
    workload_B = 0,
    workload_C = 7,
    dependencies=[6]
)
