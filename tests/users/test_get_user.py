from app.models import create_user, get_user
from jsonschema import validate
from schemas.user_schema import user_schema

def test_get_user():
    user_id = create_user("Mauro", "mauro@example.com")
    user = get_user(user_id)
    
    response = {
        "id": user["id"],
        "name": user["name"],
        "email": user["email"]
    }
    
    validate(instance=response, schema=user_schema)
    
    assert response["name"] == "Mauro"
