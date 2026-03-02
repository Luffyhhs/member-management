"""
Admin configuration for Member model.
"""
from django.contrib import admin
from .models import Member


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ["first_name", "last_name", "insurance_id", "date_of_birth", "status"]
    list_filter = ["status"]
    search_fields = ["first_name", "last_name", "insurance_id"]
