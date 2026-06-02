class ConditionEvaluator:

    def evaluate(self, expression, context):
        try:
            return eval(expression, {}, context)
        except Exception as ex:
            raise Exception(f"Condition Error: {ex}")

            