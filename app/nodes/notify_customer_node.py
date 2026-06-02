from app.nodes.base_node import BaseNode

class NotifyCustomerNode(BaseNode):
    def execute(self, task, context):
        print("Cutomer Notify ...")
        print(context)
        return {"customer_notified": "success"}