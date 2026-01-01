from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login ,logout
from django.contrib.auth.decorators import login_required

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)   # <-- THIS creates the session
            return redirect("dashboard")
        else:
            return render(request, "account/login.html", {
                "error": "Invalid username or password"
            })

    return render(request, "account/login.html")

@login_required

def dashboard(request):
    user = request.user
    if user.is_superuser:
        return render(request, "account/dashboard.html")
    elif user.is_staff:
        return render(request, "account/seller_dashboard.html")
    else:
        return render(request, "account/client_dashboard.html")
  

def logout_view(request):
    logout(request)      # destroys session
    return redirect("login")