# workflow_context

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

class WorkflowContextRepository:

    collection = db.workflow_context

    def create(self, document):
        return self.collection.insert_one(document)

    def get_running_context(self, workflow_name):
        return self.collection.find_one(
            {
                "workflow_name": workflow_name,
                "status": "RUNNING"
            }
        )


    def get_context(self, workflow_context_id):
        return self.collection.find_one(
            {
                "_id": workflow_context_id
            }
        )

    def update_context(self, workflow_context_id, context):
        self.collection.update_one(
            {
                "_id": workflow_context_id
            },
            {
                "$set":{
                    "context": context
                }
            }
        )
    
    def merge_context(self, workflow_context_id, updates):
        update_fields = {}
        for key, value in updates.items():
            update_fields[f"context.{key}"] = value
        self.collection.update_one(
            {
                "_id": workflow_context_id
            },
            {
                "$set": update_fields
            }
        )

    def add_completed_node(self, workflow_context_id, node_name):
        self.collection.update_one(
            {
                "_id": workflow_context_id
            },
            {
                "$addToSet":{
                    "completed_nodes": node_name
                }
            }
        )

    def mark_completed(self, workflow_context_id):
        self.collection.update_one(
            {
                "_id": workflow_context_id
            },
            {
                "$set":{
                    "status": "COMPLETED",
                    "completed_at": datetime.utcnow()
                }
            }
        )