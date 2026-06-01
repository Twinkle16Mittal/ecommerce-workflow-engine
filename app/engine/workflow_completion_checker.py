class WorkflowCompletionChecker:

    def __init__(self, task_repo, instance_repo):
        self.task_repo = task_repo
        self.instance_repo = instance_repo
        
        
    def check(self, workflow_id):
        active_tasks = self.task_repo.get_active_tasks_count(workflow_id)

        if active_tasks == 0:
            self.instance_repo.mark_completed(workflow_id)
            print(f"Workflow {workflow_id} is now COMPLETED.")