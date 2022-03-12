# Register your models here.
from django.contrib import admin

# the module name is app_name.models
from juggler.webapps.models import Webapp

# Register your models to admin site, then you can add, edit, delete and search your models in Django admin site.
admin.site.register(Webapp)
