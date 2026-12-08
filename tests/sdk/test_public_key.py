import starkbank
from datetime import datetime
from unittest import TestCase, main
from ellipticcurve import PublicKey
from starkcore.error import InputErrors
from tests.utils.user import exampleProject

starkbank.user = exampleProject


class TestPublicKeyQuery(TestCase):

    def test_success(self):
        publicKeys = list(starkbank.publickey.query())
        self.assertTrue(len(publicKeys) >= 1)
        for publicKey in publicKeys:
            print(publicKey)
            self.assertIsInstance(publicKey, starkbank.PublicKey)
            self.assertTrue("BEGIN PUBLIC KEY" in publicKey.content)
            self.assertIsInstance(publicKey.created, datetime)
            PublicKey.fromPem(publicKey.content)

        createdList = [publicKey.created for publicKey in publicKeys]
        self.assertEqual(createdList, sorted(createdList, reverse=True))

    def test_limit(self):
        publicKeys = list(starkbank.publickey.query(limit=1))
        self.assertEqual(len(publicKeys), 1)

        newest = next(starkbank.publickey.query())
        self.assertEqual(publicKeys[0].content, newest.content)

    def test_fail_invalid_limit(self):
        with self.assertRaises(InputErrors) as context:
            list(starkbank.publickey.query(limit=150))
        errors = context.exception.errors
        for error in errors:
            print(error)
            self.assertEqual("invalidLimit", error.code)
        self.assertEqual(1, len(errors))


class TestPublicKeyPage(TestCase):

    def test_success(self):
        cursor = None
        contents = []
        for _ in range(2):
            publicKeys, cursor = starkbank.publickey.page(limit=1, cursor=cursor)
            self.assertTrue(len(publicKeys) <= 1)
            for publicKey in publicKeys:
                print(publicKey)
                self.assertFalse(publicKey.content in contents)
                contents.append(publicKey.content)
            if cursor is None:
                break
        self.assertTrue(len(contents) >= 1)


if __name__ == '__main__':
    main()
