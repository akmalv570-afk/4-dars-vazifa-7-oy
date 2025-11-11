from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser,Post

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Qoshimcha malumot', {'fields': ('bio',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Qoshimcha malumot', {'fields': ('bio',)}),
    )

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title','author']
      