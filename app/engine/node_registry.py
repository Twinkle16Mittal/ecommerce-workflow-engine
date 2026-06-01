from app.nodes.validate_order_node import ValidateOrderNode
from app.nodes.inventory_check_node import InventoryCheckNode
from app.nodes.fraud_check_node import FraudCheckNode
from app.nodes.email_send_node import EmailSendNode

NODE_REGISTRY = {
    "validate_order": ValidateOrderNode(),
    "inventory_check": InventoryCheckNode(),
    "fraud_check": FraudCheckNode(),
    "send_email": EmailSendNode()
}
