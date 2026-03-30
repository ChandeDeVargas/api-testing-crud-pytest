import pytest
from app.models import create_user

@pytest.mark.parametrize("name, email", [
    ("", "john.doe@example.com"),
    ("John Doe", ""),
    ("", ""),
    
])
def test_invalid_users(name, email):
    with pytest.raises(Exception):
        create_user(name, email)