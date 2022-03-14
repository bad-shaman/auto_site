import datetime
import django.contrib.gis.db.models as models_gis
# from django.contrib.gis.db.models import PointField
# from django_admin_geomap import GeoItem
from django.db import models
# from django.contrib.gis.db import models
from django.shortcuts import reverse  # модуль реверс , по условному имени возвращает url адрес


from ustanovki.data.id_funkzia import gen_id
from ustanovki.data.organ_nomer import spisok_av_podraz
from ustanovki.data.organ_nomer import tip_at, tip_lebedki,tip_optiko_elekton_sistema
from djgeojson.fields import PointField






# cписок всех авиационых подразделений и их общих (основных)
# характеристик Модель № 1
class Av_Podrazdelenie_Model(models.Model):
    av_podrazd = models.CharField(max_length=160,
                                  verbose_name="Ав. подразделение",
                                  choices=spisok_av_podraz,unique=True)
    nalizie_AT = models.BooleanField(verbose_name='Статус наличия АТ')
    nalizie_agob = models.BooleanField(verbose_name="Наличие АГОБ")
    mezregion = models.BooleanField(verbose_name="Выполнение межрегиона")
    id_nomer = models.IntegerField(verbose_name="Уникальный номер",unique=True)
    lon = models.FloatField(verbose_name="долгота")  # долгота
    lat = models.FloatField(verbose_name="широта")  # широта
    # mpoly = models_gis.MultiPolygonField()
    # geom = PointField()
    # zaplanirovan_nalet = models.DurationField(verbose_name="Запланированный ресурc по плану распред."
    #                                                        "в мин")
    # resurs_izrashodovan = models.DurationField(verbose_name="израсходован ресурс по плану распред."
    #                                                         "ресурc в мин",
    #                                            null=True, blank=True)
    #
    # zaplanirovano_toplivo = models.FloatField(verbose_name="Запланированный топливо по плану распред."
    #                                                        "в тоннах", default=12)
    # razchod_topliva = models.IntegerField(verbose_name="Расход текущий топлива по плану распред."
    #                                                    "в кг",
    #                                       null=True, blank=True)


    # inerval_vremeni=models.DateTimeField(input_formats=['%I:%M %p'])

    # выполняем дополнительное дейссвтие перед сохранением так же можно и
    # перед удалением /def delete(self, using=None, keep_parents=False):/

    # def save(self, *args, **kwargs):  # ALL the signature
    #
    #     if not self.id:
    #         self.id = gen_id(self.id_nomer, Av_Podrazdelenie_Model)
    #     super().save(*args, **kwargs)
        # print((self.zaplanirovan_nalet-self.resurs_izrashodovan),"*******************")
    # БЛОК ФУНКЦИЙ для формирования текущего адреса добавляя
    # к именованому обработчику ('detail_avia_url') из url файла
    # значение текущего айди
    def get_detail_avia_url(self):
        return reverse('detail_avia_url', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_delete_avia_url(self):
        return reverse('delete_avia_url', kwargs={'pk': self.id})

    def get_update_avia_url(self):
        return reverse('update_avia_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА

    def __str__(self):
        return 'Ав. подразделение - {0}, Айди - {1}'.format(self.av_podrazd, self.id_nomer)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        # managed = True
        db_table = 'Cвдения ОБЩИЕ'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус авиа'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о ав. подр.'
        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']
        unique_together = ('av_podrazd','id_nomer',)

        # unique_together=()

# class Geo_data(models_gis.Model):
#     av_podrazd = models.ForeignKey(Av_Podrazdelenie_Model, on_delete=models.CASCADE,
#                                    verbose_name="Авиационное подразделение")
#     point = models_gis.PointField(srid=4326,dim=3)
#     accuracy = models_gis.FloatField(default=0.0)
#     objects = models_gis.GeoManager()

# class Location(Av_Podrazdelenie_Model, GeoItem):
#
#     @property
#     def geomap_longitude(self):
#
#     return str(self.lon)
#
#
# @property
# def geomap_latitude(self):
#     return str(self.lat)


class ModelAvTehnik(models.Model):
    ''' Класс модели авиационной техники'''

    av_podrazd = models.ForeignKey(Av_Podrazdelenie_Model, on_delete=models.CASCADE,
                                   verbose_name="Авиационное подразделение")
    reg_nomer = models.IntegerField(verbose_name="Регистрационнй номер ВС", unique=True)
    av_tehnika = models.CharField(max_length=160,
                                  verbose_name="Тип А/Т",
                                  choices=tip_at)

    modifikaz = models.CharField(max_length=160, verbose_name="Модификация А/Т", blank=True, null=True)
    max_kol_passashirov = models.IntegerField(verbose_name="Максимальное количество вмещаемых пассажиров)",blank=True, null=True)
    max_gruz = models.IntegerField(verbose_name="Максимальная загрузка, кг",default=None)
    kreiser_skorost = models.IntegerField(verbose_name="крейсерская скорость км/ч",default=None)
    max_potolok= models.IntegerField(verbose_name="Максимальный потолок м",default=None)
    toplivo = models.IntegerField(verbose_name="Расход топлива, кг/час",default=None)
    max_dalnost = models.IntegerField(verbose_name="Максимальная дальность, км",default=None)
    lebedka = models.CharField(max_length=160,
                                  verbose_name="Наличие и тип лебедки",
                                  choices=tip_lebedki, default='нет')
    nalizie_ozki_noznie = models.BooleanField(default=False, verbose_name="Наличие очков ночного видения")
    optiko_elektronnai_sistema=models.CharField(max_length=160,
                                  verbose_name="Наличие и ОЭС и ее тип",
                                  choices=tip_optiko_elekton_sistema, default='нет')
    nalizie = models.BooleanField(default=True, verbose_name="Убрать галочку если ВС осутствует в штате")


    # выполняем дополнительное дейссвтие перед сохранением так же можно и
    # перед удалением /def delete(self, using=None, keep_parents=False):/
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            self.id = gen_id(self.av_podrazd.id_nomer, ModelAvTehnik)
        super().save(*args, **kwargs)

    # БЛОК ФУНКЦИЙ ДЛЯ ДЕЙСТВИЙ С ЭЛЕМЕНТАМИ БД О ТОБ
    def get_detail_avtechnik_url(self):
        return reverse('detail_avtechnik_url', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_delete_avtechnik_url(self):
        return reverse('delete_av_teshik_url', kwargs={'pk': self.id})

    def get_update_avtechnik_url(self):
        return reverse('update_avtechnik_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА

    def __str__(self):
        return 'Рег. номер - {0}, Тип - {1}'.format(self.av_tehnika, self.av_podrazd)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        # managed = True

        db_table = 'Cвдения об авиа'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус авиатехнике'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ об АТ'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']
        unique_together = ('av_podrazd', 'reg_nomer', 'av_tehnika')
        # unique_together = ('reg_nomer')#'tip_vs',

class ModelKVS(models.Model):
    ''' Класс модели КВС'''

    av_podrazd = models.ForeignKey(Av_Podrazdelenie_Model, on_delete=models.CASCADE,
                                   verbose_name="Авиационное подразделение")
    first_name = models.CharField(max_length=60, verbose_name="Фамилия")
    name = models.CharField(max_length=60, verbose_name="Имя")
    last_name = models.CharField(max_length=60, verbose_name="Отчество")
    pozivnoi = models.CharField(max_length=60, verbose_name="Позывной",blank=True, null=True)
    klass = models.CharField(max_length=60, verbose_name="Класс")
    min_den = models.CharField(max_length=60, verbose_name="Минимум день")

    min_nosh = models.CharField(max_length=60, verbose_name="Минимум день")
    artivnost = models.BooleanField(default=True, verbose_name="Убрать галочку если КВС осутствует в шате")
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            self.id = gen_id(self.av_podrazd.id_nomer, ModelKVS)
        super().save(*args, **kwargs)
    class Meta:
        # параметр для изменения параметров  базы
        # данных
        # managed = True

        db_table = 'КВС'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус КВС'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о КВС'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']
        unique_together = ('first_name', 'name', 'last_name','pozivnoi')  # , 'pozivnoi'

    # БЛОК ФУНКЦИЙ ДЛЯ ДЕЙСТВИЙ С ЭЛЕМЕНТАМИ БД О ТОБ
    def get_detail_kvs_url(self):
        return reverse('detail_kvs_url', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_delete_kvs_url(self):
        return reverse('delete_kvs_url', kwargs={'pk': self.id})

    def get_update_kvs_url(self):
        return reverse('update_kvs_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА

    def __str__(self):
        return 'Фамилия - {0}, Имя - {1} , Класс - {2}'.format(self.first_name, self.name, self.klass, )

