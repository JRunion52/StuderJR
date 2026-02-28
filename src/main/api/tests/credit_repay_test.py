import pytest
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.models.credit_repay_request import CreditRepayRequest

@pytest.mark.api
class TestCreditRepay:
    def test_credit(self, api_manager, credit_repay_request, create_user_credit_request):

        response = api_manager.user_steps.credit_repay(credit_repay_request, create_user_credit_request)
        assert credit_repay_request.creditId == response.creditId

@pytest.mark.parametrize(
    "creditId, amount, accountId",
    [
            (0, 10000, 70),
            (-1, 10000, 71)
    ]
)
def test_credit_repay_invalid(api_manager, credit_request, create_user_credit_request, amount, creditId, accountId):

    credit_repay_request = CreditRepayRequest(amount=amount, accountId=accountId, creditId=creditId)
    api_manager.user_steps.credit_repay_invalid(credit_repay_request, create_user_credit_request)