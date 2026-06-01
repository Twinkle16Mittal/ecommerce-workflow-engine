from app.nodes.base_node import BaseNode

class InventoryCheckNode(BaseNode):
    def execute(self, task, context):
        print("checking inventory ...")
        print(context)
        return {"inventory_available": True}
