from django.contrib import admin
from  ustanovki.model.model_av_podrazdelen import Av_Podrazdelenie_Model
# from  ustanovki.model.model_shtat import Av_Podrazd_Shtat_Model\
    # , Obespezenie_Deiatelnosti_model\
    # , Letnai_Podgotovka_model
# регистрация модели в админуке
admin.site.register(Av_Podrazdelenie_Model)
# admin.site.register(Av_Podrazd_Shtat_Model)
# admin.site.register(Obespezenie_Deiatelnosti_model)
# admin.site.register(Letnai_Podgotovka_model)
