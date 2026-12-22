from starkcore.utils.api import from_api_json
from starkcore.utils.subresource import SubResource


class Eligible(SubResource):
    """# costcenter.Eligible object
    The costcenter.Eligible object identifies an entity allowed to approve the payment requests that activate a costcenter.Rule.
    ## Parameters (required):
    - id [string]: unique id of the entity allowed to approve. ex: "5656565656565656"
    - type [string]: entity type. Options: "member", "project", "organization", "box" or "system"
    ## Attributes (return-only):
    - name [string]: entity name. ex: "Tony Stark"
    - email [string]: entity email. ex: "tony@starkbank.com"
    - picture_url [string]: entity profile picture URL
    - status [string]: entity status. ex: "active"
    """

    def __init__(self, id, type, name=None, email=None, picture_url=None, status=None):
        self.id = id
        self.type = type
        self.name = name
        self.email = email
        self.picture_url = picture_url
        self.status = status


_resource = {"class": Eligible, "name": "Eligible"}


def parse_eligibles(eligibles):
    if eligibles is None:
        return None
    parsed = []
    for eligible in eligibles:
        if isinstance(eligible, Eligible):
            parsed.append(eligible)
            continue
        parsed.append(from_api_json(_resource, eligible))
    return parsed
