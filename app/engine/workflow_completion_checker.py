class WorkflowCompletionChecker:

    def __init__(self, task_repo, context_repo):
        self.task_repo = task_repo
        self.context_repo = context_repo
        
        
    def check(self, workflow_context_id):
        active_tasks = self.task_repo.get_active_tasks_count(workflow_context_id)

        if active_tasks == 0:
            self.context_repo.mark_completed(workflow_context_id)
            print(f"Workflow {workflow_context_id} is now COMPLETED.")