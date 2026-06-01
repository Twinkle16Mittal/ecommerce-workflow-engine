from app.repository.workflow_definition_repository import WorkflowDefinitionRepository
from app.repository.workflow_instance_repository import WorkflowInstanceRepository
from app.repository.workflow_task_repository import WorkflowTaskRepository

class WorkflowService:

    def start_workflow(self, workflow_name):
        workflow_repo = WorkflowDefinitionRepository()
        workflow = workflow_repo.get_by_name(workflow_name)

        instance_repo = WorkflowInstanceRepository()
        workflow_id = instance_repo.create(
            {
                "workflow_id": workflow["_id"],
                "workflow_name": workflow_name,
                "status": "RUNNING",
                "context": {},
            }
        ).inserted_id

        task_repo = WorkflowTaskRepository()
        task_repo.create(
            {
                "workflow_id": str(workflow_id),
                "workflow_name": workflow_name,
                "node": workflow["start_node"],
                "status": "PENDING"
            }
        )

if __name__ == "__main__":
    service = WorkflowService()
    service.start_workflow("ecommerce_workflow")