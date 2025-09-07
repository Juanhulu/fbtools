# Service
# Untuk penempatan layanan yang digunakan dalam aplikasi Django yang memungkinkan untuk di panggil dari berbagai tempat


import re, random
import requests as http
from base64 import b64decode, b64encode
from .models import UserData
from django.db import IntegrityError
from bs4 import BeautifulSoup as bs
import json
from time import strftime, sleep
from django.http import JsonResponse
import yt_dlp, urllib

windowsua = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36'
headers_get  = lambda i=windowsua : {'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7','Accept-Encoding':'gzip, deflate','Accept-Language':'en-US,en;q=0.9','Cache-Control':'max-age=0','Pragma':'akamai-x-cache-on, akamai-x-cache-remote-on, akamai-x-check-cacheable, akamai-x-get-cache-key, akamai-x-get-extracted-values, akamai-x-get-ssl-client-session-id, akamai-x-get-true-cache-key, akamai-x-serial-no, akamai-x-get-request-id,akamai-x-get-nonces,akamai-x-get-client-ip,akamai-x-feo-trace','Sec-Ch-Prefers-Color-Scheme':'light','Sec-Ch-Ua':'','Sec-Ch-Ua-Full-Version-List':'','Sec-Ch-Ua-Mobile':'?0','Sec-Ch-Ua-Platform':'','Sec-Ch-Ua-Platform-Version':'','Sec-Fetch-Dest':'document','Sec-Fetch-Mode':'navigate','Sec-Fetch-Site':'same-origin','Sec-Fetch-User':'?1','Upgrade-Insecure-Requests':'1','User-Agent':i,'Viewport-Width':'924'}
headers_post = lambda i=windowsua : {'Accept':'*/*','Accept-Encoding':'gzip, deflate','Accept-Language':'en-US,en;q=0.9','Content-Type':'application/x-www-form-urlencoded','Origin':'https://www.facebook.com','Sec-Ch-Prefers-Color-Scheme':'dark','Sec-Ch-Ua':'','Sec-Ch-Ua-Full-Version-List':'','Sec-Ch-Ua-Mobile':'?0','Sec-Ch-Ua-Model':'','Sec-Ch-Ua-Platform':'','Sec-Ch-Ua-Platform-Version':'','Sec-Fetch-Dest':'empty','Sec-Fetch-Mode':'cors','Sec-Fetch-Site':'same-origin','User-Agent':i}
ms = lambda data, status=True: JsonResponse({"success" if status else "error": data})
prompt_caption_for_image = "Berikan keterangan untuk gambar ini yang sesuai untuk postingan Facebook dengan kurang dari 300 karakter. Jangan menambahkan apa pun di luar keterangan. Jika memungkinkan, batasi keterangan lebih dari 100 karakter, dan batasi di bawah 300 karakter. Kuncinya adalah batasi keterangan dalam 300 karakter, dan pertahankan teks aslinya. Berikan teksnya secara langsung. ingat, cukup 1 caption dan jangan ada yang lain selain satu caption tersebut"
prompt_caption_only = "Berikan keterangan acak yang sesuai untuk postingan Facebook dengan kurang dari 300 karakter. Jangan menambahkan apa pun di luar keterangan. Jika memungkinkan, batasi keterangan hingga lebih dari 100 karakter, dan usahakan di bawah 300. Kuncinya adalah membatasi keterangan hingga 300 karakter dan tetap mempertahankan teks aslinya. Berikan keterangan langsung. Jangan sertakan apa pun selain keterangan, termasuk pengantar atau teks apa pun yang tidak terkait dengan keterangan. ingat, cukup 1 caption dan jangan ada yang lain selain satu caption tersebut, dan kalau bisa juga tambahkan hastag, seperti #fyp #sukses, dll secukupnya saja."
prompt_image_generate = "Buatkan sebuah gambar berkualitas tinggi yang cocok untuk postingan Facebook dengan tema menarik, unik, dan penuh makna. Gambar harus menampilkan objek utama yang jelas (misalnya manusia, hewan, makanan, motivasi, atau benda tertentu pokoknya yang menarik) dengan komposisi yang rapi dan warna harmonis. Hindari gambar kabur, acak, atau abstrak tanpa arti. Pastikan gambar dapat menyampaikan pesan atau cerita yang dapat dimengerti penonton, dan sebisa mungkin topik dari gambar jangan yang sederhana kayak matahari terbenam, tapi pastikan topik gambar itu terlihat baru atau wow."


