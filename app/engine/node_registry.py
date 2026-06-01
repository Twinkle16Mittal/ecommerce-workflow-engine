from app.nodes.validate_order_node import ValidateOrderNode
from app.nodes.inventory_check_node import InventoryCheckNode

NODE_REGISTRY = {
    "validate_order": ValidateOrderNode(),
    "inventory_check": InventoryCheckNode()
}
