from django.shortcuts import render ,redirect
from django.contrib.auth import authenticate , login ,logout
from django.contrib import messages
from .forms import CustomUserCreationForm
# Create your views here.
def register(request):
    if request.method == 'POST' : 
        form = CustomUserCreationForm(request.POST) 
        if form.is_valid(): 
            user = form.save() 
            print(user)
            return redirect('accounts:login')
    else : 
        form = CustomUserCreationForm()        
            
    return render(request,'accounts/register.html',{'form':form})

def user_login(request):
    if request.method == "POST" : 
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request , email= email , password = password) 
    
        if user is not None : 
            login(request , user  )
            print('success')
            return redirect("restaurant_list") 
        else : 
            messages.error(request,"Invalid credentials")
        print('success')    
    return render(request, 'accounts/login.html')


def user_logout(request):
    logout(request) 
    return redirect('accounts:login')