from ..models import User

def run(): 
        owner = User.objects.create_user(
        email="user@example.com",
        username="user",
        first_name="user",
        last_name="One",
        password="password123"
        )
        print(f"Owner created: {owner.email}, role: {owner.role}")