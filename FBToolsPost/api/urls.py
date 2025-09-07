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
    path("post_video/", views.post_video_api, name="post_video_api"),
    path("get_data/", views.get_data_api, name="get_data_api"),
    path("fetch_video_info/", views.fetch_video_info_api, name="fetch_video_info_api"),
    path("get_token/", views.get_token_api, name="get_token_api"),
    path("logout/", views.logout, name="logout_api"),
]
