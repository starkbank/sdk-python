from starkcore.utils.api import from_api_json
from starkcore.utils.resource import Resource
from ..utils import rest


class BoletoCustomer(Resource):
    """# BoletoCustomer object
    The BoletoCustomer object represents the payer of your boletos. A BoletoCustomer is created with the first
    boleto issued to a tax ID and updated with the name and address of the next boletos issued to it.
    Use its id to create a BoletoLink, the page where the payer sees all of their boletos.
    ## Attributes (return-only):
    - id [string]: unique id of the customer. ex: "5656565656565656"
    - name [string]: customer full name. ex: "Anthony Edward Stark"
    - tax_id [string]: customer CPF or CNPJ. ex: "012.345.678-90"
    - email [string]: customer email, None if unknown. ex: "tony@starkindustries.com"
    - phone [string]: customer phone, None if unknown. ex: "+5511999999999"
    - tags [list of strings]: list of strings for tagging. ex: ["travel", "food"]
    - address [dictionary of strings]: customer address with the keys streetLine1, streetLine2, district, city, zipCode and stateCode
    - charge_count [dictionary of integers]: number of boletos of this customer. Keys: "pending" and "overdue". ex: {"pending": 2, "overdue": 1}
    """

    def __init__(self, id=None, name=None, tax_id=None, email=None, phone=None, tags=None, address=None, charge_count=None):
        Resource.__init__(self, id=id)

        self.name = name
        self.tax_id = tax_id
        self.email = email
        self.phone = phone
        self.tags = tags
        self.address = address
        self.charge_count = charge_count


_resource = {"class": BoletoCustomer, "name": "BoletoCustomer"}


def get(id, user=None):
    """# Retrieve a specific BoletoCustomer
    Receive a single BoletoCustomer object by passing its id
    ## Parameters (required):
    - id [string]: object unique id. ex: "5656565656565656"
    ## Parameters (optional):
    - user [Organization/Project object, default None]: Organization or Project object. Not necessary if starkbank.user was set before function call
    ## Return:
    - BoletoCustomer object with updated attributes
    """
    # rest.get_id can't be used: the route is /boleto/customer, not /boleto-customer
    json = rest.get_raw(
        path="boleto/customer/{id}".format(id=id),
        user=user,
    ).json()
    return from_api_json(_resource, json["customer"])


def query(limit=None, tax_id=None, tags=None, user=None):
    """# Retrieve BoletoCustomers
    Receive a generator of BoletoCustomer objects
    ## Parameters (optional):
    - limit [integer, default None]: maximum number of objects to be retrieved. Unlimited if None. ex: 35
    - tax_id [string, default None]: filter for customers with this CPF or CNPJ. ex: "012.345.678-90"
    - tags [list of strings, default None]: tags to filter retrieved objects. ex: ["tony", "stark"]
    - user [Organization/Project object, default None]: Organization or Project object. Not necessary if starkbank.user was set before function call
    ## Return:
    - generator of BoletoCustomer objects with updated attributes
    """
    cursor = None
    while True:
        customers, cursor = page(
            cursor=cursor,
            limit=min(limit, 100) if limit else None,
            tax_id=tax_id,
            tags=tags,
            user=user,
        )
        for customer in customers:
            yield customer

        if limit:
            limit -= len(customers)
        if (limit is not None and limit <= 0) or not cursor:
            break


def page(cursor=None, limit=None, tax_id=None, tags=None, user=None):
    """# Retrieve paged BoletoCustomers
    Receive a list of up to 100 BoletoCustomer objects and the cursor to the next page.
    Use this function instead of query if you want to manually page your requests.
    ## Parameters (optional):
    - cursor [string, default None]: cursor returned on the previous page function call
    - limit [integer, default 100]: maximum number of objects to be retrieved. It must be an integer between 1 and 100. ex: 50
    - tax_id [string, default None]: filter for customers with this CPF or CNPJ. ex: "012.345.678-90"
    - tags [list of strings, default None]: tags to filter retrieved objects. ex: ["tony", "stark"]
    - user [Organization/Project object, default None]: Organization or Project object. Not necessary if starkbank.user was set before function call
    ## Return:
    - list of BoletoCustomer objects with updated attributes
    - cursor to retrieve the next page of BoletoCustomer objects
    """
    # rest.get_page can't be used: the route is /boleto/customer, not /boleto-customer
    json = rest.get_raw(
        path="boleto/customer",
        query={"cursor": cursor, "limit": limit, "tax_id": tax_id, "tags": tags},
        user=user,
    ).json()
    customers = [from_api_json(_resource, customer) for customer in json["customers"]]
    return customers, json.get("cursor")
