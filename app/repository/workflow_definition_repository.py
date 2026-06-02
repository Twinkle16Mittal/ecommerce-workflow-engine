# workflow_definitions

'''
{
  "workflow_name": "ecommerce_workflow",
  "trigger":{
  "type": "cdc",
  "collection": "orders"},

  "start_nodes": [
    "validate_order"
  ],

  "nodes": {

    "validate_order": {
      "type": "TASK",
      "next": [
        "inventory_check"
      ]
    },

    "inventory_check": {
      "type": "TASK",
      "depends_on": [
        "validate_order"
      ],

      "next": [
        "inventory_decision"
      ]
    },

    "inventory_decision":{
      "type": "CONDITION",
      "conditions":[
        {
        "expression": "inventory_available == True",
        "next": ["fraud_check"]
        },
        {
        "expression": "inventory_available == False",
        "next": ["notify_customer"]
        }
      ]
    },
    "fraud_check": {
      "type": "TASK",
      "depends_on": [
        "inventory_decision"
      ],

      "next": [
        "send_email"
      ]
    },
    "notify_customer":{
      "type": "TASK",
      "depends_on": [
        "inventory_decision"
      ],
      "next": [
      ]
    },
    "send_email": {
      "type": "TASK",
      "next": [],
      "depends_on": [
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


