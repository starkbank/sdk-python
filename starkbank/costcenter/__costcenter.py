from starkcore.utils.checks import check_datetime
from starkcore.utils.resource import Resource
from ..utils import rest
from .__user import parse_users
from .__rule import parse_rules
from .__policy import parse_policy


class CostCenter(Resource):
    """# CostCenter object
    CostCenters group the PaymentRequests of your Workspace. Each cost center defines who can view and create
    requests in it, the approval rules every request must satisfy before it is paid, and an optional policy
    restricting which payment types and receivers are allowed.
    Approving, denying and scheduling payment requests is done exclusively in the Web Banking, so every payment
    goes through a manual check before it is sent.
    ## Parameters (required):
    - name [string]: cost center name, unique in the Workspace. Must start with "#" and have only lowercase letters and numbers, with words separated by "-" or "_". ex: "#marketing"
    - users [list of costcenter.User objects or dictionaries]: entities with access to the cost center and their permissions. ex: [starkbank.costcenter.User(id="5656565656565656", type="member", permissions=["view", "request"])]
    - rules [list of costcenter.Rule objects or dictionaries]: approval rules. At least one rule must have amount_trigger=1. ex: [starkbank.costcenter.Rule(name="Default", amount_trigger=1, approvals_required=1, eligibles=[starkbank.costcenter.Eligible(id="5656565656565656", type="member")])]
    - self_approval [bool]: whether the entity that created a payment request can also approve it. When False, make sure each rule has enough other eligibles. ex: False
    ## Parameters (optional):
    - policy [costcenter.Policy object or dictionary, default None]: restrictions on the payment types and receivers allowed in the cost center. ex: starkbank.costcenter.Policy(payment_types=["transfer"])
    ## Attributes (return-only):
    - id [string]: unique id returned when the cost center is created. ex: "5656565656565656"
    - email_boxes [list of dictionaries]: email boxes bound to the cost center. Only returned when "emailBoxes" is passed in the expand parameter, and on create and update responses.
    - badge_count [integer]: number of payment requests in the cost center awaiting an action from the user making the call. ex: 0
    - created [datetime.datetime]: creation datetime for the cost center. ex: datetime.datetime(2020, 3, 10, 10, 30, 0, 0)
    - updated [datetime.datetime]: latest update datetime for the cost center. ex: datetime.datetime(2020, 3, 10, 10, 30, 0, 0)
    """

    def __init__(self, name, users, rules, self_approval, policy=None, id=None, email_boxes=None, badge_count=None,
                 created=None, updated=None):
        Resource.__init__(self, id=id)

        self.name = name
        self.users = parse_users(users)
        self.rules = parse_rules(rules)
        self.self_approval = self_approval
        self.policy = parse_policy(policy)
        self.email_boxes = email_boxes
        self.badge_count = badge_count
        self.created = check_datetime(created)
        self.updated = check_datetime(updated)


_resource = {"class": CostCenter, "name": "CostCenter"}


def create(name, users, rules, self_approval, policy=None, user=None):
    """# Create CostCenter
    Send a single CostCenter for creation in the Stark Bank API
    ## Parameters (required):
    - name [string]: cost center name, unique in the Workspace. Must start with "#" and have only lowercase letters and numbers, with words separated by "-" or "_". ex: "#marketing"
    - users [list of costcenter.User objects or dictionaries]: entities with access to the cost center and their permissions. ex: [starkbank.costcenter.User(id="5656565656565656", type="member", permissions=["view", "request"])]
    - rules [list of costcenter.Rule objects or dictionaries]: approval rules. At least one rule must have amount_trigger=1. ex: [starkbank.costcenter.Rule(name="Default", amount_trigger=1, approvals_required=1, eligibles=[starkbank.costcenter.Eligible(id="5656565656565656", type="member")])]
    - self_approval [bool]: whether the entity that created a payment request can also approve it. ex: False
    ## Parameters (optional):
    - policy [costcenter.Policy object or dictionary, default None]: restrictions on the payment types and receivers allowed in the cost center. ex: starkbank.costcenter.Policy(payment_types=["transfer"])
    - user [Organization/Project object, default None]: Organization or Project object. Not necessary if starkbank.user was set before function call
    ## Return:
    - CostCenter object with updated attributes
    """
    center = CostCenter(
        name=name,
        users=users,
        rules=rules,
        self_approval=self_approval,
        policy=policy,
    )
    return rest.post_single(resource=_resource, entity=center, user=user)


