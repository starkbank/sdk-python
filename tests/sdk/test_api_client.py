import starkbank
from json import dumps
from unittest import TestCase, main
from unittest.mock import Mock, patch


private_key, _ = starkbank.key.create()


def _create_api_client(workspace_id=None):
    return starkbank.ApiClient(
        environment="sandbox",
        id="5656565656565656",
        private_key=private_key,
        workspace_id=workspace_id,
    )


def _balance_response():
    balance = {"id": "5656565656565656", "amount": 100, "currency": "BRL", "updated": "2026-01-01T00:00:00+00:00"}
    return Mock(status_code=200, content=dumps({"balances": [balance]}).encode("utf-8"), headers={})


class TestApiClientAccessId(TestCase):

    def test_without_workspace(self):
        api_client = starkbank.ApiClient(environment="sandbox", id="5656565656565656", private_key=private_key)
        self.assertEqual("api-client/5656565656565656", api_client.access_id())

    def test_with_workspace(self):
        api_client = _create_api_client(workspace_id="4848484848484848")
        self.assertEqual("api-client/5656565656565656/workspace/4848484848484848", api_client.access_id())


class TestApiClientReplace(TestCase):

    def test_success(self):
        api_client = _create_api_client(workspace_id="4848484848484848")
        replaced = starkbank.ApiClient.replace(api_client, "1212121212121212")
        self.assertIsInstance(replaced, starkbank.ApiClient)
        self.assertEqual("api-client/5656565656565656/workspace/1212121212121212", replaced.access_id())
        self.assertEqual(api_client.environment, replaced.environment)
        self.assertEqual(api_client.pem, replaced.pem)
        self.assertEqual("4848484848484848", api_client.workspace_id)


class TestApiClientUser(TestCase):

    def test_user_parameter(self):
        api_client = _create_api_client(workspace_id="4848484848484848")
        with patch("starkcore.utils.rest.get", return_value=_balance_response()) as get:
            balance = starkbank.balance.get(user=api_client)
        self.assertEqual(100, balance.amount)
        self.assertEqual(
            "api-client/5656565656565656/workspace/4848484848484848",
            get.call_args.kwargs["headers"]["Access-Id"],
        )

    def test_default_user(self):
        with patch.object(starkbank, "user", _create_api_client()):
            with patch("starkcore.utils.rest.get", return_value=_balance_response()) as get:
                balance = starkbank.balance.get()
        self.assertEqual(100, balance.amount)
        self.assertEqual("api-client/5656565656565656", get.call_args.kwargs["headers"]["Access-Id"])


if __name__ == '__main__':
    main()
