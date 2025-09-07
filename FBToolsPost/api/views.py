from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from base64 import b64decode, b64encode
from FBToolsPost.services import (
    facebook_cek_login, login_cookie, c_user, add_gemini_key, gemini_generate_caption, gemini_generate_image, get_gemini_key,
    create_post, get_data, get_simple_mp4_list, get_token_eaab, post_video_to_facebook, json, ms, re
)

# Create your API here.
@csrf_exempt
def user(request):
    return ms({"name": "Juan Hulu", "id": "1234567890"})

@csrf_exempt
def login_api(request):
    if facebook_cek_login(request.session.get("cookie")):
        return ms({"message": "Anda sudah login", "cookie": request.session.get("cookie")})
    raw = request.body.decode()
    data = json.loads(b64decode(raw))
    if not data:
        return ms({"message": "Data tidak ditemukan"}, False)
    cookie = data.get("cookie")
    if not cookie:
        return ms({"message": "Cookie tidak ditemukan didalam data"}, False)
    if not "c_user" in cookie:
        return ms({"message": "Cookie tidak valid"}, False)
    if facebook_cek_login(cookie):
        status, msg = login_cookie(cookie)
        if status:
            request.session["cookie"] = cookie

        return ms({"message": msg, "cookie": cookie}, status)
    return ms({"message": "Login gagal"}, False)

@csrf_exempt
def save_gemini_key_api(request):
    try:
        raw = request.body.decode()
        if not raw:
            return ms({"message": "Tidak ada data yang terkirim"}, False)
        data = json.loads(b64decode(raw))
        if not data:
            return ms({"message": "Tampaknya data kosong"}, False)
        gemini_key = data.get("gemini_key")
        if not gemini_key:
            return ms({"message": "Gemini key tidak ditemukan"}, False)
        cookie = request.session.get("cookie")
        if not cookie:
            return ms({"message": "Cookie tidak ditemukan didalam data"}, False)
        cuser = c_user(cookie)
        if not cuser:
            return ms({"message": "Cookie tidak valid"}, False)
        status, msg = add_gemini_key(cuser, gemini_key)
        return ms({"message": msg}, status)
    except Exception as e:
        return ms({"message": str(e)}, False)

@csrf_exempt
def generate_caption_api(request):
    try:
        raw = request.body.decode()
        if not raw:
            return ms({"message": "Tidak ada data yang terkirim"}, False)
        data = json.loads(b64decode(raw))
        if type(data) is not dict:
            data = json.loads(data)
        base64_image = data.get("image", None)
        status, message = gemini_generate_caption(
            gemini_key=get_gemini_key(c_user(request.session.get("cookie"))),
            image_base64=base64_image
        )
        return ms({"text" if status else "message": message}, status)
    except Exception as e:
        return ms({"message": str(e)}, False)

@csrf_exempt
def generate_image_api(request):
    try:
        raw = request.body.decode()
        if not raw:
            return ms({"message": "Tidak ada data yang terkirim"}, False)
        data = json.loads(b64decode(raw))
        if not data:
            return ms({"message": "Data tidak ditemukan"}, False)
        caption = data.get("prompt", None)
        status, message = gemini_generate_image(
            gemini_key=get_gemini_key(c_user(request.session.get("cookie"))),
            prompt=caption
        )
        return ms({"image" if status else "message": message}, status)
    except Exception as e:
        return ms({"message": str(e)}, False)

@csrf_exempt
def create_post_api(request):
    try:
        raw = request.body.decode()
        if not raw:
            return ms({"message": "Tidak ada data yang terkirim"}, False)
        data = json.loads(b64decode(raw))
        if not data:
            return ms({"message": "Data tidak ditemukan"}, False)
        text = data.get("text")
        base64_image = data.get("image", None)
        user_data = data.get("user_data")
        if not text:
            return ms({"message": "Text tidak ditemukan"}, False)
        status, message = create_post(
            user_data, request.session.get("cookie"), text, base64_image
        )
        return ms({"message": message, "text": text}, status)
    except Exception as e:
        return ms({"message": str(e)}, False)

@csrf_exempt
def post_video_api(request):
    try:
        cookie = request.session.get("cookie")
        if not cookie:
            return ms({"message": "Tidak ada cookie yang ditemukan"}, False)
        raw = request.body.decode()
        if not raw:
            return ms({"message": "Tidak ada data yang terkirim"}, False)
        data = json.loads(b64decode(raw))
        if not data:
            return ms({"message": "Data tidak ditemukan"}, False)
        text = data.get("text")
        token = data.get("token")
        video = data.get("video", None)
        post_type = data.get("type", "reel")
        if not text:
            return ms({"message": "Text tidak ditemukan"}, False)
        status, result = post_video_to_facebook(
            cookie, token, video, text, reels=True if post_type == "reel" else False
        )
        return ms(result, status)
    except Exception as e:
        return ms({"message": str(e)}, False)

@csrf_exempt
def get_data_api(request):
    try:
        cookie = request.session.get("cookie")
        if not cookie:
            return ms({"message": "Tidak ada cookie yang ditemukan"}, False)
        data, response = get_data(cookie)
        if not response:
            return ms({"message": "Tidak ada response dari facebook"})
        return ms(data)
    except Exception as e:
        return ms({"message": str(e)}, False)

@csrf_exempt
def fetch_video_info_api(request):
    try:
        raw = request.body.decode()
        if not raw:
            return ms({"message": "Tidak ada data yang terkirim"}, False)
        data = json.loads(b64decode(raw))
        if not data:
            return ms({"message": "Data tidak ditemukan"}, False)
        cookie = request.session.get("cookie")
        if not cookie:
            return ms({"message": "Tidak ada cookie yang ditemukan"}, False)
        url = data.get("url")
        if not url:
            return ms({"message": "Silahkan sertakan url video"}, False)
        data = get_simple_mp4_list(url)
        if not data:
            return ms({"message": "Tidak ada data"})
        return ms({"info": data})
    except Exception as e:
        return ms({"message": str(e)}, False)

@csrf_exempt
def get_token_api(request):
    try:
        cookie = request.session.get("cookie")
        if not cookie:
            return ms({"message": "Tidak ada cookie yang ditemukan"}, False)
        token = get_token_eaab(cookie)
        if not token:
            return ms({"message": "Tidak ada token yang ditemukan"}, False)
        return ms({"message": "Berhasil mengambil token", "token": token})
    except Exception as e:
        return ms({"message": str(e)}, False)

@csrf_exempt
def logout(request):
    try:
        cookie = request.session.get("cookie")
        if not cookie:
            return ms({"message": "Tidak ada cookie yang ditemukan"}, False)
        request.session.flush()
        return ms({"message": "Anda telah berhasil logout"}, True)
    except Exception as e:
        return ms({"message": str(e)}, False)