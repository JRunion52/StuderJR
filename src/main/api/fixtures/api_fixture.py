import pytest


@pytest.fixture
def api_manager(created_obj):
    from src.main.api.classes.api_manager import ApiManager
    return ApiManager(created_obj)