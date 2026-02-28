import pytest
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.models.credit_request import CreditRequest


@pytest.mark.api
class TestCredit:
    def test_credit(self, api_manager, credit_request, create_user_credit_request):

        response = api_manager.user_steps.credit(credit_request, create_user_credit_request)
        assert credit_request.accountId == response.id

@pytest.mark.parametrize(
    "amount, termMonths, accountId",
    [
            (4000, 12, 70),
            (20000, 12, 71)
    ]
)
def test_credit_invalid(api_manager, credit_request, create_user_credit_request, amount, termMonths, accountId):

    credit_request = CreditRequest(amount=amount, accountId=accountId, termMonths=termMonths)
    api_manager.user_steps.credit_invalid(credit_request, create_user_credit_request)
