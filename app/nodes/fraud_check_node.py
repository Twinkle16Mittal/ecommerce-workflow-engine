from app.nodes.base_node import BaseNode

class FraudCheckNode(BaseNode):
    def execute(self, task, context):
        print("fraud Check Running")
        print(context)
        return {"fraud_check": "PASSED"}
