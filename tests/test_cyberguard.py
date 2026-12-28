import hashlib
import tempfile
import unittest
from pathlib import Path
from cyberguard import password_strength, file_hash, generate_password

class ToolkitTests(unittest.TestCase):
    def test_short_password(self):
        self.assertFalse(password_strength('abc')['At least 12 characters'])
    def test_hash(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'sample.txt'
            p.write_bytes(b'hello')
            self.assertEqual(file_hash(p), hashlib.sha256(b'hello').hexdigest())
    def test_generator(self):
        p = generate_password(24)
        self.assertEqual(len(p), 24)
        self.assertTrue(all(password_strength(p).values()))
    def test_invalid_length(self):
        with self.assertRaises(ValueError):
            generate_password(8)
