from starkcore.utils.api import from_api_json
from starkcore.utils.subresource import SubResource


class Policy(SubResource):
    """# costcenter.Policy object
    The costcenter.Policy object restricts the payments that can be requested in a CostCenter.
    An empty or missing list means no restriction on that dimension.
    allowed_tax_ids, allowed_pix_keys and allowed_accounts are evaluated together: a payment passes if it matches
    at least one of the restrictions it can be compared to. A payment that carries none of the restricted data,
    such as a utility payment, is not blocked by them, so use payment_types to block those.
    The policy is checked when the request is created and again right before the payment is sent.
    ## Parameters (optional):
    - payment_types [list of strings, default None]: allowed payment types. Options: "transfer", "boleto-payment", "utility-payment", "tax-payment", "darf-payment", "brcode-payment", "starkcode-payment", "transaction", "str-bacen-payment", "str-internal-request", "str-external-request", "str-institution-request" or "str-institution-reversal". ex: ["transfer", "brcode-payment"]
    - allowed_tax_ids [list of strings, default None]: up to 100 receiver CPFs or CNPJs, with or without punctuation. ex: ["20.018.183/0001-80"]
    - allowed_pix_keys [list of strings, default None]: up to 100 receiver Pix keys. ex: ["tony@starkbank.com"]
    - allowed_accounts [list of dictionaries, default None]: up to 100 receiver accounts, each with "bankCode", "branchCode", "accountNumber" and "taxId", all mandatory. ex: [{"bankCode": "20018183", "branchCode": "0001", "accountNumber": "6341320293413440", "taxId": "20.018.183/0001-80"}]
    """

    def __init__(self, payment_types=None, allowed_tax_ids=None, allowed_pix_keys=None, allowed_accounts=None):
        self.payment_types = payment_types
        self.allowed_tax_ids = allowed_tax_ids
        self.allowed_pix_keys = allowed_pix_keys
        self.allowed_accounts = allowed_accounts


_resource = {"class": Policy, "name": "Policy"}


def parse_policy(policy):
    if policy is None:
        return None
    if isinstance(policy, Policy):
        return policy
    return from_api_json(_resource, policy)
