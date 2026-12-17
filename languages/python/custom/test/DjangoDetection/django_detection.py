import django  # Django
import django as dj  # Django
import django.apps  # Django
import os, django.db.models as models  # Django
from django import apps  # Django
from django.apps import AppConfig  # Django
from django.db.models import Model as BaseModel  # Django
from django import *  # Django
from django.apps import *  # Django


class ProductsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "products"


import djangorestframework
import django_extensions
import notdjango
import myproject.django
from django_fake import apps
from myproject.django import apps
from .django import apps
from .django.apps import AppConfig
from .django import *
from . import django
from .. import django
from ..django.apps import *

text = "from django.apps import AppConfig"
