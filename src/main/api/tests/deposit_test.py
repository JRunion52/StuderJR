import pytest
from src.main.api.fixtures.api_fixture import api_manager


@pytest.mark.api
class TestDeposit:
    def test_deposit(self, api_manager, deposit_request, create_user_request):

        response = api_manager.user_steps.deposit(deposit_request, create_user_request)
        assert deposit_request.accountId == response.id