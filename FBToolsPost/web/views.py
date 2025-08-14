from django.shortcuts import render, redirect
from FBToolsPost.services import (
    account_data, facebook_cek_login, get_gemini_key
)

# Views
# Untuk menangani permintaan HTTP dan mengembalikan respons yang sesuai
def index(request):
    cookie = request.session.get("cookie")
    data = account_data(cookie=cookie)
    username = data.get("username")
    userid = data.get("userid")

    if not all([username, userid]):
        return redirect("web:login")

    gemini_key = get_gemini_key(c_user=userid)

    return render(request, 'index.html', {
        "username": username,
        "userid": userid,
        "gemini_key": gemini_key
    })

def facebook_login(request):
    if facebook_cek_login(request.session.get("cookie")):
        return redirect("web:index")
    return render(request, "login.html")
