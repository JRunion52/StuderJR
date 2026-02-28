import pytest


@pytest.mark.api
class TestTransfer:
    def test_transfer(self, api_manager, deposit_request, create_user_request, transfer_request):

        response = api_manager.user_steps.transfer(transfer_request, create_user_request, deposit_request)
        assert transfer_request.fromAccountId == response.fromAccountId
        assert transfer_request.toAccountId == response.toAccountId
        assert response.fromAccountIdBalance == 0