preset_post = [
    "106018623298955", "221828835275596",
    "146487026137131", "228164237768720",
    "762009070855346", "643122496026756",
    "197865920864520", "433967226963128",
    "172497526576609", "558836317844129",
    "100114277230063", "148862695775447",
    "931584293685988", "217761075370932",
    "145893972683590", "161409924510923",
    "143093446467972", "396343990807392",
    "1941912679424590", "154977255088164",
    "301029513638534", "301029513638534",
    "238863426886624", "688479024672716",
    "218067308976029", "127541261450947",
    "862667370603267", "174496469882866",
    "1271157196337260", "168373304017982",
    "206513879997925", "338976169966519",
    "175493843120364", "548109108916650",
    "458988134561491", "606643333067842",
    "263789377694911", "552118025129095",
    "901751159967576", "323371698179784",
    "217321755510854", "134273813910336",
    "518596398537417", "621731364695726"
]

def read_base64_image(base64_string):
    if not base64_string:
        return None
    if base64_string.startswith("data:image"):
        base64_string = base64_string.split(",")[1]
    return b64decode(base64_string)

def filter_page(cookie):
    if not cookie:
        return None
    cookie = cookie if cookie.endswith(';') else cookie + ';'
    page_id = i_user(cookie)
    if page_id:
        cookie = cookie.replace(f"i_user={page_id};", "")
    return cookie

def c_user(cookie):
    if not cookie:
        return None
    cookie = cookie if cookie.endswith(';') else cookie + ';'
    match = re.search(r'c_user=(.*?);', str(cookie))
    if not match:
        return None
    return match.group(1).strip()

def i_user(cookie):
    if not cookie:
        return None
    cookie = cookie if cookie.endswith(';') else cookie + ';'
    match = re.search(r'i_user=(.*?);', str(cookie))
    if not match:
        return None
    return match.group(1).strip()

def facebook_cek_login(cookie):
    cookie = filter_page(cookie)
    if not cookie:
        return False
    try:
        user_data = account_data(cookie)
        username = user_data.get("username")
        userid = user_data.get("userid")
        print([username, userid])
        if None in [username, userid]:
            return False
        return True
    except:
        return False

def gemini_generate_caption(gemini_key, image_base64=None, prompt=None):
    if not gemini_key:
        return False, "Gemini API Key tidak ditemukan"
    if not prompt:
        prompt = prompt_caption_for_image if image_base64 else prompt_caption_only
    data = {
        "contents": [{
            "parts": [
                {"text": prompt}
            ] 
        }]
    }
    if image_base64:
        image = b64encode(read_base64_image(image_base64)).decode("utf-8")
        data["contents"][0]["parts"].append({"inline_data": {"mime_type": "image/png", "data": image}})
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={gemini_key}"
    response = http.post(url, json=data)
    if response.status_code == 200:
        return True, response.json()["candidates"][0]["content"]["parts"][0]["text"]
    else:
        return False, f"Error: {response.json()}"

def gemini_generate_image(gemini_key, prompt=prompt_image_generate):
    if not gemini_key:
        return False, "Gemini API Key tidak ditemukan"
    if not prompt:
        prompt = prompt_image_generate
    data = {
        "contents": [
            {"parts": [{"text": prompt}]},
        ],
        "generationConfig": {
            "responseModalities": ["TEXT", "IMAGE"]
        }
    }

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-preview-image-generation:generateContent?key={gemini_key}"
    response = http.post(url, json=data)

    if response.status_code != 200:
        return False, f"Error: {response.text}"

    try:
        result = response.json()
        parts = result.get("candidates", [])[0].get("content", {}).get("parts", [])

        img_b64 = None
        for part in parts:
            inline_data = part.get("inlineData")
            if inline_data and "data" in inline_data:
                img_b64 = inline_data["data"]
                break  # Ambil gambar pertama yang ditemukan

        if img_b64:
            return True, f"data:image/png;base64,{img_b64}"
        else:
            return False, "Gambar tidak ditemukan dalam respons"

    except (KeyError, IndexError, AttributeError) as e:
        return False, f"Kesalahan parsing respons: {e}"

def upload_image(image, data, cookie):
    new_data = data.copy()
    new_data.update({
        'source': '8',
        'profile_id': data['__user'],
        'waterfallxapp': 'comet',
        'farr': image
    })

    response = http.post(
        'https://upload.facebook.com/ajax/react_composer/attachments/photo/upload',
        data=new_data,
        files=image,
        cookies={'cookie': cookie},
        allow_redirects=True
    ).text

    match = re.search(r'"photoID":"(.*?)"', response)
    if match:
        return match.group(1)
    return None

