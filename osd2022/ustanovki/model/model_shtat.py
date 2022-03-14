from django.db import models
from django.contrib.gis.db import models
# from django.contrib.gis.db import models
from datetime import date
# import django.contrib.gis.db.models as models_gis

from django.contrib.gis.gdal import DataSource

from django.shortcuts import reverse  # модуль реверс , по условному имени возвращает url адрес

from ustanovki.model.model_av_podrazdelen import Av_Podrazdelenie_Model
from ustanovki.data.id_funkzia import gen_id

from  ustanovki.data.organ_nomer import tip_at, vid_deitelnosti, vid_letnoi_podgotovki
# from osd2022.settings import world_shp

# ds = DataSource(world_shp)

# print(ds)

# модель штат АТ связана с моделью ав. подразделения как один ко многим
class Av_Podrazd_Shtat_Model(models.Model):
    av_podrazd = models.ForeignKey(Av_Podrazdelenie_Model, on_delete=models.CASCADE, verbose_name="Авиационное подразделение")
    data=models.DateField(auto_created= date.today(),verbose_name="Дата уточнения сведений")
    tip_AT = models.CharField(verbose_name='Тип АТ', choices=tip_at, max_length=120)
    stat_AT=models.IntegerField(verbose_name="По штату АТ", default=0)
    nalizie_AT = models.IntegerField(verbose_name="Наличие АТ", default=0)
    stat_Ekipach=models.IntegerField(verbose_name="По штату экипажей")
    nalizie_Ekipach=models.IntegerField(verbose_name='Наличие экипажей')


    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            self.id = gen_id(self.av_podrazd.id_nomer, Av_Podrazd_Shtat_Model)
        super().save(*args, **kwargs)

    # БЛОК ФУНКЦИЙ для формирования текущего адреса добавляя
    # к именованому обработчику ('detail_avia_url') из url файла
    # значение текущего айди
    def get_detail_stat_url(self):
        return reverse('detail_stat_url', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_delete_stat_url(self):
        return reverse('delete_stat_url', kwargs={'pk': self.id})

    def get_update_stat_url(self):
        return reverse('update_stata_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА

    def __str__(self):
        return 'Ав. подразделение - {0}, Тип - {1}'.format(self.av_podrazd, self.tip_AT)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        # managed = True

        db_table = 'Штат'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Инфа о штате'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о штате'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']
        unique_together = ('av_podrazd','tip_AT',)

        # unique_together=()

class Obespezenie_Deiatelnosti_model(models.Model):
    av_podrazd = models.ForeignKey(Av_Podrazdelenie_Model, on_delete=models.CASCADE, verbose_name="Авиационное подразделение")
    data = models.DateField(verbose_name="Планируемый год", default=date.today())
    tip_AT = models.CharField(verbose_name='Тип АТ', choices=tip_at, max_length=120)
    vid_deiatel=models.CharField(verbose_name='Вид деятельности', choices=vid_deitelnosti, max_length=120)
    resurs_toplivo=models.IntegerField(verbose_name="Ресурс топлива в кг", default=0)
    letnie_resurs=models.DurationField(verbose_name="Ресурс в часах")
    resurs_toplivo_ostatok = models.IntegerField(verbose_name="Остаток топлива в кг", default=0)
    letnie_resurs_ostatok = models.DurationField(verbose_name="остаток ресурса в часах")

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            self.id = gen_id(self.av_podrazd.id_nomer, Obespezenie_Deiatelnosti_model)
        super().save(*args, **kwargs)

    # БЛОК ФУНКЦИЙ для формирования текущего адреса добавляя
    # к именованому обработчику ('detail_avia_url') из url файла
    # значение текущего айди
    def get_detail_obespezenie_url(self):
        return reverse('detail_obespezenie_url', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_delete_obespezenie_url(self):
        return reverse('delete_obespezenie_url', kwargs={'pk': self.id})

    def get_update_obespezenie_url(self):
        return reverse('update_obespezenie_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА

    def __str__(self):
        return 'Ав. подразделение - {0}, Тип - {1}'.format(self.av_podrazd, self.tip_AT)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        # managed = True

        db_table = 'Вид деятельности'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Инфа о виде деятельности'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о деятельности'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']
        unique_together = ('av_podrazd','vid_deiatel','tip_AT')
#
class Letnai_Podgotovka_model(models.Model):
    av_podrazd = models.ForeignKey(Av_Podrazdelenie_Model, on_delete=models.CASCADE, verbose_name="Авиационное подразделение")
    data = models.DateField(verbose_name="Планируемый год", default=date.today())
    tip_AT = models.CharField(verbose_name='Тип АТ', choices=tip_at, max_length=120)
    vid_letnoi_podgot=models.CharField(verbose_name='Вид летной подготовки', choices=vid_letnoi_podgotovki, max_length=120)
    resurs_toplivo=models.IntegerField(verbose_name="Ресурс топлива в кг", default=0)
    letnie_resurs=models.DurationField(verbose_name="Ресурс в часах")
    resurs_toplivo_ostatok = models.IntegerField(verbose_name="Остаток топлива в кг", default=0)
    letnie_resurs_ostatok = models.DurationField(verbose_name="остаток ресурса в часах")

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            self.id = gen_id(self.av_podrazd.id_nomer, Letnai_Podgotovka_model)
        super().save(*args, **kwargs)

    # БЛОК ФУНКЦИЙ для формирования текущего адреса добавляя
    # к именованому обработчику ('detail_avia_url') из url файла
    # значение текущего айди
    def get_detail_letnaia_url(self):
        return reverse('detail_letnaia_url', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_delete_letnaia_url(self):
        return reverse('delete_letnaia_url', kwargs={'pk': self.id})

    def get_update_letnaia_url(self):
        return reverse('update_letnaia_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА

    def __str__(self):
        return 'Ав. подразделение - {0}, Вид летной - {1}'.format(self.av_podrazd, self.vid_letnoi_podgot)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        # managed = True

        db_table = 'Вид летной подготовки'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Инфа о виде летной подготовке'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о летной подготовке'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']
        unique_together = ('av_podrazd','vid_letnoi_podgot','tip_AT')


# class LocationPoint(models.Model):
#     point = models.PointField(srid=4326,dim=3)
#     accuracy = models.FloatField(default=0.0)
#     objects = models.GeoManager()


class WorldBorder(models.Model):
    # Regular Django fields corresponding to the attributes in the
    # world borders shapefile.
    av_podrazd = models.ForeignKey(Av_Podrazdelenie_Model, on_delete=models.CASCADE,
                                   verbose_name="Авиационное подразделение")
    name = models.CharField(verbose_name=" координаты АП",max_length=50)

    lon = models.FloatField(verbose_name="широта")
    lat = models.FloatField(verbose_name="долгота")

    # GeoDjango-specific: a geometry field (MultiPolygonField)
    plt=models.PointField(verbose_name="точка")
    mpoly = models.MultiPolygonField(verbose_name="область",)

    # Returns the string representation of the model.
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            self.id = gen_id(self.av_podrazd.id_nomer, WorldBorder)
        super().save(*args, **kwargs)
    def __str__(self):
        return self.name
    class Meta:
        # параметр для изменения параметров  базы
        # данных
        # managed = True

        db_table = 'Гео данные'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Инфа о геоданных'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о геоданных'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']
        # unique_together = ('av_podrazd','vid_letnoi_podgot','tip_AT')

