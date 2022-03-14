from django.contrib.gis import admin

# from django_admin_geomap import ModelAdmin
from  ustanovki.model.model_av_podrazdelen import Av_Podrazdelenie_Model, \
    ModelAvTehnik, ModelKVS\
    # , Location
    # , Geo_data
from  ustanovki.model.model_shtat import Av_Podrazd_Shtat_Model\
    , Obespezenie_Deiatelnosti_model\
    , Letnai_Podgotovka_model\
    ,WorldBorder

# from ustanovki.model.model_location import WorldBorder
# регистрация модели в админуке
admin.site.register(Av_Podrazdelenie_Model)
admin.site.register(Av_Podrazd_Shtat_Model)
admin.site.register(Obespezenie_Deiatelnosti_model)
admin.site.register(Letnai_Podgotovka_model)
admin.site.register(ModelAvTehnik)
# admin.site.regster(Geo_data)
admin.site.register(ModelKVS)
admin.site.register(WorldBorder, admin.OSMGeoAdmin)
# admin.site.register(WorldBorder)

# admin.site.register(Location, ModelAdmin)
# class Admin(ModelAdmin):
#     geomap_field_longitude = "id_lon"
#     geomap_field_latitude = "id_lat"
#
# admin.site.register(Location, Admin)