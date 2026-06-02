from app.engine.node_registry import NODE_REGISTRY

from app.repository.workflow_definition_repository import WorkflowDefinitionRepository
from app.repository.workflow_context_repository import WorkflowContextRepository
from app.repository.workflow_task_repository import WorkflowTaskRepository
from app.engine.dependenct_resolver import DependencyResolver
from app.engine.workflow_completion_checker import WorkflowCompletionChecker
from app.engine.condition_evaluator import ConditionEvaluator

class WorkflowEngine:
    
    def __init__(self):
        self.workflow_repo = WorkflowDefinitionRepository()
        self.task_repo = WorkflowTaskRepository()
        self.context_repo = WorkflowContextRepository()
        self.dependency_resolver = DependencyResolver(self.task_repo, self.workflow_repo, self.context_repo)
        self.workflow_completion_checker = WorkflowCompletionChecker(self.task_repo, self.context_repo)
        self.condition_evaluator = ConditionEvaluator()

    def dependencies_satisfied(self, workflow_context, depends_on):
        completed = workflow_context.get("completed_nodes", [])
        return all(dep in completed for dep in depends_on)

    def get_next_nodes(self, workflow, current_node, context):
        node_config = workflow["nodes"][current_node]
        node_type = node_config.get("type", "TASK")

        if node_type == "TASK":
            return node_config.get("next", [])
        
        if node_type == "CONDITION":
            next_nodes = []
            for condition in node_config["conditions"]:
                expression = condition["expression"]
                result = self.condition_evaluator.evaluate(expression, context)
                if result:
                    next_nodes.extend(condition["next"])
                    break

            return next_nodes
        return []



    def process_task(self, task):
        node_name = task["node"]
        node = NODE_REGISTRY[node_name]
        
        # get latest workflow context
        workflow_context = self.context_repo.get_context(task["workflow_context_id"])
        context = workflow_context.get("context", {})

        # Execute Node
        result = node.execute(task, context)

        # Merge output into workflow context
        self.context_repo.merge_context(task["workflow_context_id"], result)

        # Mark task completed
        self.task_repo.mark_completed(task["_id"])

        # Track completed node
        self.context_repo.add_completed_node(task["workflow_context_id"], node_name)

        # Reload Workflow Context
        workflow_context = self.context_repo.get_context(task["workflow_context_id"])
        context = workflow_context["context"]
        # load workflow definition
        workflow = self.workflow_repo.get_by_name(task["workflow_name"])

        
        next_nodes =  self.get_next_nodes(workflow, node_name, context)

        for next_node in next_nodes:
            existing_task = self.task_repo.task_exists(task["workflow_context_id"], next_node)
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
                f"{workflow_context.get('completed_nodes')}"
            )
            print(f"status: {workflow_context.get('status')}")
            if self.dependencies_satisfied(workflow_context,depends_on):
                status = "PENDING"
            else:

                status = "WAITING"
            print(f"Status for next node: {status}")

            
            self.task_repo.create(
                {
                    "workflow_context_id":
                        task["workflow_context_id"],

                    "workflow_name":
                        task["workflow_name"],

                    "node":
                        next_node,

                    "status":
                        status
                }
            )

        # Resolve WAITING Tasks
        self.dependency_resolver.resolver(task["workflow_context_id"], task["workflow_name"])
        # Check Workflow completion
        self.workflow_completion_checker.check(task["workflow_context_id"])
        print(f"Completed Node: {node_name}")
