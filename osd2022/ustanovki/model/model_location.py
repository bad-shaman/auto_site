# from django.contrib.gis.db import models
# # class LocationPoint(models.Model):
# #     point = models.PointField(srid=4326,dim=3)
# #     accuracy = models.FloatField(default=0.0)
# #     objects = models.GeoManager()
#
#
# class WorldBorder(models.Model):
#     # Regular Django fields corresponding to the attributes in the
#     # world borders shapefile.
#     name = models.CharField(verbose_name=" координаты АП",max_length=50)
#
#     lon = models.FloatField(verbose_name="широта")
#     lat = models.FloatField(verbose_name="долгота")
#
#     # GeoDjango-specific: a geometry field (MultiPolygonField)
#     plt=models.PointField(verbose_name="точка")
#     mpoly = models.MultiPolygonField(verbose_name="область",)
#
#     # Returns the string representation of the model.
#     def __str__(self):
#         return self.name
#     class Meta:
#         # параметр для изменения параметров  базы
#         # данных
#         # managed = True
#
#         db_table = 'Вид летной подготовки'
#         # отображение в названиe внутри в таблице админки
#         verbose_name = 'Инфа о виде летной подготовке'
#         # отображение названия таблицы админки на главной сранице
#         verbose_name_plural = 'СВЕДЕНИЯ о летной подготовке'
#
#         # определяет по каким полям будет осуществляться сортировка
#         ordering = ['id']
#         # unique_together = ('av_podrazd','vid_letnoi_podgot','tip_AT')
