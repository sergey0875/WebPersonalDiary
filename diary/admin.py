from django.contrib import admin

from diary.models import Entry, Category


@admin.register(Entry)
class EntryAdmin(admin.ModelAdmin):
    list_display= ("id","title", "content", "mood","category",  "entry_date", "is_public", "created_at", "updated_at")




@admin.register(Category)
class EntryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "color")