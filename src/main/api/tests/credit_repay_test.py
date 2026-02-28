import pytest
from src.main.api.fixtures.api_fixture import api_manager


@pytest.mark.api
class TestCreditRepay:
    def test_credit(self, api_manager, credit_repay_request, create_user_credit_request):

        response = api_manager.user_steps.credit_repay(credit_repay_request, create_user_credit_request)
        assert credit_repay_request.creditId == response.creditId