def get_data(cookie, url="https://www.facebook.com/profile.php"):
    patterns = {
        'actorID': r'"actorID":"(\d+)"',
        'haste_session': r'"haste_session":"(.*?)"',
        'connectionClass': r'"connectionClass":"(\w+)"',
        '__spin_r': r'"__spin_r":(\d+)',
        '__spin_b': r'"__spin_b":"(.*?)"',
        '__spin_t': r'"__spin_t":(\d+)',
        'hsi': r'"hsi":"(.*?)"',
        'fb_dtsg': r'"DTSGInitialData",\[\],{"token":"([^"]+)"}',
        'jazoest': r'jazoest=(\d+)',
        'lsd': r'"LSD",\[\],{"token":"([^"]+)"}',
        'sessionID': r'"sessionID":"(.*?)"'
    }
    data = {
        'dpr': '1.5',
        '__comet_req': '15',
        '__a': str(random.randint(1, 5))
    }
    try:
        response = http.get(url, headers=headers_get(), 
                          allow_redirects=True, timeout=(10, 15), 
                          cookies={"cookie": cookie})
        req = bs(response.content, 'html.parser')
        req_str = str(req)
    except:return {}, ""
    for key, pattern in patterns.items():
        try:
            match = re.search(pattern, req_str)
            if match:data[key if key != 'actorID' else 'av'] = match.group(1)
        except:data[key if key != 'actorID' else 'av'] = None
    data['__user'] = data.get('av')
    data['sessionID'] = data.get('sessionID')
    return data, req_str
    
def account_data(cookie=None, userid=None):
    cookie = filter_page(cookie)
    returned_data = {}
    with http.Session() as r:
        if cookie:r.cookies.update({"cookie": cookie})
    url = "https://www.facebook.com/profile.php" if not userid else "https://www.facebook.com/profile.php?id={}".format(userid)
    try:response = bs(r.get(url, allow_redirects=True, timeout=(10, 20)).content,'html.parser')
    except:response = None
    try:user_id = re.search('"actorID":"(.*?)"',str(response)).group(1)
    except:user_id = None
    try:username = re.search('"NAME":"(.*?)"',str(response)).group(1)
    except:username = None
    try:url_pic = re.findall(r'xlink:href="https://scontent.fkno6-1.fna.fbcdn.net/(.*?)"', str(response))[1]
    except:url_pic = None
    new_cookie = ";".join([ "%s=%s" % (key, value) for key, value in r.cookies.get_dict().items() ])
    
    returned_data["username"] = username
    returned_data["userid"] = user_id
    returned_data["picture"] = url_pic
    returned_data["newcookie"] = new_cookie.replace('cookie=','')
    return returned_data

