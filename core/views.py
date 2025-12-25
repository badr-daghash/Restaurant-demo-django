from django.shortcuts import render, get_object_or_404, redirect 
from django.urls import reverse
from .models import Reservation, Restaurant, Table
from django.core.exceptions import ValidationError
from django.contrib.auth.decorators import login_required


@login_required
def restaurant_list(request):
    restaurants = Restaurant.objects.all()
    return render(request, "core/restaurant_list.html", {"restaurants": restaurants})

@login_required
def restaurant_details(request, id):  
     
    restaurant = get_object_or_404(Restaurant.objects.prefetch_related("tables"), id=id)
    return render(request, "core/restaurant_detail.html", {"restaurant": restaurant})

@login_required
def reservation_create(request, table_id):
    table = get_object_or_404(Table, id=table_id)
    if request.method == "POST":
        Reservation.objects.create(
            table=table,
            user_name=request.POST["user_name"],
            user_email=request.POST["user_email"],
            reservation_date=request.POST["reservation_date"],
            reservation_time=request.POST["reservation_time"],
        )
        return redirect("restaurant_list")
    return render(request, "core/reservation_create.html", {"table": table})

@login_required
def restaurant_create(request): 
    form_city_choices = Restaurant.CityChoices.choices 

    if request.method == 'POST': 
        name = request.POST['name']
        city = request.POST['city'] 
        rating = request.POST['rating'] 
        opening = request.POST['opening_time']
        closing = request.POST['closing_time']
        
        restaurant = Restaurant(
            name = name ,
            city = city , 
            rating = rating , 
            opening_time = opening,
            closing_time = closing 
        )
        try: 
           restaurant.full_clean()
           restaurant.save() 
           return redirect(reverse('restaurant_list')) 
        except ValidationError as e : 
            return render(request,'core/restaurant_list.html',{"errors":e,"form_city_choices":form_city_choices})
    return render(request, "core/restaurant_create.html",{"form_city_choices": form_city_choices})
