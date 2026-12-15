import starkbank
from re import match
from unittest import TestCase, main
from unittest.mock import patch
from starkcore.error import InputErrors
from tests.utils.user import exampleProject


starkbank.user = exampleProject


class TestBoletoLinkCreate(TestCase):

    def test_success(self):
        customer = next(starkbank.boletocustomer.query(limit=1))
        link = starkbank.boletolink.create(customer.id)
        self.assertIsInstance(link, starkbank.BoletoLink)
        self.assertTrue(match(r"^[0-9a-f]{32}$", link.id))
        self.assertTrue(link.url.endswith("/boletolink/" + link.id))

    def test_twice_returns_same_link(self):
        customer = next(starkbank.boletocustomer.query(limit=1))
        first = starkbank.boletolink.create(customer.id)
        second = starkbank.boletolink.create(customer.id)
        self.assertEqual(first.id, second.id)
        self.assertEqual(first.url, second.url)

    def test_fail_invalid_customer(self):
        with self.assertRaises(InputErrors) as context:
            starkbank.boletolink.create("0")
        self.assertEqual(["invalidCustomer"], [error.code for error in context.exception.errors])

    def test_fail_invalid_email(self):
        customer = next(starkbank.boletocustomer.query(limit=1))
        with self.assertRaises(InputErrors) as context:
            starkbank.boletolink.create(customer.id, emails=["not-an-email"])
        self.assertEqual(["invalidEmail"], [error.code for error in context.exception.errors])


class TestBoletoLinkPayload(TestCase):

    def test_no_emails_key_without_emails(self):
        response = type("Response", (), {"json": lambda self: {"sharedlink": {"id": "a" * 32, "url": "u"}}})()
        with patch("starkbank.utils.rest.post_raw", return_value=response) as post:
            starkbank.boletolink.create("123")
            starkbank.boletolink.create("123", emails=[])
        for call in post.call_args_list:
            self.assertEqual({"customerId": "123"}, call.kwargs["payload"])


if __name__ == '__main__':
    main()
