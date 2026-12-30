from .models import Installation
def branding(request):
    return {"brand_name": Installation.objects.filter(pk=1).values_list("name",flat=True).first() or "Sponsor Proof"}
