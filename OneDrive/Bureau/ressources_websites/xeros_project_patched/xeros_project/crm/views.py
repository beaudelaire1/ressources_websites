from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Customer


@login_required
def customer_list(request):
    """
    Affiche la liste des clients.

    Cette vue simple permet aux utilisateurs authentifiés de consulter
    l'ensemble des clients enregistrés dans la base CRM. À terme, on
    pourrait ajouter de la pagination et des filtres par statut.
    """
    customers = Customer.objects.all()
    return render(request, "crm/customer_list.html", {"customers": customers})