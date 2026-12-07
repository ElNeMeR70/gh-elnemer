import unittest
import gh_elnemer_core as core

class TestGhExtension(unittest.TestCase):
    def test_pr_title_and_uuid(self):
        self.assertTrue(core.validate_pr_title("fix(api): handle empty token")["valid"])
        self.assertFalse(core.validate_pr_title("updated stuff")["valid"])
        self.assertEqual(core.mint_uuidv7().split("-")[2][0], "7")

if __name__ == "__main__":
    unittest.main()
