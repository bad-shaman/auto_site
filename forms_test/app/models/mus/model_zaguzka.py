from django.db import models
from app.models.model_polet_class import  Marshrut_model
from app.id_funkzia import gen_id
from app.settings_proekt.organ_nomer import organ

class Model_zagruzka_klass(models.Model):


    marshrut = models.ForeignKey(Marshrut_model, on_delete=models.CASCADE)
    organ_bezopasnosti = models.CharField(max_length=60, default=' ДВКР',
                                          verbose_name="Орган безопасности ",
                                          choices=organ)

    kol_gruza_zagruzeno = models.IntegerField(verbose_name="Количество гуза загрузили (кг.)")
    kol_passazirov_zagruzeno = models.IntegerField(verbose_name="Количество пассажиров загрузили")
    zagruzka_is_save = models.NullBooleanField(blank=True)
    def __str__(self):
        #r(ss.vremia_posadki) + '' + str(ss.id + str(   self.organ_bezopasnosti))
        return "%s" % self.marshrut

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, Model_zagruzka_klass)
        self.zagruzka_is_save = True
        super().save(*args, **kwargs)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        managed = True
        db_table = ' Загрузка'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус загрузки'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о загрузке'
        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']


class Model_vigruzka_klass(models.Model):

    marshrut = models.ForeignKey(Marshrut_model, on_delete=models.CASCADE)
    organ_bezopasnosti = models.CharField(max_length=60, default=' ДВКР',
                                          verbose_name="Орган безопасности в интересах "
                                                       "которого расходуется лктный ресурс",
                                          choices=organ)
    kol_gruza_vigruzeno = models.IntegerField(verbose_name="Количество гуза выгрузили (кг.)")
    kol_passazirov_vigruzeno = models.IntegerField(verbose_name="Количество пассажиров высадили")
    vigruzka_is_save = models.NullBooleanField(blank=True)
    def __str__(self):
        # r(ss.vremia_posadki) + '' + str(ss.id + str(   self.organ_bezopasnosti))
        return "%s" % self.marshrut.punkt_1

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, Model_vigruzka_klass)
        vigruzka_is_save = models.NullBooleanField(blank=True)
        super().save(*args, **kwargs)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        managed = True
        db_table = 'Выгрузка'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус выгрузки'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ ОБЩИЕ, выгрузке'
        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']


