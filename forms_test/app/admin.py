from django.contrib import admin
from app.models.model_polet_class import Polet_perevozka_model, Marshrut_model


from app.models.model_polet_class import Model_vremia_posadki_class, ModelVremiaVzleta
from app.models.model_polet_class import Model_zagruzka_klass, Model_vigruzka_klass,PoputnoOrgani

admin.site.register(Polet_perevozka_model)
admin.site.register(Marshrut_model)

admin.site.register(ModelVremiaVzleta)
admin.site.register(Model_vremia_posadki_class)

admin.site.register(Model_zagruzka_klass)
admin.site.register(Model_vigruzka_klass)

admin.site.register(PoputnoOrgani)