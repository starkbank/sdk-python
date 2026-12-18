import starkbank
from random import choice
from json import loads, dumps
from unittest import TestCase, main
from starkcore.error import InvalidSignatureError
from tests.utils.user import exampleProject

starkbank.user = exampleProject


class TestEventQuery(TestCase):

    def test_success(self):
        events = list(starkbank.event.query(limit=5))
        for event in events:
            print(event.id)
            for attempt in starkbank.event.attempt.query(event_ids=event.id, limit=1):
                print(starkbank.event.attempt.get(attempt.id).id)
                break


class TestEventPage(TestCase):

    def test_success(self):
        cursor = None
        ids = []
        for _ in range(2):
            events, cursor = starkbank.event.page(limit=2, cursor=cursor)
            for event in events:
                print(event)
                self.assertFalse(event.id in ids)
                ids.append(event.id)
            if cursor is None:
                break
        self.assertTrue(len(ids) == 4)


class TestEventInfoGet(TestCase):
    def test_success(self):
        events = starkbank.event.query(user=exampleProject)
        event_id = next(events).id
        event = starkbank.event.get(user=exampleProject, id=event_id)
        self.assertIsNotNone(event.id)
        self.assertEqual(event_id, event.id)


class TesteEventProcess(TestCase):
    content = '{"event": {"attempt": 0, "created": "2026-12-18T19:51:53.538191+00:00", "delivered": null, "deliveredTo": [], "dependencyId": null, "id": "4674945324417024", "log": {"authentication": "", "created": "2026-12-18T19:50:20.462731+00:00", "errors": [], "id": "5865910508191744", "invoice": {"amount": 12591, "brcode": "00020101021226890014br.gov.bcb.pix2567brcode-h.sandbox.starkinfra.com/v2/7162a22bb40142a8a2b7f96a889e0b735204000053039865802BR5925Empresa Mock 20018183 Ltd6009Sao Paulo62070503***6304D97C", "created": "2026-12-18T19:50:20.457191+00:00", "descriptions": [], "discountAmount": 0, "discounts": [], "displayDescription": "", "due": "2026-12-20T19:50:20.073155+00:00", "expiration": 1, "fee": 0, "fine": 0.0, "fineAmount": 0, "id": "4740010601349120", "interest": 0.0, "interestAmount": 0, "link": "https://starkv2.sandbox.starkbank.com/invoicelink/7162a22bb40142a8a2b7f96a889e0b73", "metadata": {}, "name": "Sim", "nominalAmount": 12591, "pdf": "https://sandbox.api.starkbank.com/v2/invoice/7162a22bb40142a8a2b7f96a889e0b73.pdf", "reversalDisplayDescription": "", "rules": [], "splits": [], "status": "created", "tags": [], "taxId": "883.444.530-97", "transactionIds": [], "updated": "2026-12-18T19:50:24.635742+00:00"}, "type": "created"}, "nextAttemptTime": "2026-12-18T19:51:53.538191+00:00", "subscription": "invoice", "workspaceId": "6341320293482496"}}'
    valid_signature = "MEUCIEswQEcczGFzK6GUYodbxPnI9/7NhTWNImlCzxw40b5TAiEA+6Qhkcd1JhSHMAaCSIdPRL6sUb7V1gu/Y1pwKzMus5A="
    invalid_signature = "MEUCIQDOpo1j+V40DNZK2URL2786UQK/8mDXon9ayEd8U0/l7AIgYXtIZJBTs8zCRR3vmted6Ehz/qfw1GRut/eYyvf1yOk="
    malformed_signature = "something is definitely wrong"

    def test_success(self):
        event = starkbank.event.parse(
            content=self.content,
            signature=self.valid_signature
        )
        print(event)

    def test_normalized_success(self):
        event = starkbank.event.parse(
            content=dumps(loads(self.content), sort_keys=False, indent=4),
            signature=self.valid_signature
        )
        print(event)

    def test_invalid_signature(self):
        with self.assertRaises(InvalidSignatureError):
            starkbank.event.parse(
                content=self.content,
                signature=self.invalid_signature,
            )

    def test_malformed_signature(self):
        with self.assertRaises(InvalidSignatureError):
            starkbank.event.parse(
                content=self.content,
                signature=self.malformed_signature,
            )


class TestEventDelete(TestCase):

    def test_success(self):
        event = choice(list(starkbank.event.query(limit=100, is_delivered=True)))
        event = starkbank.event.delete(event.id)
        print(event)


class TestEventSetDelivered(TestCase):

    def test_success(self):
        event = choice(list(starkbank.event.query(limit=100, is_delivered=False)))
        assert event.is_delivered is False
        event = starkbank.event.update(id=event.id, is_delivered=True)
        event = starkbank.event.get(event.id)
        assert event.is_delivered is True
        print(event)


if __name__ == '__main__':
    main()
