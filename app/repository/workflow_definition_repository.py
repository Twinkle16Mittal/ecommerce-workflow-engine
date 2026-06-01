# workflow_definitions

'''
{
  "workflow_name": "ecommerce_workflow_2",
   "trigger":{
  "type": "cdc",
  "collection": "orders"},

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

      "depends_on": [
        "validate_order"
      ],

      "next": [
        "send_email"
      ]
    },

    "fraud_check": {
      "depends_on": [
        "validate_order"
      ],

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
                "workflow_name": workflow_name
            }
        )

    def create(self, document):
        self.collection.insert_one(document)


