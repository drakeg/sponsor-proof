from django.test import TestCase, override_settings
from django.contrib.auth.models import User
from .models import Installation
@override_settings(TRUSTED_SETUP=True)
class SetupTests(TestCase):
    def test_bootstrap_and_login(self):
        self.assertRedirects(self.client.get("/"),"/setup/")
        self.assertRedirects(self.client.post("/setup/",{"username":"owner","password1":"Example-Strong-789!","password2":"Example-Strong-789!"}),"/")
        self.assertTrue(User.objects.get(username="owner").is_superuser)
        self.assertTrue(Installation.objects.get(pk=1).claimed)
        self.assertRedirects(self.client.get("/setup/"),"/login/")
        self.client.post("/logout/")
        self.assertRedirects(self.client.get("/"),"/login/")
        self.assertTrue(self.client.login(username="owner",password="Example-Strong-789!"))
    def test_permission(self):
        User.objects.create_user("viewer",password="Example-Strong-789!")
        self.client.login(username="viewer",password="Example-Strong-789!")
        self.assertEqual(self.client.get("/admin/").status_code,302)
    def test_public_setup_denied(self):
        with self.settings(TRUSTED_SETUP=False):
            self.assertEqual(self.client.get("/setup/").status_code,403)
    def test_delegate_cannot_escalate(self):
        user=User.objects.create_user("delegate",password="Example-Strong-789!",is_staff=True)
        self.client.force_login(user)
        self.assertEqual(self.client.get("/admin/auth/user/").status_code,403)
    def test_existing_account_blocks_setup(self):
        User.objects.create_user("existing")
        self.assertRedirects(self.client.get("/setup/"),"/login/")
    def test_branding_and_session_revocation(self):
        from django.contrib.auth.models import Permission
        from django.contrib.sessions.models import Session
        owner=User.objects.create_superuser("owner",password="Example-Strong-789!")
        delegate=User.objects.create_user("delegate",password="Example-Strong-789!",is_staff=True)
        delegate.user_permissions.add(Permission.objects.get(codename="change_installation"),Permission.objects.get(codename="view_installation"))
        Installation.objects.create(pk=1,claimed=True)
        self.client.force_login(delegate)
        self.assertEqual(self.client.post("/admin/sponsor/installation/1/change/",{"name":"Customer Studio","_save":"Save"}).status_code,302)
        self.assertContains(self.client.get("/"),"Customer Studio")
        self.assertContains(self.client.get("/admin/"),"Customer Studio")
        key=self.client.session.session_key
        from django.test import Client
        admin_client=Client()
        admin_client.force_login(owner)
        response=admin_client.post("/admin/auth/user/",{"action":"revoke_sessions","_selected_action":[delegate.pk],"index":"0"})
        self.assertEqual(response.status_code,302)
        self.assertFalse(Session.objects.filter(session_key=key).exists())
        self.assertRedirects(self.client.get("/"),"/login/")
    def test_claimed_without_users_blocks_setup(self):
        Installation.objects.create(pk=1,claimed=True)
        self.assertRedirects(self.client.get("/setup/"),"/login/")
    def test_invalid_password_does_not_claim(self):
        response=self.client.post("/setup/",{"username":"owner","password1":"123","password2":"123"})
        self.assertEqual(response.status_code,200)
        self.assertFalse(User.objects.exists())
        self.assertFalse(Installation.objects.filter(claimed=True).exists())
