from django.urls import path
from . import views

app_name = "api"

urlpatterns = [
    path("user/", views.user, name="user_api"),
    path("login/", views.login_api, name="login_api"),
    path("save_gemini_key/", views.save_gemini_key_api, name="save_gemini_key_api"),
    path("generate_caption/", views.generate_caption_api, name="generate_caption_api"),
    path("generate_image/", views.generate_image_api, name="generate_image_api"),
    path("create_post/", views.create_post_api, name="create_post_api"),
    path("logout/", views.logout, name="logout_api"),
]
 