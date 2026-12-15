from starkcore.utils.api import from_api_json
from starkcore.utils.resource import Resource
from ..utils import rest


class BoletoLink(Resource):
    """# BoletoLink object
    The BoletoLink object is the page where a payer sees every boleto issued to them.
    Calling create again for the same customer returns the same link.
    The link never expires and cannot be revoked: send it only to the payer.
    ## Attributes (return-only):
    - id [string]: unique id of the link. ex: "0a1b2c3d4e5f60718293a4b5c6d7e8f9"
    - url [string]: payer page URL. ex: "https://my-workspace.sandbox.starkbank.com/boletolink/0a1b2c3d4e5f60718293a4b5c6d7e8f9"
    """

    def __init__(self, id=None, url=None):
        Resource.__init__(self, id=id)

        self.url = url


_resource = {"class": BoletoLink, "name": "BoletoLink"}


def create(customer_id, emails=None, user=None):
    """# Create a BoletoLink
    Create the link of a BoletoCustomer and, optionally, send it by email
    ## Parameters (required):
    - customer_id [string]: BoletoCustomer id. ex: "5656565656565656"
    ## Parameters (optional):
    - emails [list of strings, default None]: emails that receive the link, again on each call. ex: ["tony@starkindustries.com"]
    - user [Organization/Project object, default None]: Organization or Project object. Not necessary if starkbank.user was set before function call
    ## Return:
    - BoletoLink object with updated attributes
    """
    payload = {"customerId": customer_id}
    if emails:
        payload["emails"] = emails
    # rest.post_single can't be used: the route is /boleto-link and the response key is "sharedlink"
    json = rest.post_raw(
        path="boleto-link",
        payload=payload,
        user=user,
    ).json()
    return from_api_json(_resource, json["sharedlink"])
