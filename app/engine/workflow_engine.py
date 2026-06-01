from app.engine.node_registry import NODE_REGISTRY

from app.repository.workflow_definition_repository import WorkflowDefinitionRepository
from app.repository.workflow_instance_repository import WorkflowInstanceRepository
from app.repository.workflow_task_repository import WorkflowTaskRepository


class WorkflowEngine:
    
    def __init__(self):
        self.workflow_repo = WorkflowDefinitionRepository()
        self.task_repo = WorkflowTaskRepository()
        self.instance_repo = WorkflowInstanceRepository()

    def process_task(self, task):
        node_name = task["node"]
        node = NODE_REGISTRY[node_name]
        instance = self.instance_repo.get_instance(task["workflow_name"])
        context = instance.get("context", {})
        result = node.execute(task, context)

        self.instance_repo.merge_context(task["workflow_name"], result)
        self.task_repo.mark_completed(task["_id"])

        workflow = self.workflow_repo.get_by_name(task["workflow_name"])

        next_nodes = workflow["nodes"][node_name]["next"]

        for next_node in next_nodes:
            self.task_repo.create(
                {
                    "workflow_id":
                        task["workflow_id"],

                    "workflow_name":
                        task["workflow_name"],

                    "node":
                        next_node,

                    "status":
                        "PENDING"
                }
            )
