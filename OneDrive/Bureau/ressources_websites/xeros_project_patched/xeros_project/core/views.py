from django.shortcuts import render
from catalog.models import Brand, Product

def home(request):
    # Marques avec logo
    brands = Brand.objects.filter(is_active=True, logo__isnull=False)

    # Produits en promo (pour le carrousel du haut)
    promos = list(
        Product.objects.filter(is_active=True, discount_price__isnull=False)
        .select_related("brand", "category")
        .order_by("-updated_at")[:12]
    )
    if not promos:
        # fallback si aucune promo
        promos = list(
            Product.objects.filter(is_active=True)
            .select_related("brand", "category")
            .order_by("-updated_at")[:12]
        )

    # Sélection de la semaine (grille du bas), en évitant les promos
    exclude_ids = [p.id for p in promos]
    selection = list(
        Product.objects.filter(is_active=True).exclude(id__in=exclude_ids)
        .select_related("brand", "category")
        .order_by("?")[:8]
    )
    if len(selection) < 8:
        needed = 8 - len(selection)
        fillers = Product.objects.filter(is_active=True)\
            .exclude(id__in=exclude_ids + [s.id for s in selection])\
            .order_by("-updated_at")[:needed]
        selection += list(fillers)

    return render(request, "core/home.html", {
        "brands": brands,
        "promos_carousel": promos,        # carrousel du haut
        "selection_products": selection,  # grille du bas
    })

def about(request):
    return render(request, "core/about.html")


def privacy_policy(request):
    """Page de politique de confidentialité (RGPD)."""
    return render(request, "core/privacy.html")


def cookies_policy(request):
    """Page de politique relative aux cookies."""
    return render(request, "core/cookies.html")