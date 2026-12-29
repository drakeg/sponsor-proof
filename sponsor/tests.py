from django.test import TestCase
from django.contrib.auth.models import User
from .models import Installation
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
