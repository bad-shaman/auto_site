from django.contrib import admin

from app.models.model_poezdka import ModelVoditel, ModelAvTehnik, PoezdkaModel, MarshrutModel
from app.models.model_poezdka import ModelVremiaVzleta, ModelVremiaPosadki
from app.models.model_poezdka import ModelZagruzka, ModelVigruzka, ModelResursTOB

admin.site.register(ModelAvTehnik)
admin.site.register(ModelVoditel)
admin.site.register(PoezdkaModel)
admin.site.register(MarshrutModel)
admin.site.register(ModelVremiaPosadki)
admin.site.register(ModelVremiaVzleta)

admin.site.register(ModelZagruzka)
admin.site.register(ModelVigruzka)

admin.site.register(ModelResursTOB)