def create_post(data, cookie, text, path_image):
    try:
        with http.Session() as r:
            r.cookies.update({"cookie": cookie})
            sessionID = data.get("sessionID")
            if not sessionID:
                return False, "Gagal mendapatkan session ID, silakan coba lagi."
            if not path_image:
                post_image = []
            else:
                data_image = {'file':('image.png', read_base64_image(path_image))}
                post_id = upload_image(data_image, data, cookie)
                post_image = [{"photo":{"id": post_id}}]
            variable = {
                "input":{
                    "composer_entry_point":"inline_composer",
                    "composer_source_surface":"newsfeed",
                    "composer_type":"feed",
                    "idempotence_token":f"{sessionID}_FEED",
                    "source":"WWW","audience":{
                        "privacy":{
                            "allow":[],"base_state":"EVERYONE","deny":[],
                            "tag_expansion_state":"UNSPECIFIED"
                        }
                    },
                    "message":{"ranges":[],"text": text},"inline_activities":[],
                    "text_format_preset_id": "0" if path_image else random.choice(preset_post),
                    "publishing_flow":{
                        "supported_flows":["ASYNC_SILENT","ASYNC_NOTIF","FALLBACK"]
                    },
                    "attachments": post_image,
                    "logging":{"composer_session_id":f"{sessionID}"},
                    "navigation_data":{"attribution_id_v2":"CometHomeRoot.react,comet.home,via_cold_start,1754753134984,424253,4748854339,,"},
                    "tracking":[None],
                    "event_share_metadata":{"surface":"newsfeed"},"actor_id":data["__user"],
                    "client_mutation_id":"3"},
                    "feedLocation":"NEWSFEED","feedbackSource":1,
                    "focusCommentID":None,"gridMediaWidth":None,"groupID":None,"scale":1,
                    "privacySelectorRenderLocation":"COMET_STREAM",
                    "checkPhotosToReelsUpsellEligibility":True,
                    "renderLocation":"homepage_stream",
                    "useDefaultActor":False,
                    "inviteShortLinkKey":None,"isFeed":True,
                    "isFundraiser":False,"isFunFactPost":False,
                    "isGroup":False,"isEvent":False,"isTimeline":False,
                    "isSocialLearning":False,"isPageNewsFeed":False,
                    "isProfileReviews":False,"isWorkSharedDraft":False,
                    "hashtag":None,"canUserManageOffers":False,
                    "__relay_internal__pv__CometUFIShareActionMigrationrelayprovider":True,
                    "__relay_internal__pv__GHLShouldChangeSponsoredDataFieldNamerelayprovider":False,
                    "__relay_internal__pv__GHLShouldChangeAdIdFieldNamerelayprovider":False,
                    "__relay_internal__pv__IncludeCommentWithAttachmentrelayprovider":True,
                    "__relay_internal__pv__CometUFIReactionsEnableShortNamerelayprovider":False,
                    "__relay_internal__pv__CometImmersivePhotoCanUserDisable3DMotionrelayprovider":False,
                    "__relay_internal__pv__IsWorkUserrelayprovider":False,
                    "__relay_internal__pv__IsMergQAPollsrelayprovider":False,
                    "__relay_internal__pv__FBReelsMediaFooter_comet_enable_reels_ads_gkrelayprovider":False,
                    "__relay_internal__pv__StoriesArmadilloReplyEnabledrelayprovider":False,
                    "__relay_internal__pv__EventCometCardImage_prefetchEventImagerelayprovider":True,
                    "__relay_internal__pv__GHLShouldChangeSponsoredAuctionDistanceFieldNamerelayprovider":False}
            data.update({
                "__crn": "comet.fbweb.CometHomeRoute",
                "server_timestamps": True,
                'fb_api_caller_class': 'RelayModern',
                'fb_api_req_friendly_name': 'ComposerStoryCreateMutation',
                'variables': json.dumps(variable),
                'doc_id': '24752350781035639',
                'fb_api_analytics_tags': '["qpl_active_flow_ids=431626709"]'
            })
            response = r.post('https://www.facebook.com/api/graphql', data=data, headers=headers_post())
            if '"story_create"' in response.text:
                time_post = strftime('%T')
                post_id = response.json()["data"]["story_create"]["post_id"]
                return True, f"Berhasil membuat postingan pada {time_post} dengan ID: {post_id}"
            else:
                return False, "Gagal membuat postingan, silakan coba lagi."
    except KeyboardInterrupt:
        False, "Pengguna membatalkan proses."
    except http.exceptions.ConnectionError:
        return False, "Koneksi terputus, silakan periksa koneksi internet Anda."

def login_cookie(cookie):
    userid = c_user(cookie)
    if not userid:
        return False, "Cookie tidak valid"
    
    encoded_cookie = b64encode(cookie.encode()).decode()
    try:
        user, created = UserData.objects.get_or_create(c_user=userid)
        user.encode_cookie = encoded_cookie
        user.save()
        return True, "Login berhasil"
    except IntegrityError as e:
        return False, f"error: {str(e)}"

def add_gemini_key(c_user, gemini_key):
    if not c_user or not gemini_key:
        return False, "c_user atau gemini_key tidak boleh kosong"
    
    try:
        user = UserData.objects.get(c_user=c_user)
        user.gemini_key = gemini_key
        user.save()
        return True, "Gemini API Key berhasil ditambahkan/diupdate"
    except UserData.DoesNotExist:
        return False, "Pengguna tidak ditemukan"

def get_gemini_key(c_user):
    if not c_user:
        return ""
    try:
        user = UserData.objects.get(c_user=c_user)
        return user.gemini_key or ""
    except UserData.DoesNotExist:
        return ""

