from django.db import models


class Customer(models.Model):
    """
    Représente un client ou prospect.

    Un client peut être un magasin partenaire (B2B) ou un particulier (B2C).
    Les informations stockées ici permettent de suivre les commandes et
    d'améliorer la relation commerciale.
    """

    email = models.EmailField(unique=True)
    first_name = models.CharField("Prénom", max_length=100, blank=True)
    last_name = models.CharField("Nom", max_length=100, blank=True)
    company = models.CharField("Entreprise", max_length=200, blank=True)
    phone = models.CharField("Téléphone", max_length=50, blank=True)
    address = models.CharField("Adresse", max_length=255, blank=True)
    postal_code = models.CharField("Code postal", max_length=5, blank=True)
    client_type = models.CharField(
        "Type de client",
        max_length=20,
        choices=[
            ("B2C", "Particulier"),
            ("B2B", "Professionnel"),
            ("Prospect", "Prospect"),
            ("Other", "Autre"),
        ],
        default="B2C",
    )
    store_type = models.CharField(
        "Type de magasin",
        max_length=50,
        choices=[
            ("Retail", "Petite distribution"),
            ("Specialty", "Magasin spécialisé"),
            ("Franchise", "Franchise"),
            ("Distributor", "Grande distribution"),
            ("Wholesale", "Grossiste"),
            ("Other", "Autre"),
        ],
        default="Retail"
    )
    client_code = models.CharField(
        "Code client", max_length=5, blank=True, unique=True, null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField("Notes", blank=True)

    class Meta:
        verbose_name = "client"
        verbose_name_plural = "clients"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        if self.first_name or self.last_name:
            return f"{self.first_name} {self.last_name}".strip() or self.email
        return self.email