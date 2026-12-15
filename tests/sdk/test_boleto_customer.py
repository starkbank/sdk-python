import starkbank
from unittest import TestCase, main
from starkcore.error import InputErrors
from tests.utils.user import exampleProject


starkbank.user = exampleProject


class TestBoletoCustomerQuery(TestCase):

    def test_success(self):
        first = next(starkbank.boletocustomer.query(limit=1))
        customers = list(starkbank.boletocustomer.query(tax_id=first.tax_id, limit=10))
        for customer in customers:
            self.assertIsInstance(customer, starkbank.BoletoCustomer)
            self.assertEqual(first.tax_id, customer.tax_id)
        self.assertIn(first.id, [customer.id for customer in customers])


class TestBoletoCustomerPage(TestCase):

    def test_success(self):
        first = next(starkbank.boletocustomer.query(limit=1))
        customers, _ = starkbank.boletocustomer.page(tax_id=first.tax_id, limit=10)
        for customer in customers:
            self.assertEqual(first.tax_id, customer.tax_id)
        self.assertIn(first.id, [customer.id for customer in customers])

    def test_pages_have_unique_ids(self):
        cursor = None
        ids = []
        for _ in range(2):
            customers, cursor = starkbank.boletocustomer.page(limit=2, cursor=cursor)
            ids.extend(customer.id for customer in customers)
            if not cursor:
                break
        self.assertEqual(len(ids), len(set(ids)))


class TestBoletoCustomerGet(TestCase):

    def test_success(self):
        customer = next(starkbank.boletocustomer.query(limit=1))
        fetched = starkbank.boletocustomer.get(customer.id)
        self.assertEqual(customer.id, fetched.id)
        self.assertEqual(customer.name, fetched.name)
        self.assertEqual(customer.tax_id, fetched.tax_id)
        self.assertIsNotNone(fetched.charge_count)

    def test_fail_invalid_customer(self):
        with self.assertRaises(InputErrors) as context:
            starkbank.boletocustomer.get("0")
        self.assertEqual(["invalidCustomer"], [error.code for error in context.exception.errors])


if __name__ == '__main__':
    main()
