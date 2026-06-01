import time

from app.engine.workflow_engine import WorkflowEngine
from app.repository.workflow_task_repository import WorkflowTaskRepository


class WorkflowWorker:

    def __init__(self):
        self.task_repo = WorkflowTaskRepository()
        self.workflow_engine = WorkflowEngine()

    def start(self):
        print("Workflow Worker started...")

        while True:
            task = self.task_repo.get_pending_task()

            if task:
                print(f"Processing task: {task['_id']} - Node: {task['node']}")
                self.workflow_engine.process_task(task)
            else:
                print("No pending tasks. Worker is idle...")
                time.sleep(2)
