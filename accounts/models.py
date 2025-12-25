from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)


# Create your models here.
class UserManager(BaseUserManager):
    def create_user(self, email, username, first_name, last_name, password=None ,role='user' ):
        if not email:
            raise ValueError("Please enter a valid email")

        user = self.model(
            email=self.normalize_email(email),
            username=username,
            first_name=first_name,
            last_name=last_name,
            role = role 
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    def create_staff(self, email, username, first_name, last_name, password=None ):
        return self.create_user(email, username, first_name , last_name,password, role='staff')

    def create_admin(self, email, username, first_name, last_name, password=None ):
        return self.create_user(email, username, first_name , last_name,password, role='owner')

    def create_superuser(self, username, first_name, last_name, email, password):
        user = self.create_user(
            email=email,
            username=username,
            first_name=first_name,
            last_name=last_name,
            password=password,
            role='admin'
        )
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user


class User(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = (
        ("user", "User"),
        ("staff", "Staff"),
        ("owner", "Owner"),
        ("admin", "Admin"),
    )
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=100, unique=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="user")

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username", "first_name", "last_name"]

    def __str__(self):
        return self.email
