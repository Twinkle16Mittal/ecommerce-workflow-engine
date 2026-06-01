from app.nodes.base_node import BaseNode

class EmailSendNode(BaseNode):
    def execute(self, task, context):
        print("sending email ...")
        print(context)
        return {"email_sent": True}