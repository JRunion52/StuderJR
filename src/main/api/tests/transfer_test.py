import pytest

from src.main.api.models.transfer_request import TransferRequest


@pytest.mark.api
class TestTransfer:
    def test_transfer(self, api_manager, deposit_request, create_user_request, transfer_request):

        response = api_manager.user_steps.transfer(transfer_request, create_user_request, deposit_request)
        assert transfer_request.fromAccountId == response.fromAccountId
        assert transfer_request.toAccountId == response.toAccountId
        assert response.fromAccountIdBalance == 0


@pytest.mark.parametrize(
    "fromAccountId, toAccountId, amount",
    [
            (0, 4, 2000),
            (-1, 5, 3000)
    ]
)
def test_transfer_invalid(api_manager, deposit_request, create_user_request, transfer_request, fromAccountId, toAccountId, amount):

    transfer_request = TransferRequest(fromAccountId=fromAccountId, toAccountId=toAccountId, amount=amount)
    api_manager.user_steps.transfer_invalid(transfer_request, create_user_request)
