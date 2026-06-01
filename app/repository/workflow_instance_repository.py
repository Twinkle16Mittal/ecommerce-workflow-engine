# workflow_instances

'''
{
  "_id": "WF001",
  "workflow_name": "ecommerce_workflow",
  "workflow_id": "WF002",
  "status": "RUNNING"
  "context": {},
  "completed_nodes": []
}

'''

from app.db.mongo import db
from datetime import datetime

class WorkflowInstanceRepository:

    collection = db.workflow_instances

    def create(self, document):
        self.collection.insert_one(document)


    def get_instance(self, workflow_id):
        return self.collection.find_one(
            {
                "workflow_id": workflow_id
            }
        )

    def update_context(self, workflow_id, context):
        self.collection.update_one(
            {
                "workflow_id": workflow_id
            },
            {
                "$set":{
                    "context": context
                }
            }
        )
    
    def merge_context(self, workflow_id, updates):
        update_fields = {}
        for key, value in updates.items():
            update_fields[f"context.{key}"] = value
        self.collection.update_one(
            {
                "workflow_id": workflow_id
            },
            {
                "$set": update_fields
            }
        )

    def add_completed_node(self, workflow_id, node_name):
        self.collection.update_one(
            {
                "workflow_id": workflow_id
            },
            {
                "$addToSet":{
                    "completed_nodes": node_name
                }
            }
        )

    def mark_completed(self, workflow_id):
        self.collection.update_one(
            {
                "workflow_id": workflow_id
            },
            {
                "$set":{
                    "status": "COMPLETED",
                    "completed_at": datetime.utcnow()
                }
            }
        )