import pytest
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.fixtures.user_fixture import deposit_request
from src.main.api.models.deposit_request import DepositRequest


@pytest.mark.api
class TestDeposit:
    def test_deposit(self, api_manager, deposit_request, create_user_request):

        response = api_manager.user_steps.deposit(deposit_request, create_user_request)
        assert deposit_request.accountId == response.id

@pytest.mark.parametrize(
    "accountId, amount",
    [
            (0, 100),
            (-1, 100)
    ]
)
def test_deposit_invalid(api_manager, create_user_request, accountId, amount):

    deposit_request = DepositRequest(accountId=accountId, amount=amount)
    api_manager.user_steps.deposit_invalid(deposit_request, create_user_request)