import pytest
from app.models import create_user

@pytest.mark.parametrize("name, email", [
    ("John Doe", "john.doe@example.com"),
    ("Jane Smith", "jane.smith@example.com"),
])
def test_creat_user(name, email):
    user_id = create_user(name, email)
    
    assert user_id is not None
    assert isinstance(user_id, int)
    