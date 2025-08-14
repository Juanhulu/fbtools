# Models
# Untuk membuat model yang digunakan dalam aplikasi Django
# File: FBToolsPost/models.py

from django.db import models

# Model untuk menyimpan data pengguna
class UserData(models.Model):
    c_user = models.CharField(max_length=50, unique=True) # ID pengguna Facebook di ambil dari cookie dengan key 'c_user'
    encode_cookie = models.TextField() # String Cookie yang di encode dengan base64
    gemini_key = models.CharField(max_length=255, unique=True, null=True, blank=True) # Kunci Gemini yang digunakan untuk mengakses layanan Gemini

    def __str__(self):
        return self.c_user # Mengembalikan ID pengguna sebagai representasi string dari model