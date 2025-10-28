from pathlib import Path
import os

# Chemin de base du projet
BASE_DIR = Path(__file__).resolve().parent.parent

# --- Gestion de la configuration par variables d'environnement -----------------
# Le projet s'appuie sur la bibliothèque ``django-environ`` pour charger les
# variables depuis un fichier ``.env``. Toutefois, si un autre paquet nommé
# ``environ`` est installé (notamment une ancienne version compatible Python 2),
# l'import peut lever une ``SyntaxError``. Pour rester robuste, on tente
# d'importer ``environ`` et on retombe sur un mécanisme minimaliste si
# l'import échoue.
try:
    import environ  # type: ignore
    # Initialisation de l'environnement avec des types par défaut
    env = environ.Env(DEBUG=(bool, True))
    # Chargement du fichier .env situé à la racine du projet
    environ.Env.read_env(os.path.join(BASE_DIR, ".env"))
except Exception:
    # Fallback : définir env comme un appelable qui lit os.environ
    class _EnvFallback(dict):  # simple dict-based fallback
        def __call__(self, key: str, default=None):
            val = os.environ.get(key)
            if val is None:
                return default
            return val
    env = _EnvFallback()

# Lecture des variables d'environnement ou valeurs par défaut
DEBUG = bool(env("DEBUG", True))
SECRET_KEY = env("SECRET_KEY", default="unsafe")
# ALLOWED_HOSTS est une liste de domaines séparés par des virgules
_hosts = env("ALLOWED_HOSTS", default="")
if isinstance(_hosts, str):
    ALLOWED_HOSTS = [h.strip() for h in _hosts.split(",") if h.strip()]
else:
    ALLOWED_HOSTS = []

INSTALLED_APPS = [
    "jazzmin",  # avant django.contrib.admin
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # apps du projet
    "core",
    "userauths",
    "catalog",
    "cart",
    "orders",

    # nouvelles apps internes
    "crm",
    "notifications",
    "integrations",

    # apps avec appel via api tiers
    "payments",

    # API REST
    "rest_framework",
    "api",
    
    # Avis, fidélité et retours
    "reviews",
    "loyalty",
    "returns",

    # Marketing et campagnes
    "marketing",



    "django_ckeditor_5",

    # Activation du framework sitemap pour SEO
    "django.contrib.sitemaps",
]



MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "xeros_project.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "core.context_processors.brand",  # <- branding global
                "cart.context_processors.cart",  # <- panier global
                "payments.context_processors.payment_public_keys",  # <- clés publiques de payement

            ],
            # <- pour utiliser le filtre "currency" partout
            "builtins": ["core.templatetags.compat"],
        },
    },
]

WSGI_APPLICATION = "xeros_project.wsgi.application"

DATABASES = {
    "default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}
}

AUTH_USER_MODEL = "userauths.User"  # Custom user dès le départ

STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

# Whitenoise
STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"

# -------------------------------------------------------------------
# Configuration de Celery
#
# Ces paramètres déterminent comment Celery se connecte au broker
# de messages et comment les résultats sont stockés.  Ils sont
# chargés via la bibliothèque django-environ (voir ``env``).  Par
# défaut, Celery utilisera Redis sur localhost si aucune variable
# d'environnement n'est définie.  Modifiez ``CELERY_BROKER_URL`` et
# ``CELERY_RESULT_BACKEND`` dans votre fichier .env pour pointer vers
# votre infrastructure (Redis, RabbitMQ, etc.).
CELERY_BROKER_URL = env(
    "CELERY_BROKER_URL",
    default="redis://localhost:6379/0",
)
CELERY_RESULT_BACKEND = env(
    "CELERY_RESULT_BACKEND",
    default="redis://localhost:6379/0",
)
CELERY_ACCEPT_CONTENT = ["json"]
CELERY_TASK_SERIALIZER = "json"
CELERY_RESULT_SERIALIZER = "json"
CELERY_TIMEZONE = "UTC"

