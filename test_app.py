import subprocess
import unittest

class TestApp(unittest.TestCase):
    def test_output(self):
        result = subprocess.check_output(
            ["python", "app.py"], text=True
        )
        self.assertEqual(
            result.strip(),
            "Hello from GitHub Actions"
        )

if __name__ == "__main__":
    unittest.main()
