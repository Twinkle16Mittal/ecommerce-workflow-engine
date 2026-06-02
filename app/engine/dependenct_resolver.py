class DependencyResolver:
    def __init__(self, task_repo, workflow_repo, context_repo):
        self.task_repo = task_repo
        self.workflow_repo = workflow_repo
        self.context_repo = context_repo

    def resolver(self, workflow_context_id, workflow_name):
        workflow = self.workflow_repo.get_by_name(workflow_name)
        context = self.context_repo.get_context(workflow_context_id)

        completed_nodes = context.get("completed_nodes", [])
        waiting_tasks = self.task_repo.get_waiting_tasks(workflow_context_id)

        for task in waiting_tasks:
            node_name = task["node"]
            depends_on = workflow["nodes"][node_name].get("depends_on", [])
            if all(dep in completed_nodes for dep in depends_on):
                self.task_repo.mark_pending(task["_id"])
                print(f"{node_name} is now PENDING as all dependencies are satisfied.")


