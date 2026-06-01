from app.engine.node_registry import NODE_REGISTRY

from app.repository.workflow_definition_repository import WorkflowDefinitionRepository
from app.repository.workflow_instance_repository import WorkflowInstanceRepository
from app.repository.workflow_task_repository import WorkflowTaskRepository
from app.engine.dependenct_resolver import DependencyResolver
from app.engine.workflow_completion_checker import WorkflowCompletionChecker

class WorkflowEngine:
    
    def __init__(self):
        self.workflow_repo = WorkflowDefinitionRepository()
        self.task_repo = WorkflowTaskRepository()
        self.instance_repo = WorkflowInstanceRepository()
        self.dependency_resolver = DependencyResolver(self.task_repo, self.workflow_repo, self.instance_repo)
        self.workflow_completion_checker = WorkflowCompletionChecker(self.task_repo, self.instance_repo)

    def dependencies_satisfied(self, workflow_instance, depends_on):
        completed = workflow_instance.get("completed_nodes", [])
        return all(dep in completed for dep in depends_on)

    def process_task(self, task):
        node_name = task["node"]
        node = NODE_REGISTRY[node_name]
        
        # get latest workflow instance
        workflow_instance = self.instance_repo.get_instance(task["workflow_id"])
        context = workflow_instance.get("context", {})

        # Execute Node
        result = node.execute(task, context)

        # Merge output into workflow context
        self.instance_repo.merge_context(task["workflow_id"], result)

        # Mark task completed
        self.task_repo.mark_completed(task["_id"])

        # Track completed node
        self.instance_repo.add_completed_node(task["workflow_id"], node_name)

        # Reload Workflow Instance
        workflow_instance = self.instance_repo.get_instance(task["workflow_id"])
       
        # load workflow definition
        workflow = self.workflow_repo.get_by_name(task["workflow_name"])

        
        next_nodes =  workflow["nodes"][node_name].get("next", [])

        for next_node in next_nodes:
            existing_task = self.task_repo.task_exists(task["workflow_id"], next_node)
            if existing_task:
                continue
            

            node_config = workflow["nodes"][next_node]
            depends_on = node_config.get("depends_on", [])
            print(f"Next Node: {next_node}")

            print(
                f"Depends On: {depends_on}"
            )
            print(
                f"Completed Nodes: "
                f"{workflow_instance.get('completed_nodes')}"
            )
            print(f"status: {workflow_instance.get('status')}")
            if self.dependencies_satisfied(workflow_instance,depends_on):
                status = "PENDING"
            else:

                status = "WAITING"
            print(f"Status for next node: {status}")

            
            self.task_repo.create(
                {
                    "workflow_id":
                        task["workflow_id"],

                    "workflow_name":
                        task["workflow_name"],

                    "node":
                        next_node,

                    "status":
                        status
                }
            )

        # Resolve WAITING Tasks
        self.dependency_resolver.resolver(task["workflow_id"], task["workflow_name"])
        # Check Workflow completion
        self.workflow_completion_checker.check(task["workflow_id"])
        print(f"Completed Node: {node_name}")
