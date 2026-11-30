import starkbank
from unittest import TestCase, main
from tests.utils.user import exampleProject
from tests.utils.costCenter import generateExampleCostCenter


starkbank.user = exampleProject


def _createExampleCostCenter(testCase):
    example = generateExampleCostCenter()
    center = starkbank.costcenter.create(
        name=example.name,
        users=example.users,
        rules=example.rules,
        self_approval=example.self_approval,
        policy=example.policy,
    )
    testCase.addCleanup(_deleteIfExists, center.id)
    return center


def _deleteIfExists(id):
    try:
        starkbank.costcenter.delete(id)
    except starkbank.error.InputErrors:
        pass


def _errorCodes(context):
    return [error.code for error in context.exception.errors]


class TestCostCenterCreateGetDelete(TestCase):

    def test_success(self):
        center = _createExampleCostCenter(self)
        self.assertIsNotNone(center.id)
        self.assertEqual(center.policy.allowed_tax_ids, ["20.018.183/0001-80"])
        self.assertEqual(center.rules[0].eligibles[0].id, exampleProject.id)

        fetched = starkbank.costcenter.get(center.id, expand=["emailBoxes"])
        self.assertEqual(fetched.id, center.id)
        self.assertEqual(fetched.name, center.name)
        self.assertIsInstance(fetched.users[0], starkbank.costcenter.User)

        deleted = starkbank.costcenter.delete(center.id)
        self.assertEqual(deleted.id, center.id)

        with self.assertRaises(starkbank.error.InputErrors) as context:
            starkbank.costcenter.get(center.id)
        self.assertIn("invalidCostCenter", _errorCodes(context))


class TestCostCenterCreateWithDictionaries(TestCase):

    def test_success(self):
        example = generateExampleCostCenter()
        center = starkbank.costcenter.create(
            name=example.name,
            self_approval=True,
            users=[{"id": exampleProject.id, "type": "project", "permissions": ["view"]}],
            rules=[{
                "name": "Default",
                "amountTrigger": 1,
                "approvalsRequired": 1,
                "eligibles": [{"id": exampleProject.id, "type": "project"}],
            }],
        )
        self.addCleanup(_deleteIfExists, center.id)
        self.assertIsNone(center.policy)
        self.assertTrue(center.self_approval)


class TestCostCenterUpdate(TestCase):

    def test_success(self):
        center = _createExampleCostCenter(self)
        name = "{name}-updated".format(name=center.name)

        updated = starkbank.costcenter.update(
            center.id,
            name=name,
            policy=starkbank.costcenter.Policy(payment_types=["transfer", "boleto-payment"]),
        )
        self.assertEqual(updated.name, name)
        self.assertEqual(updated.policy.payment_types, ["transfer", "boleto-payment"])
        self.assertEqual(updated.policy.allowed_tax_ids, [])
        self.assertEqual(len(updated.rules), 1)

        updated = starkbank.costcenter.update(
            center.id,
            policy=starkbank.costcenter.Policy(
                payment_types=[],
                allowed_tax_ids=[],
                allowed_pix_keys=[],
                allowed_accounts=[],
            ),
        )
        self.assertEqual(updated.policy.payment_types, [])

        example = generateExampleCostCenter()
        updated = starkbank.costcenter.update(center.id, users=example.users, rules=example.rules)
        self.assertEqual(updated.users[0].id, exampleProject.id)

    def test_empty_update(self):
        center = _createExampleCostCenter(self)
        with self.assertRaises(starkbank.error.InputErrors) as context:
            starkbank.costcenter.update(center.id)
        self.assertIn("invalidJson", _errorCodes(context))


class TestCostCenterInvalid(TestCase):

    def test_invalid_name(self):
        example = generateExampleCostCenter()
        with self.assertRaises(starkbank.error.InputErrors) as context:
            starkbank.costcenter.create(
                name="Invalid Name",
                users=example.users,
                rules=example.rules,
                self_approval=example.self_approval,
            )
        self.assertIn("invalidName", _errorCodes(context))

    def test_duplicate_name(self):
        center = _createExampleCostCenter(self)
        example = generateExampleCostCenter()
        with self.assertRaises(starkbank.error.InputErrors) as context:
            starkbank.costcenter.create(
                name=center.name,
                users=example.users,
                rules=example.rules,
                self_approval=example.self_approval,
            )
        self.assertIn("invalidCostCenter", _errorCodes(context))


class TestCostCenterQuery(TestCase):

    def test_success(self):
        center = _createExampleCostCenter(self)
        centers = list(starkbank.costcenter.query(ids=[center.id]))
        self.assertEqual([found.id for found in centers], [center.id])

        centers = list(starkbank.costcenter.query(limit=5))
        self.assertTrue(0 < len(centers) <= 5)

    def test_search(self):
        center = _createExampleCostCenter(self)
        centers = list(starkbank.costcenter.query(search=center.name))
        self.assertIn(center.id, [found.id for found in centers])


class TestCostCenterPage(TestCase):

    def test_success(self):
        for _ in range(3):
            _createExampleCostCenter(self)

        centers, cursor = starkbank.costcenter.page(limit=2)
        self.assertEqual(len(centers), 2)
        self.assertIsNotNone(cursor)

        ids = {center.id for center in centers}
        centers, cursor = starkbank.costcenter.page(limit=2, cursor=cursor)
        for center in centers:
            self.assertNotIn(center.id, ids)
            ids.add(center.id)
        self.assertTrue(len(ids) >= 3)


if __name__ == '__main__':
    main()
