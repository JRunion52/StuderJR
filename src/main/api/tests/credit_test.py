import pytest
from src.main.api.fixtures.api_fixture import api_manager


@pytest.mark.api
class TestCredit:
    def test_credit(self, api_manager, credit_request, create_user_credit_request):

        response = api_manager.user_steps.credit(credit_request, create_user_credit_request)
        assert credit_request.accountId == response.id