import pytest

from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.deposit_request import DepositRequest
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.models.credit_request import CreditRequest


@pytest.fixture
def create_user_request(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request

@pytest.fixture
def create_user_credit_request(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserCreditRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request


@pytest.fixture
def deposit_request(api_manager, create_user_request):
    account = api_manager.user_steps.create_account(create_user_request)
    return DepositRequest(
        accountId=account.id,
        amount=1500
    )

@pytest.fixture
def transfer_request(api_manager, create_user_request, deposit_request):
    api_manager.user_steps.deposit(deposit_request, create_user_request)
    account2 = api_manager.user_steps.create_account(create_user_request)
    return TransferRequest(
        fromAccountId=deposit_request.accountId,
        toAccountId=account2.id,
        amount=1500
    )

@pytest.fixture
def credit_request(api_manager, create_user_credit_request):
    account = api_manager.user_steps.create_account(create_user_credit_request)
    return CreditRequest(
        accountId=account.id,
        amount=10000,
        termMonths=12
    )

@pytest.fixture
def credit_repay_request(api_manager, credit_request, create_user_credit_request):
    credit = api_manager.user_steps.credit(credit_request, create_user_credit_request)
    return CreditRepayRequest(
        creditId = credit.creditId,
        accountId = credit_request.accountId,
        amount = 10000
    )
