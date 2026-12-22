import starkbank
from unittest import TestCase, main, skipUnless
from tests.utils.user import exampleProject, exampleApiClient


starkbank.user = exampleProject


class TestBalanceGet(TestCase):

    def test_success(self):
        balance = starkbank.balance.get(user=exampleProject)
        print(balance)
        self.assertIsInstance(balance.amount, int)


@skipUnless(exampleApiClient, "SANDBOX_API_CLIENT_ID and SANDBOX_API_CLIENT_PRIVATE_KEY are not set")
class TestBalanceGetApiClient(TestCase):

    def test_success(self):
        balance = starkbank.balance.get(user=exampleApiClient)
        print(balance)
        self.assertIsInstance(balance.amount, int)


if __name__ == '__main__':
    main()
