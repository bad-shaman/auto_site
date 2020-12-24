from django.contrib import admin
from app.model_poezdka import poezdka
from app.model_marshrut import model_marshrut_class
from app.model_vremia import model_vremia_viezda_class
# Register your models here.
admin.site.register(poezdka)
admin.site.register(model_marshrut_class)
admin.site.register(model_vremia_viezda_class)
