from django.urls import path
from . import views

app_name = "orders"

urlpatterns = [
    path("checkout/", views.checkout, name="checkout"),
    # Route existante de succès de commande. Le nom «success» est conservé pour
    # compatibilité avec les implémentations existantes.
    path("success/<str:order_number>/", views.checkout_success, name="success"),
    # Alias plus explicite pointant vers la même vue, utilisant un chemin distinct.
    # Cela évite une double définition sur la même URL tout en offrant un nom
    # alternatif ``checkout_success`` pour les reverse() et tests qui l'utilisent.
    path("checkout/success/<str:order_number>/", views.checkout_success, name="checkout_success"),
]