def get(id, expand=None, user=None):
    """# Retrieve a specific CostCenter
    Receive a single CostCenter object previously created in the Stark Bank API by its id
    ## Parameters (required):
    - id [string]: object unique id. ex: "5656565656565656"
    ## Parameters (optional):
    - expand [list of strings, default None]: fields to expand information. Options: ["emailBoxes"]
    - user [Organization/Project object, default None]: Organization or Project object. Not necessary if starkbank.user was set before function call
    ## Return:
    - CostCenter object with updated attributes
    """
    return rest.get_id(resource=_resource, id=id, expand=expand, user=user)


def query(limit=None, ids=None, search=None, user=None):
    """# Retrieve CostCenters
    Receive a generator of CostCenter objects previously created in the Stark Bank API
    When searching, matches may be spread across pages, so leave limit as None to read every page.
    ## Parameters (optional):
    - limit [integer, default None]: maximum number of objects to be retrieved. Unlimited if None. ex: 35
    - ids [list of strings, default None]: list of ids to filter retrieved objects. ex: ["5656565656565656", "4545454545454545"]
    - search [string, default None]: search cost centers by name. ex: "#marketing"
    - user [Organization/Project object, default None]: Organization or Project object. Not necessary if starkbank.user was set before function call
    ## Return:
    - generator of CostCenter objects with updated attributes
    """
    return rest.get_stream(resource=_resource, limit=limit, ids=ids, search=search, user=user)


def page(cursor=None, limit=None, ids=None, search=None, user=None):
    """# Retrieve paged CostCenters
    Receive a list of up to 100 CostCenter objects previously created in the Stark Bank API and the cursor to the next page.
    Use this function instead of query if you want to manually page your requests.
    When searching, matches may be spread across pages, so keep following the cursor until it is None.
    ## Parameters (optional):
    - cursor [string, default None]: cursor returned on the previous page function call
    - limit [integer, default 100]: maximum number of objects to be retrieved. It must be an integer between 1 and 100. ex: 50
    - ids [list of strings, default None]: list of ids to filter retrieved objects. ex: ["5656565656565656", "4545454545454545"]
    - search [string, default None]: search cost centers by name. ex: "#marketing"
    - user [Organization/Project object, default None]: Organization or Project object. Not necessary if starkbank.user was set before function call
    ## Return:
    - list of CostCenter objects with updated attributes
    - cursor to retrieve the next page of CostCenter objects
    """
    return rest.get_page(
        resource=_resource,
        cursor=cursor,
        limit=limit,
        ids=ids,
        search=search,
        user=user,
    )


def update(id, name=None, users=None, rules=None, self_approval=None, policy=None, user=None):
    """# Update CostCenter entity
    Update a CostCenter by passing its id. At least one parameter must be informed, and the ones left out are kept unchanged.
    users and rules replace the whole list, so send every user or rule the cost center must keep.
    A partial policy clears the restrictions it leaves out. To remove all restrictions, send a policy with every list empty.
    ## Parameters (required):
    - id [string]: CostCenter id. ex: "5656565656565656"
    ## Parameters (optional):
    - name [string, default None]: new cost center name, following the same format as on creation. ex: "#marketing-latam"
    - users [list of costcenter.User objects or dictionaries, default None]: new list of entities with access to the cost center.
    - rules [list of costcenter.Rule objects or dictionaries, default None]: new list of approval rules, following the same constraints as on creation.
    - self_approval [bool, default None]: whether the entity that created a payment request can also approve it. ex: True
    - policy [costcenter.Policy object or dictionary, default None]: new policy. ex: starkbank.costcenter.Policy(payment_types=["transfer", "boleto-payment"])
    - user [Organization/Project object, default None]: Organization or Project object. Not necessary if starkbank.user was set before function call
    ## Return:
    - target CostCenter with updated attributes
    """
    payload = {
        "name": name,
        "users": users,
        "rules": rules,
        "selfApproval": self_approval,
        "policy": policy,
    }
    return rest.patch_id(resource=_resource, id=id, payload=payload, user=user)


def delete(id, user=None):
    """# Delete a CostCenter entity
    Delete a CostCenter previously created in the Stark Bank API. This action cannot be undone.
    Payment requests still pending in the cost center are not canceled, so resolve them before deleting it.
    ## Parameters (required):
    - id [string]: CostCenter unique id. ex: "5656565656565656"
    ## Parameters (optional):
    - user [Organization/Project object, default None]: Organization or Project object. Not necessary if starkbank.user was set before function call
    ## Return:
    - deleted CostCenter object
    """
    return rest.delete_id(resource=_resource, id=id, user=user)

