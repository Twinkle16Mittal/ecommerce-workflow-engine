from app.db.mongo import db

from app.services.workflow_service import WorkflowService

class OrderChangeListener:

    def __init__(self):
        self.workflow_service = WorkflowService()

    
    def start(self):
        print("Listening for orders...")

        with db.orders.watch(full_document="updateLookup") as stream:
            for change in stream:
                if change["operationType"] != "insert":
                    continue

                order = change["fullDocument"]
                print(f"New Order: {order['_id']}")

                self.workflow_service.start_workflow(
                    workflow_name=
                        "ecommerce_workflow_2",

                    payload={
                        "order_id":
                            str(order["_id"]),

                        "customer_name":
                            order[
                                "customer_name"
                            ],

                        "email":
                            order["email"],

                        "product":
                            order["product"],

                        "quantity":
                            order["quantity"]
                    }
                )
