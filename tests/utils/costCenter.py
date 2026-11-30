import starkbank
from uuid import uuid4
from .user import exampleProject


def generateExampleCostCenter():
    return starkbank.CostCenter(
        name="#sdk-test-{suffix}".format(suffix=uuid4().hex[:12]),
        self_approval=False,
        users=[
            starkbank.costcenter.User(
                id=exampleProject.id,
                type="project",
                permissions=["view", "request"],
            ),
        ],
        rules=[
            starkbank.costcenter.Rule(
                name="Default",
                amount_trigger=1,
                approvals_required=1,
                eligibles=[
                    starkbank.costcenter.Eligible(id=exampleProject.id, type="project"),
                ],
            ),
        ],
        policy=starkbank.costcenter.Policy(
            payment_types=["transfer", "brcode-payment"],
            allowed_tax_ids=["20018183000180"],
        ),
    )
