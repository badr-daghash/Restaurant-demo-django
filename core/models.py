from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.conf import settings
# Create your models here.


# ? Restaurant Model
class Restaurant(models.Model):
    class CityChoices(models.TextChoices):
        CAIRO = "CA", "Cairo"
        ALEXANDRIA = "ALEX", "Alexandria"
        PORTSAID = "PS", "Portsaid"
        GIZA = "GZ", "Giza"

    name = models.CharField(max_length=150)
    city = models.CharField(max_length=4, choices=CityChoices.choices)
    rating = models.PositiveSmallIntegerField(
        # must use .full_clean()  then .save()
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    opening_time = models.TimeField()
    closing_time = models.TimeField()
    
    def __str__(self):
        return self.name


# ? Table Model
class Table(models.Model):
    restaurant = models.ForeignKey(
        Restaurant, related_name="tables", on_delete=models.CASCADE
    )
    table_number = models.PositiveSmallIntegerField()
    seats = models.PositiveSmallIntegerField()

    def __str__(self):
        return f"{self.restaurant.name} - Table {self.table_number}"


class Reservation(models.Model):
    table = models.ForeignKey(
        Table, related_name="revervations", on_delete=models.CASCADE
    )
    user_name = models.CharField(max_length=120)
    user_email = models.EmailField()
    reservation_date = models.DateField()
    reservation_time = models.TimeField()

    def __str__(self):
        return f"{self.user_name} - {self.table}"
