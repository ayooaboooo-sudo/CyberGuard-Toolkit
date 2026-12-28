"""Local educational security tools; no network access required."""
import argparse
import getpass
import hashlib
import secrets
import string
from pathlib import Path


def password_strength(password):
    checks = {'At least 12 characters': len(password) >= 12,
              'Lowercase': any(c.islower() for c in password),
              'Uppercase': any(c.isupper() for c in password),
              'Digit': any(c.isdigit() for c in password),
              'Symbol': any(c in string.punctuation for c in password)}
    return checks


def file_hash(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            digest.update(chunk)
    return digest.hexdigest()


def generate_password(length=20):
    if not 16 <= length <= 256:
        raise ValueError('Length must be between 16 and 256')
    alphabet = string.ascii_letters + string.digits + string.punctuation
    while True:
        password = ''.join(secrets.choice(alphabet) for _ in range(length))
        if all(password_strength(password).values()):
            return password


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('password', help='Check a sample password locally')
    h = sub.add_parser('hash', help='Calculate SHA-256 of a local file')
    h.add_argument('path')
    h.add_argument('--expected', help='Trusted expected SHA-256 digest')
    g = sub.add_parser('generate', help='Generate a random password')
    g.add_argument('--length', type=int, default=20)
    args = parser.parse_args()
    try:
        if args.command == 'password':
            checks = password_strength(getpass.getpass('Sample password: '))
            for name, passed in checks.items():
                print(f'{name}: {"PASS" if passed else "FAIL"}')
            print('Heuristic only: passing does not prove password security.')
        elif args.command == 'hash':
            actual = file_hash(args.path)
            print(actual)
            if args.expected is not None:
                expected = args.expected.strip().lower()
                if len(expected) != 64 or any(c not in string.hexdigits for c in expected):
                    raise ValueError('Expected digest must be 64 hexadecimal characters')
                match = secrets.compare_digest(actual, expected)
                print('MATCH' if match else 'MISMATCH')
                return 0 if match else 1
        else:
            print(generate_password(args.length))
    except (OSError, ValueError) as exc:
        parser.exit(2, f'Error: {exc}\n')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
