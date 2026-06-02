from app.nodes.base_node import BaseNode

class InventoryDecisionNode(BaseNode):
    def execute(self, task, context):
        print("Inventory Decision ...")
        print(context)
        return {}