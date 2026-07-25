from django.contrib import admin
from .models import Farmer, Produce, Sale

admin.site.register(Farmer)
admin.site.register(Produce)
admin.site.register(Sale)