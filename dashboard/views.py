
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from .forms import CreateUserForm, UserUpdateForm, ProfileUpdateForm
from django.template.loader import render_to_string
from django.contrib import messages
from django.contrib.auth.decorators import login_required


@login_required(login_url = 'login') #prevent page content from showing if user is not logged in
def home(request):
    return render(request, "index.html")

@login_required(login_url = 'login')
def customers(request):
    return render(request, "customer.html", locals())

@login_required(login_url = 'login')
def product(request):
    return render(request, "product.html", locals())

@login_required(login_url = 'login')
def order(request):
    return render(request, "order.html", locals())

@login_required(login_url = 'login')
def profile(request):
     return render(request, 'profile.html')

#to login a user

def login_user(request):
      if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
             login(request, user)
             return redirect("dashboard-customers") 
            #return render(request, "customer.html", locals())
             #return redirect(f"/dashboard/customers/?user={user.username}")
             #return redirect("dashboard-customers")
        else:
            messages.warning(request, ("Please enter a correct username and password"))
            return render(request, "login.html", {})
      else:
        return render(request, 'login.html')
#to register a new user
def register(request):
    if request.method == 'POST':
           form = CreateUserForm(request.POST)
           if form.is_valid():
                form.save()
                return redirect('login')
    else:
         form = CreateUserForm()
    context = {
        'form':form
    }
    return render(request, 'register.html', context)

def logout_user(request):
    logout(request)
    messages.warning(request, ("You  logged out"))
    return render(request, 'login.html', {})


def profile_update(request):
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance = request.user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance = request.user.profile)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            return redirect('profile')
    else:
        user_form = UserUpdateForm(instance = request.user)
        profile_form = ProfileUpdateForm(instance = request.user.profile)


    context = {
         'u_form':user_form,
         'p_form':profile_form,   
    }
    return render(request, 'profile_update.html', context)

