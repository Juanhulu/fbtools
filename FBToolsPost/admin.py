from django.contrib import admin
from .models import UserData # Import model yang telah dibuat di .models.py

# Register model UserData ke admin Django untuk bisa di kelola melalui antarmuka admin
@admin.register(UserData)
class UserDataAdmin(admin.ModelAdmin):
    list_display = ('c_user', 'encode_cookie', 'gemini_key')  # kolom yang mau ditampilkan
    search_fields = ('c_user',) # bisa search di admin
