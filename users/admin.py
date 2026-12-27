from django.contrib import admin

from users.models import CustomUser


@admin.register(CustomUser)
class CustomUsersAdmin(admin.ModelAdmin):
    list_display = ("id","email", "number", "city", "photo")
    list_filter = ("id","email", "number", "city")

