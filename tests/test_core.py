import unittest
from src.core import PolicyEngine

class TestPolicyEngine(unittest.TestCase):

    def setUp(self):
        self.engine = PolicyEngine()

    def test_init(self):
        self.assertEqual(len(self.engine.policies), 0)

    def test_add_policy(self):
        policy = MockPolicy()
        self.engine.add_policy(policy)
        self.assertIn(policy, self.engine.policies)


class MockPolicy:
    def evaluate(self, context):
        return True

if __name__ == "__main__":
    unittest.main()