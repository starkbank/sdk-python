import starkbank
from unittest import TestCase, main
from starkcore.error import InputErrors
from tests.utils.boleto import generateExampleBoletosJson
from tests.utils.user import exampleProject


starkbank.user = exampleProject


class TestBoletoCustomerQuery(TestCase):

    def test_success(self):
        boleto = starkbank.boleto.create(generateExampleBoletosJson(n=1))[0]
        customers = list(starkbank.boletocustomer.query(tax_id=boleto.tax_id, limit=10))
        self.assertEqual(1, len(customers))
        self.assertIsInstance(customers[0], starkbank.BoletoCustomer)
        self.assertEqual(boleto.tax_id, customers[0].tax_id)
        self.assertTrue(customers[0].id)


class TestBoletoCustomerPage(TestCase):

    def test_success(self):
        cursor = None
        ids = []
        for _ in range(2):
            customers, cursor = starkbank.boletocustomer.page(limit=2, cursor=cursor)
            ids.extend(customer.id for customer in customers)
            if not cursor:
                break
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(len(ids) > 2)


class TestBoletoCustomerGet(TestCase):

    def test_success(self):
        customer = next(starkbank.boletocustomer.query(limit=1))
        fetched = starkbank.boletocustomer.get(customer.id)
        self.assertEqual(customer.id, fetched.id)
        self.assertEqual(customer.name, fetched.name)
        self.assertEqual(customer.tax_id, fetched.tax_id)

    def test_fail_invalid_customer(self):
        with self.assertRaises(InputErrors) as context:
            starkbank.boletocustomer.get("0")
        self.assertEqual(["invalidCustomer"], [error.code for error in context.exception.errors])


if __name__ == '__main__':
    main()