def get_video_info(url):
    """
    Ambil informasi video dan daftar kualitas MP4 yang didukung tanpa duplikat
    
    Parameters:
    url (str): URL video (YouTube, TikTok, Instagram, dll)
    
    Returns:
    dict: Informasi video dan list format yang tersedia
    """
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            result = {
                'title': info.get('title', 'Unknown'),
                'duration': info.get('duration', 0),
                'uploader': info.get('uploader', 'Unknown'),
                'view_count': info.get('view_count', 0),
                'thumbnail': info.get('thumbnail', ''),
                'webpage_url': info.get('webpage_url', ''),
                'extractor': info.get('extractor_key', 'Unknown'),
                'list_format': []
            }
            best_formats = {}
            for fmt in info.get('formats', []):
                if (fmt.get('height') and 
                    fmt.get('url') and 
                    fmt.get('ext') == 'mp4' and 
                    fmt.get('protocol') in ['https', 'http']):
                    
                    resolution = f"{fmt['height']}p"
                    filesize = fmt.get('filesize', 0) or 0  # Handle None values
                    if (resolution not in best_formats or 
                        filesize > (best_formats[resolution]['filesize'] or 0)):
                        
                        best_formats[resolution] = {
                            'format': resolution,
                            'url': fmt['url'],
                            'ext': fmt.get('ext', ''),
                            'filesize': filesize,
                            'vcodec': fmt.get('vcodec', ''),
                            'acodec': fmt.get('acodec', ''),
                            'format_id': fmt.get('format_id', ''),
                            'format_note': fmt.get('format_note', '')
                        }
            result['list_format'] = list(best_formats.values())
            try:
                result['list_format'].sort(
                    key=lambda x: int(x['format'].replace('p', '')), 
                    reverse=True
                )
            except:
                pass
            return result
    except Exception as e:
        print(f"Error extracting video info: {e}")
        return None


def get_simple_mp4_list(url):
    """
    Ambil daftar sederhana format MP4 yang tersedia
    
    Parameters:
    url (str): URL video
    
    Returns:
    list: Daftar format MP4 [{'format': '720p', 'url': '...'}, ...]
    """
    info = get_video_info(url)
    if not info:
        return []
    simple_list = {
        'title': info['title'],
        'thumbnail': info['thumbnail'],
        "available_formats": []
    }
    for fmt in info['list_format']:
        simple_list["available_formats"].append({
            'format': fmt['format'],
            'url': fmt['url']
        })
    
    return simple_list

def get_token_eaab(cookie) -> str | None:
    """
    Mengambil token dari halaman Ads Manager.

    Returns:
        str | None: Mengembalikan token jika ditemukan, jika tidak None.
    """
    with http.Session() as r:
        r.cookies.update({"cookie": cookie})
        r.headers.update(
            {
                "Accept-Encoding": "gzip, deflate",
                "Accept-Language": "id",
                "Connection": "keep-alive",
                "Host": "adsmanager.facebook.com",
                "sec-ch-ua-mobile": "?0",
                "Accept": "*/*",
                "Sec-Fetch-Dest": "empty",
                "Sec-Fetch-Mode": "cors",
                "Sec-Fetch-Site": "none",
                "Sec-Fetch-Storage-Access": "active",
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
            }
        )
    try:
        response = r.get(
            "https://adsmanager.facebook.com/adsmanager/manage/campaigns",
            allow_redirects=True,
            timeout=30
        )
        response.raise_for_status()
    except http.RequestException as e:
        print(e)
        return None
    token_match = re.search(r'window\.__accessToken="(EAAB\w+)"', response.text)
    if token_match:
        return token_match.group(1)
    else:
        return None

def post_video_to_facebook(cookie, access_token, video_url, caption="", schedule_time=None, reels=True):
    with http.Session() as r:
        r.cookies.update({"cookie": cookie})
    """
    Posting video ke akun Facebook pribadi dari URL video
    
    Parameters:
    access_token (str): Facebook Access Token
    video_url (str): URL langsung ke video (harus format MP4)
    caption (str): Keterangan untuk postingan
    schedule_time (int): Timestamp Unix untuk penjadwalan (opsional)
    
    Returns:
    dict: Response dari Facebook API
    """
    endpoint = f"https://graph.facebook.com/v13.0/me/{'videos' if not reels else 'video_reels'}"
    params = {
        "access_token": access_token,
        "file_url": video_url, 
        "description": caption,
        "privacy": json.dumps({"value": "EVERYONE"})
    }
    # source = {
    #     "source": urllib.request.urlopen(video_url).read()
    # }
    if schedule_time:
        params['published'] = 'true'
        params['scheduled_publish_time'] = schedule_time
    
    try:
        response = r.post(endpoint, params=params)
        result = response.json()
        print(result)
        
        if 'id' in result:
            return True, {"post_id": result["id"], "message": f"Video berhasil di posting. Id postingan: {result['id']}"}
        else:
            error_msg = result.get('error', {}).get('message', 'Unknown error')
            return False, {"message": error_msg}
    except Exception as e:
        return False, {"message": str(e)}