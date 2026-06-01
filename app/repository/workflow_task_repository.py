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