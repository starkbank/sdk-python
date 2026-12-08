from starkcore.utils.api import from_api_json
from starkcore.utils.subresource import SubResource
from starkcore.utils.checks import check_datetime
from ..utils import rest


class PublicKey(SubResource):
    """# PublicKey object
    The PublicKey object contains a public key used by Stark Bank to sign its responses, such as webhook messages.
    Use it to verify that a message really came from Stark Bank. The most recent PublicKey is the one currently
    in use by the API; older ones can be used to verify older messages.
    ## Attributes (return-only):
    - content [string]: PEM-encoded public key content. ex: "-----BEGIN PUBLIC KEY-----\nMFYwEAYHKoZIzj0CAQYFK4EEAAoDQgAE...\n-----END PUBLIC KEY-----"
    - created [datetime.datetime]: creation datetime for the PublicKey. ex: datetime.datetime(2020, 3, 10, 10, 30, 0, 0)
    """

    def __init__(self, content, created):
        self.content = content
        self.created = check_datetime(created)


_resource = {"class": PublicKey, "name": "PublicKey"}


def query(limit=None, user=None):
    """# Retrieve PublicKeys
    Receive a generator of PublicKey objects, ordered by creation date from newest to oldest
    ## Parameters (optional):
    - limit [integer, default None]: maximum number of objects to be retrieved. It must be an integer between 1 and 100. Unlimited if None. ex: 1
    - user [Organization/Project object, default None]: Organization or Project object. Not necessary if starkbank.user was set before function call
    ## Return:
    - generator of PublicKey objects with updated attributes
    """
    cursor = None
    while True:
        publicKeys, cursor = page(
            cursor=cursor,
            limit=limit,
            user=user,
        )
        for publicKey in publicKeys:
            yield publicKey

        if limit or not cursor:
            break


def page(cursor=None, limit=None, user=None):
    """# Retrieve paged PublicKeys
    Receive a list of up to 100 PublicKey objects, ordered by creation date from newest to oldest,
    and the cursor to the next page. Use this function instead of query if you want to manually page your requests.
    ## Parameters (optional):
    - cursor [string, default None]: cursor returned on the previous page function call
    - limit [integer, default 100]: maximum number of objects to be retrieved. It must be an integer between 1 and 100. ex: 50
    - user [Organization/Project object, default None]: Organization or Project object. Not necessary if starkbank.user was set before function call
    ## Return:
    - list of PublicKey objects with updated attributes
    - cursor to retrieve the next page of PublicKey objects
    """
    # rest.get_page can't be used: starkcore derives the list key from the resource name's last word ("keys"),
    # but this endpoint returns "publicKeys"
    json = rest.get_raw(
        path="public-key",
        query={"cursor": cursor, "limit": limit},
        user=user,
    ).json()
    publicKeys = [from_api_json(_resource, publicKeyJson) for publicKeyJson in json["publicKeys"]]
    return publicKeys, json.get("cursor")
