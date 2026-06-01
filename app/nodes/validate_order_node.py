from app.nodes.base_node import BaseNode

class ValidateOrderNode(BaseNode):
    def execute(self, task, context):
        print("validating Order ...")
        print(context)
        return {"validation_status": "success"}

