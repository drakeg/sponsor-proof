from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User, Group
from django.contrib.sessions.models import Session
from .models import Installation, AuditEvent

class OwnerOnly:
    def has_module_permission(self, request): return request.user.is_superuser
    def has_view_permission(self, request, obj=None): return request.user.is_superuser
    def has_add_permission(self, request): return request.user.is_superuser
    def has_change_permission(self, request, obj=None): return request.user.is_superuser
    def has_delete_permission(self, request, obj=None): return request.user.is_superuser

@admin.register(Installation)
class InstallationAdmin(admin.ModelAdmin):
    fields = ("name",)
    def has_add_permission(self, request): return False
    def has_delete_permission(self, request, obj=None): return False
    def save_model(self, request, obj, form, change):
        super().save_model(request,obj,form,change)
        AuditEvent.objects.create(actor=request.user.username,action="Updated branding")

admin.site.unregister(User)
admin.site.unregister(Group)
@admin.register(User)
class Accounts(OwnerOnly, UserAdmin):
    actions = ["revoke_sessions"]
    @admin.action(description="Revoke selected accounts' sessions")
    def revoke_sessions(self, request, queryset):
        ids = {str(pk) for pk in queryset.values_list("pk",flat=True)}
        for session in Session.objects.iterator():
            if session.get_decoded().get("_auth_user_id") in ids:
                session.delete()
        AuditEvent.objects.create(actor=request.user.username,action="Revoked account sessions")

@admin.register(Group)
class Roles(OwnerOnly, admin.ModelAdmin):
    filter_horizontal = ("permissions",)

@admin.register(AuditEvent)
class AuditAdmin(OwnerOnly, admin.ModelAdmin):
    list_display = ("created","actor","action")
    def has_add_permission(self, request): return False
    def has_change_permission(self, request, obj=None): return False
    def has_delete_permission(self, request, obj=None): return False

admin.site.site_header = "Sponsor Proof administration"
