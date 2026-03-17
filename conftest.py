import pytest
from unittest.mock import Mock

from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient

@pytest.fixture
def burgers():
    return Burger()
 
@pytest.fixture
def mock_bun():
    mock = Mock(spec=Bun)
    mock.get_name.return_value = "test_bun"
    mock.get_price.return_value = 100
    return mock

@pytest.fixture
def mock_ingredient():
    mock = Mock(spec=Ingredient)
    mock.get_name.return_value = "test_ingredient"
    mock.get_price.return_value = 50
    mock.get_type.return_value = "SAUCE"
    return mock        