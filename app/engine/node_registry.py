from app.nodes.validate_order_node import ValidateOrderNode
from app.nodes.inventory_check_node import InventoryCheckNode
from app.nodes.fraud_check_node import FraudCheckNode
from app.nodes.email_send_node import EmailSendNode
from app.nodes.inventory_decision_node import InventoryDecisionNode
from app.nodes.notify_customer_node import NotifyCustomerNode

NODE_REGISTRY = {
    "validate_order": ValidateOrderNode(),
    "inventory_check": InventoryCheckNode(),
    "fraud_check": FraudCheckNode(),
    "send_email": EmailSendNode(),
    "inventory_decision": InventoryDecisionNode(),
    "notify_customer": NotifyCustomerNode()
}
