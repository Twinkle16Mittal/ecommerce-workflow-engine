# workflow_tasks

'''
{
  "workflow_id": "WF001",

  "workflow_name": "ecommerce_workflow",

  "node": "validate_order",

  "status": "PENDING"

  when "node" is "send_email" so "status should be "WAITING", "dependencies_completed": []
}
'''

from app.db.mongo import db
from pymongo import ReturnDocument

class WorkflowTaskRepository:

    collection = db.workflow_tasks

    def create(self, document):
        self.collection.insert_one(document)

    def get_pending_task(self):
        return self.collection.find_one_and_update(
            {
                "status": "PENDING"
            },
            {
                "$set":{
                    "status": "IN_PROGRESS"
                }
            },
            return_document = ReturnDocument.AFTER
        )

    def mark_completed(self, task_id):
        self.collection.update_one(
            {
                "_id": task_id
            },
            {
                "$set":{
                    "status": "COMPLETED"
                }
            }
        )
    
    def task_exists(self, workflow_id, node):
        return self.collection.find_one(
            {
                "workflow_id": workflow_id,
                "node": node
            }
        ) is not None


    def get_waiting_tasks(self, workflow_id):
        return list(self.collection.find(
            {
                "workflow_id": workflow_id,
                "status": "WAITING"
            }
        ))

    def mark_pending(self, task_id):
        self.collection.update_one(
            {
                "_id": task_id
            },
            {
                "$set":{
                    "status": "PENDING"
                }
            }
        )
    
    def get_active_tasks_count(self, workflow_id):
        return self.collection.count_documents(
            {
                "workflow_id": workflow_id,
                "status": {"$in": ["PENDING", "IN_PROGRESS", "WAITING"]}
            }
        )