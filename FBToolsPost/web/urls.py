from django.urls import path
from . import views

app_name = "web"

# URL patterns untuk aplikasi web
# Ini mendefinisikan rute URL yang akan digunakan dalam aplikasi web
urlpatterns = [
    path("", views.index, name="index"),
    path("login/", views.facebook_login, name="login")
]