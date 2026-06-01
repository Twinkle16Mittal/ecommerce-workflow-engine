# workflow_instances

'''
{
  "_id": "WF001",
  "workflow_name": "ecommerce_workflow",
  "workflow_id": "WF002",
  "status": "RUNNING"
  "context": {},
  "created_at": "2024-06-01T12:00:00Z",
}

'''

from app.db.mongo import db

class WorkflowInstanceRepository:

    collection = db.workflow_instances

    def create(self, document):
        return self.collection.insert_one(document)


    def get_instance(self, workflow_name):
        return self.collection.find_one(
            {
                "workflow_id": workflow_name
            }
        )

    def update_context(self, workflow_name, context):
        self.collection.update_one(
            {
                "workflow_id": workflow_name
            },
            {
                "$set":{
                    "context": context
                }
            }
        )
    
    def merge_context(self, workflow_name, updates):
        update_fields = {}
        for key, value in updates.items():
            update_fields[f"context.{key}"] = value
        self.collection.update_one(
            {
                "workflow_id": workflow_name
            },
            {
                "$set": update_fields
            }
        )