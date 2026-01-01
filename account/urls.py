from django.urls import path
from django.shortcuts import redirect
from . import views
urlpatterns =[
    path("", lambda request: redirect("login")),
    path("login/", views.login_view,name="login"),
    path("dasboard/", views.dashboard,name="dashboard"),
    path("logout/", views.logout_view, name="logout"), 
]