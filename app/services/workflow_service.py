from app.repository.workflow_definition_repository import WorkflowDefinitionRepository
from app.repository.workflow_context_repository import WorkflowContextRepository
from app.repository.workflow_task_repository import WorkflowTaskRepository
from datetime import datetime

class WorkflowService:

    def start_workflow(self, workflow_name, payload):
        workflow_repo = WorkflowDefinitionRepository()
        workflow = workflow_repo.get_by_name(workflow_name)

        context_repo = WorkflowContextRepository()
        workflow_context = context_repo.create(
            {
                "workflow_id": workflow["_id"],
                "workflow_name": workflow_name,
                "status": "RUNNING",
                "context": payload,
                "completed_nodes": [],
                "started_at": datetime.utcnow()
            }
        )
        workflow_context_id = workflow_context.inserted_id
        task_repo = WorkflowTaskRepository()
        start_nodes = workflow.get("start_nodes", [])
        for start_node in start_nodes:
            task_repo.create(
                {
                    "workflow_context_id": workflow_context_id,
                    "workflow_name": workflow_name,
                    "node": start_node,
                    "status": "PENDING"
                }
            )

# if __name__ == "__main__":
#     service = WorkflowService()
#     payload = {
#     "order_id": "ORD001",

#     "customer_name": "John",

#     "email": "john@gmail.com",

#     "product": "Laptop",

#     "quantity": 2
#     }
#     service.start_workflow("ecommerce_workflow", payload)