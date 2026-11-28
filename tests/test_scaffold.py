import unittest


class TestScaffold(unittest.TestCase):
    def test_package_importable(self):
        import watchtower
        self.assertTrue(hasattr(watchtower, "__version__"))

    def test_version_is_string(self):
        import watchtower
        self.assertIsInstance(watchtower.__version__, str)
