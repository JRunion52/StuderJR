import pytest

from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.fixtures.api_fixture import api_manager

@pytest.mark.api
class TestCreateUser():
    @pytest.mark.parametrize(
        "create_user_request",
        [
            (RandomModelGenerator.generate(CreateUserRequest)),
        ]
    )
    def test_create_user_valid(self, api_manager, create_user_request):
        response = api_manager.admin_steps.create_user(create_user_request)

        assert create_user_request.username == response.username
        assert create_user_request.role == response.role

@pytest.mark.parametrize(
"username, password",
    [
        ("абв", "1234567D!"),
        ("ab", "1234567D!"),
        ("abv!", "1234567D!"),
        ("Denis111111", "1234567д"),
        ("Denis111112", "asdfD!"),
        ("Denis111113", "asdfd!"),
        ("Denis111114", "asdfddasds")
    ]
)
def test_create_user_invalid(username, password, api_manager):
    create_user_request = CreateUserRequest(username=username, password=password, role="ROLE_USER")
    api_manager.admin_steps.create_invalid_user(create_user_request)

