# userauths/views.py
from django.contrib.auth.views import LoginView
from django.contrib.auth import login, logout
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.conf import settings
from django.views.decorators.http import require_POST
from django.utils.decorators import method_decorator
from django.views.generic.edit import FormView

from .forms import RegistrationForm

class RememberLoginView(LoginView):
    """
    LoginView avec option 'Se souvenir de moi' (checkbox 'remember').
    Utilise registration/login.html par défaut (modifiable).
    """
    template_name = "registration/login.html"
    redirect_authenticated_user = True  # si déjà connecté, redirige

    def form_valid(self, form):
        resp = super().form_valid(form)
        # Si 'remember' n'est PAS coché, session = expire à la fermeture du navigateur
        if not self.request.POST.get("remember"):
            self.request.session.set_expiry(0)
        return resp


@require_POST
def logout_post(request):
    """
    Déconnexion en POST (évite 405 et CSRF logout). Dans la navbar,
    utiliser un <form method="post"> avec {% csrf_token %}.
    """
    # Avant de déconnecter l'utilisateur, nous purgeons explicitement
    # certains éléments de la session. Cela permet notamment de
    # supprimer le panier enregistré dans request.session[CART_SESSION_ID]
    # afin d'éviter que des articles persistent après la déconnexion.
    try:
        cart_key = getattr(settings, 'CART_SESSION_ID', 'cart')
        request.session.pop(cart_key, None)
        # On peut également supprimer ici d'autres clés spécifiques comme
        # un historique de navigation ou des préférences temporaires.
    except Exception:
        pass
    # Appelle la fonction logout() standard qui supprime les données
    # d'authentification et invalide la session.
    logout(request)
    # Redirige vers la page de redirection définie ou la racine par défaut.
    return redirect(getattr(settings, "LOGOUT_REDIRECT_URL", "/"))

class RegisterView(FormView):
    """
    Formulaire d'inscription avec auto-login et support de ?next=...
    """
    # Utilise notre template personnalisé sous templates/userauths/
    template_name = "userauths/register.html"
    form_class = RegistrationForm
    success_url = reverse_lazy("core:home")  # adapte si besoin

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        nxt = self.request.POST.get("next") or self.request.GET.get("next")
        return redirect(nxt or self.get_success_url())

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["next"] = self.request.GET.get("next", "")
        return ctx
