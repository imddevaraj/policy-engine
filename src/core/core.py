class PolicyEngine:

    def __init__(self):
        self.policies = []

    def add_policy(self, policy):
        self.policies.append(policy)

    def evaluate(self, context):
        return all(policy.evaluate(context) for policy in self.policies)