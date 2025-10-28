from django.conf import settings

def brand(request):
    return {
        "COMPANY_NAME": getattr(settings, "COMPANY_NAME", "YourBrand"),
        "COMPANY_TAGLINE": getattr(settings, "COMPANY_TAGLINE", ""),
        "BRAND": getattr(settings, "BRAND", {}),
    }
