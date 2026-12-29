from django.contrib import admin
from .models import Installation
@admin.register(Installation)
class InstallationAdmin(admin.ModelAdmin):
    fields = ("name",)
    def has_add_permission(self, request): return False
    def has_delete_permission(self, request, obj=None): return False
admin.site.site_header = "Sponsor Proof administration"
