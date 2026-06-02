import time

from app.engine.workflow_engine import WorkflowEngine
from app.repository.workflow_task_repository import WorkflowTaskRepository
from app.repository.workflow_context_repository import WorkflowContextRepository


class WorkflowWorker:

    def __init__(self):
        self.task_repo = WorkflowTaskRepository()
        self.workflow_engine = WorkflowEngine()
        self.context_repo = WorkflowContextRepository()

    def start(self):
        print("Workflow Worker started...")

        while True:
            workflow_context = self.context_repo.get_running_context("ecommerce_workflow")
            if workflow_context:    
                workflow_context_id = workflow_context['_id']
                task = self.task_repo.get_pending_task(workflow_context_id)
                if task:
                    print(f"Processing task: {task['_id']} - Node: {task['node']}")
                    self.workflow_engine.process_task(task)
                else:
                    print("No pending tasks. Worker is idle...")
                    time.sleep(2)
            else:
                print("No context found")
