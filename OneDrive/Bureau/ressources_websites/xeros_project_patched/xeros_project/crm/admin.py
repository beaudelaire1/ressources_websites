from django.contrib import admin
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    """Configuration de l'interface d'administration pour les clients."""

    list_display = ("client_code", "company", "store_type", "postal_code", "last_name")
    list_filter = ("company",)
    search_fields = ("client_code", "company", "first_name", "last_name", "store_type")
    ordering = ("-created_at", "client_code", "store_type", "postal_code")