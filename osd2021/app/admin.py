from django.contrib import admin
from app.models.model_polet import PoletModel, MarshrutModel


from app.models.model_polet import ModelVremiaVzleta,ModelPoputnoOrgani
from app.models.model_polet import ModelZagruzka, ModelAvTehnik, ModelKVS

admin.site.register(ModelAvTehnik)
admin.site.register(ModelKVS)

admin.site.register(PoletModel)
admin.site.register(MarshrutModel)

admin.site.register(ModelVremiaVzleta)
admin.site.register(ModelPoputnoOrgani)

admin.site.register(ModelZagruzka)
