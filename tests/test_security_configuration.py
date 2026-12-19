"""Offline checks; run python -m unittest discover -s tests."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class ConfigurationTests(unittest.TestCase):
    def test_cloud_run_requires_authentication(self):
        config = (ROOT / 'cloudbuild.yaml').read_text()
        self.assertIn("'--no-allow-unauthenticated'", config)
        self.assertNotIn("'--allow-unauthenticated'", config)

    def test_database_password_is_environment_supplied(self):
        migration = (ROOT / 'migrate_data.py').read_text()
        self.assertIn('DB_PASS = os.environ["DB_PASS"]', migration)
        example = (ROOT / '.env.example').read_text()
        self.assertIn('DB_PASS=', example.splitlines())

if __name__ == '__main__':
    unittest.main()