# Pour les environnements de développement, on peut exécuter les
# tasks immédiatement et de manière synchrone en activant la
# configuration suivante.  Ce comportement est contrôlé via la
# variable d'environnement ``CELERY_TASK_ALWAYS_EAGER`` ou, par
# défaut, via la valeur de DEBUG.
CELERY_TASK_ALWAYS_EAGER = env.bool("CELERY_TASK_ALWAYS_EAGER", default=DEBUG)

# Tentative d'import de la bibliothèque Redis.  Si elle n'est pas
# installée, on bascule automatiquement Celery sur un broker en mémoire,
# ce qui permet d'exécuter les tâches sans dépendance externe.  Pour
# une utilisation en production, installez le paquet `redis` (python
# redis-py) et lancez un serveur Redis, puis définissez les variables
# CELERY_BROKER_URL et CELERY_RESULT_BACKEND dans votre fichier .env.
try:
    import redis  # noqa: F401
except ImportError:
    # Aucun module redis : utiliser un broker en mémoire
    CELERY_BROKER_URL = 'memory://'
    CELERY_RESULT_BACKEND = 'cache+memory://'

# Branding (pour Jazzmin & templates)
COMPANY_NAME = env("COMPANY_NAME", default="BamyTest")
COMPANY_TAGLINE = env("COMPANY_TAGLINE", default="Grossiste")
BRAND = {
    "PRIMARY": env("BRAND_PRIMARY", default="#0905f5"),
    "ACCENT": env("BRAND_ACCENT", default="#D4AF37"),
    "DARK": env("BRAND_DARK", default="#2D2D2D"),
    "LIGHT": env("BRAND_LIGHT", default="#F8F9FA"),
}

# Jazzmin (admin premium, cf. cahier)
JAZZMIN_SETTINGS = {
    "site_title": COMPANY_NAME,
    "site_header": COMPANY_NAME,
    "site_brand": COMPANY_NAME,
    "welcome_sign": f"Bienvenue chez {COMPANY_NAME}",
    "site_logo": None,  # on ajoutera plus tard
    "show_ui_builder": False,
}
SESSION_COOKIE_AGE = 60 * 60 * 24 * 14   # 14 jours si "remember" coché (par défaut)
SESSION_EXPIRE_AT_BROWSER_CLOSE = False  # sera forcé à True au cas par cas via la vue

# Utiliser l'URL nommée de l'application userauths pour éviter les collisions.
LOGIN_URL = "userauths:login"
# LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "core:home"
LOGOUT_REDIRECT_URL = "core:home"

# Emails (dev) : les emails de reset s’affichent en console
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# (Optionnel) durcir les mots de passe en prod, mettre des validateurs ici
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

CKEDITOR_5_CONFIGS = {
    "default": {
        "toolbar": ["bold", "italic", "link", "bulletedList", "numberedList", "blockQuote"],
        "language": "fr",
    }
}

# app session_id
CART_SESSION_ID = "cart"
# CORE_SESSION_ID = "core"
# CATALOG_SESSION_ID = "catalog"

# methode de payement avec stripe
# Stripe

try:
    from .local_settings import *
except ImportError:
    pass

# -------------------------------------------------------------------
# Cache configuration
#
# En environnement de développement, nous utilisons un cache en mémoire.  Pour
# la production, configurez un backend Redis ou Memcached via les variables
# d'environnement ou un fichier local_settings.py.
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "xeros-cache",
    }
}

# -------------------------------------------------------------------
# Sécurité en production
# Ces paramètres renforcent la sécurité lorsque DEBUG est à False.
# Ils redirigent les requêtes HTTP vers HTTPS, configurent des entêtes
# HSTS et sécurisent les cookies de session et CSRF. La liste des
# origines CSRF de confiance peut être définie via la variable
# d'environnement `CSRF_TRUSTED_ORIGINS`.
if not DEBUG:
    # Force les redirections vers HTTPS
    SECURE_SSL_REDIRECT = True
    # Durée (en secondes) du HSTS, ici 30 jours
    SECURE_HSTS_SECONDS = 60 * 60 * 24 * 30
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True
    # Cookies sécurisés : uniquement envoyés via HTTPS
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    # Origines autorisées pour les requêtes CSRF (via environ)
    CSRF_TRUSTED_ORIGINS = env.list("CSRF_TRUSTED_ORIGINS", default=[])







