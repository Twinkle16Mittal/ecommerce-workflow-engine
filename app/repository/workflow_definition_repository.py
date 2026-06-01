# workflow_definitions

'''
{
  "_id": "ecommerce_workflow",

  "start_nodes": [
    "validate_order"
  ],

  "nodes": {

    "validate_order": {

      "next": [
        "inventory_check",
        "fraud_check"
      ]
    },

    "inventory_check": {

      "next": [
        "send_email"
      ]
    },

    "fraud_check": {

      "next": [
        "send_email"
      ]
    },

    "send_email": {

      "next": [],
      "depends_on": [
        "inventory_check",

        "fraud_check"
        ]
    }
  }
}
'''

from app.db.mongo import db

class WorkflowDefinitionRepository:

    collection = db.workflow_definitions

    def get_by_name(self, workflow_name):
        return self.collection.find_one(
            {
                "_id": workflow_name
            }
        )

    def create(self, document):
        self.collection.insert_one(document)


