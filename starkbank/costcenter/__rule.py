from starkcore.utils.api import from_api_json
from starkcore.utils.subresource import SubResource
from .__eligible import parse_eligibles


class Rule(SubResource):
    """# costcenter.Rule object
    The costcenter.Rule object defines the approvals a payment request needs before it is paid.
    A rule is activated when the request amount is greater than or equal to its amount_trigger, and every
    activated rule must collect approvals_required approvals from its eligibles.
    At least one rule of the CostCenter must have amount_trigger=1, two rules cannot have the same set of
    eligibles, and approvals_required cannot be greater than the number of eligibles.
    ## Parameters (required):
    - name [string]: rule name. ex: "Default"
    - amount_trigger [integer]: minimum request amount, in cents, that activates the rule. Must be at least 1. ex: 1 (= R$ 0.01)
    - approvals_required [integer]: number of approvals the request needs from the eligibles. ex: 1
    - eligibles [list of costcenter.Eligible objects or dictionaries]: entities allowed to approve. ex: [starkbank.costcenter.Eligible(id="5656565656565656", type="member")]
    """

    def __init__(self, name, amount_trigger, approvals_required, eligibles):
        self.name = name
        self.amount_trigger = amount_trigger
        self.approvals_required = approvals_required
        self.eligibles = parse_eligibles(eligibles)


_resource = {"class": Rule, "name": "Rule"}


def parse_rules(rules):
    if rules is None:
        return None
    parsed = []
    for rule in rules:
        if isinstance(rule, Rule):
            parsed.append(rule)
            continue
        parsed.append(from_api_json(_resource, rule))
    return parsed
