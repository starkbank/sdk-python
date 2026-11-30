from starkcore.utils.api import from_api_json
from starkcore.utils.subresource import SubResource


class User(SubResource):
    """# costcenter.User object
    The costcenter.User object grants a member, project or other entity access to a CostCenter.
    ## Parameters (required):
    - id [string]: unique id of the entity receiving access. ex: "5656565656565656"
    - type [string]: entity type. Options: "member", "project", "organization", "box" or "system"
    - permissions [list of strings]: permissions granted to the entity. Options: "view" (see the cost center and its requests), "request" (create payment requests) and "schedule" (schedule approved requests in the Web Banking). ex: ["view", "request"]
    ## Attributes (return-only):
    - name [string]: entity name. ex: "Tony Stark"
    - email [string]: entity email. ex: "tony@starkbank.com"
    - picture_url [string]: entity profile picture URL
    - status [string]: entity status. ex: "active"
    """

    def __init__(self, id, type, permissions, name=None, email=None, picture_url=None, status=None):
        self.id = id
        self.type = type
        self.permissions = permissions
        self.name = name
        self.email = email
        self.picture_url = picture_url
        self.status = status


_resource = {"class": User, "name": "User"}


def parse_users(users):
    if users is None:
        return None
    parsed = []
    for user in users:
        if isinstance(user, User):
            parsed.append(user)
            continue
        parsed.append(from_api_json(_resource, user))
    return parsed
