from datetime import date  # моуль для работы  c датой

from django.db import models
from django.shortcuts import reverse  # модуль реверс , по условному имени возвращает url адрес

from app.id_funkzia import gen_id  # функция генерации пользовательского id
from app.settings_proekt.organ_nomer import ap, organ  # словарь соответствия номера и знапчения отрядов и органов

# from app.models.model_vremia_poleta import ModelVremiaVzleta
# from app.models.model_vremia_poleta import Model_vremia_vzleta_class, Model_vremia_posadki_class
# модель данных  о текущем полете родительская таблица всех таблиц
# по сведениям о задачах
zadaza = (
    ('перевозка', 'Воздушная перевозка'),
    ('Межрегион', 'Межрегиональная перевозка'),
    ('Перевозка_обсеречение_АП', 'Обеспечение деятельности'),
)


class Polet_model(models.Model):

    '''_Абстрактный класс главной модели полкта_'''
    vremia = (
        ('день', 'день!'),
        ('ночь', 'ночь'),
        ('переход', 'переход (день/ночь)'),
    )
    renewal_date = models.DateField(default=date.today(), verbose_name="Дата")
    vremia_nazala = models.TimeField(verbose_name="Время начала в текущем дне")
    reg_nomer = models.IntegerField(verbose_name="Регистрационнй номер ВС")
    # renewal_date = models.CharField(max_length=60, verbose_name="Дата")  # дата вылета
    av_podrazd = models.CharField(max_length=60, default='6 OAO',
                                  verbose_name="Авиационное подразделение выполняевшее задачу",
                                  choices=ap)
    organ_bezopasnosti = models.CharField(max_length=60, default='6 OAO',
                                          verbose_name="Орган безопасности в интересах "
                                                       "которого расходуется лктный ресурс",
                                          choices=organ)
    kvs = models.CharField(default='Зюзюкин', max_length=60, verbose_name="Командир ВС")
    zadaza_shastnaia = models.CharField(default='Межрегион', max_length=60, verbose_name="Задача основная",
                                        choices=zadaza)
    obshi_nalet = models.TimeField(verbose_name="Общий налет")
    kol_posadok = models.IntegerField(verbose_name="Количество полетов")
    toplivo=models.FloatField(verbose_name="Топливо затраченное на выполнение задачи")

    class Meta:
        abstract = True  # абатрактный класс, в базу не заноситься используется в качестве родителя


class Polet_perevozka_model(Polet_model, models.Model):

    '''_класс модели воздушной перевозки_'''
    poputno = models.BooleanField(verbose_name="Перевозка попутным рейсом (да или нет)")
    kol_poputo_organov = models.IntegerField(default=1, verbose_name='Общее количество перевозимых органов безоасности',
                                             blank=True, null=True)
    # функция отображения данных, в данном случае отображаться будут
    # только 'АП - , Дата - , Время -, Номер -  '
    # функкция для отображения детализации в шаблоне 'polet_list.html' для этой модели

    def get_absolute_url(self):
        return reverse('detail_polet', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_absolute_url_1(self):
        return reverse('delete_polet', kwargs={'pk': self.id})

        # функкция для отображения изменения в шаблоне 'polet_list.html' для этой модели

    def get_absolute_url_2(self):
        return reverse('update_polet', kwargs={'pk': self.id})
# для дополнительного раздела  ввода данных по загрузке разгрузке
    def get_absolute_url_3(self):
        return reverse('detail_polet_2', kwargs={'pk': self.id})



    # функция проверки целосности (соответствия маршрута) и

    def get_polet_perevozka_model(self):
        ddd = Marshrut_model.objects.filter(polet_id=self.id).count()  # подсчитываем количество
        # записей в таблице маршрута по полю /polet_id/ равной текущему /id/ экземплярf
        # класса

        marshrut = self.kol_posadok + 1  # ситываем значение количества полетов , оно
        # меньше количества точек маршрута на единицу

        if marshrut == ddd:
            message = "Маршрут заполнен, количество - " + str(ddd)

        elif ddd == 0:
            message = "Маршрут отсутствует"
        else:
            message = "Нарушена целосность маршрута, количество -" + str(ddd) + " введено -" + str(marshrut)
        return message

    # функция для вывода наличия времени взлета в базе и соответсвия маршруту

    def get_polet_perevozka_model1(self):
        ddd = Marshrut_model.objects.filter(polet_id=self.id)  # подсчитываем количество
        # элементов маршрута соответствующей текущей запсис полета
        polet=Polet_perevozka_model.objects.get(id=self.id)
        add = []
        for ss in ddd: # перебираем отобранный список мрашрута
            add.append(ss.id) # айди каждой записи добавляем в созданный список /add /

        nnn=ModelVremiaVzleta.objects.filter(marshrut_id__in=add).count() # количесто
        # элементов взлета соответствующих точкам маршрута

        print(nnn,"--+++++++",polet.id)
        if nnn == polet.kol_posadok: # если фактическое количество элементов взлета
            # равно введенным значениям то выводим сообщения
            message = "Взлет заполнен, количество - " + str(nnn)
        elif nnn == 0:
            message = "Влет отсутствует"
        else:
            message = "Нарушена целосность взлета, количество -" + str(nnn) + " введено -" + str(polet.kol_posadok)

        return message

    # функция для вывода наличия времени посадки в базе и соответсвия маршруту
    def get_polet_perevozka_model2(self):
        ddd = Marshrut_model.objects.filter(polet_id=self.id)  # подсчитываем количество
        # элементов маршрута соответствующей текущей запсис полета
        polet = Polet_perevozka_model.objects.get(id=self.id)

        add = []
        for ss in ddd:  # перебираем отобранный список мрашрута
            add.append(ss.id)  # айди каждой записи добавляем в созданный список /add /

        nnn = Model_vremia_posadki_class.objects.filter(marshrut_id__in=add).count()  #

        print(nnn, "--+++++++", polet.id)
        if nnn == polet.kol_posadok:
            message = "Посадка заполнена, количество - " + str(nnn)
        elif nnn == 0:
            message = "Посадка отсутствует"
        else:
            message = "Нарушена целосность посадки, количество -" + str(nnn) + " введено -" + str(polet.kol_posadok)

        return message

        # функция для вывода наличия времени взлета в базе и соответсвия маршруту

    def get_polet_zagruzka(self):
        ddd = Marshrut_model.objects.filter(polet_id=self.id)  # считываем количество
        # элементов маршрута соответствующей текущей запсис полета

        polet = Polet_perevozka_model.objects.get(id=self.id)

        add = []
        for ss in ddd:  # перебираем отобранный список мрашрута
            add.append(ss.id)  # айди каждой записи добавляем в созданный список /add /

        nnn = Model_zagruzka_klass.objects.filter(marshrut_id__in=add).count()  # количесто
        # элементов загрузки  в соответствующих точкам маршрута


        if nnn == 0:  # если фактическое количество элементов взлета
                # равно введенным значениям то выводим сообщения
            message = "Загрузка отсутствует"

        else:
            message = "Загрузка произведена в " + str(nnn) + " точках  маршрута"

        return message







        #sss = ModelVremiaVzleta.objects.all()
        # for dd in ddd.vremiavzleta_set.all():
        #     print(dd)
        # kol_marshrut = Marshrut_model.objects.filter(polet_id=self.id).count()
        # ggg=Marshrut_model.objects.get(model_vremia_vzleta_class__vremia_vzleta_is_save=True)


        #
        # # ddd =Marshrut_model.objects.filter(modelvremiavzleta_vremia_vzleta_is_save=True)
        # # kol_marshrut = Marshrut_model.objects.filter(polet_id=self.id).count()
        # # nnn=ddd.filter(marshrut_is_save=True).count()
        # # sss=ddd.filter(model_vremia_vzleta_class__vremia_vzleta_is_save=True)
        # # ddd.model_vremia_posadki_class_set.exists()
        # #
        # # print(sss)
        # if not add:
        #     add1 = "нет взлета"
        # # elif add:
        # #     ss=12
        # #     # for s1 in ddd:
        #     #     print(s1.id)
        #     #
        #     #     s12=ModelVremiaVzleta.objects.get(s1.id)
        #     #     print(s12)
        # else:
        #     add1 = "Есть"
        # #
        # # t1 = 0
        # # # for sss in ddd:
        # # #     print(sss.id,'++')
        # # #     vzlet=Model_vremia_posadki_class.objects.get(sss.id)
        # # #     print('++++')
        # # #     if  vzlet.vremia_posadki_is_save==True:
        # # #         t1+=1
        # # if t1 == kol_marshrut:
        # #     message = "Взлет заполнен, количество - " + str(t1)
        # #
        # # elif t1 == 0:
        # #      message = "Влет отсутствует"
        # # else:
        # #      message = "Нарушена целосность взлета, количество -" + str(t1) + " введено -" + str(kol_marshrut)


    def __str__(self):
        return 'АП - {0}, Дата - {1}, Время - {2}, Номер - {3} , Основная задача - {4}'.format(self.av_podrazd,
                                                                                               self.renewal_date,
                                                                                               self.vremia_nazala,
                                                                                               self.reg_nomer,
                                                                                               self.zadaza_shastnaia)

    # функция записи данных моделив две разные базы данных

    def save(self, *args, **kwargs):  # ALL the signature


        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, Polet_perevozka_model)
        super().save(*args, **kwargs)

    class Meta:
        # параметр для изменения параметров  базы
        # данных

        managed = True
        db_table = 'Общие сведенеия о полете'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус полета общий'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ ОБЩИЕ ПОЛЕТЕ'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']

        # определяет совокупность каких столбцов таблицы должны быть
        # уникальными и не повторяться в таблице , можно добавить сюда ключ и будет
        # сурогатный составной ключ
        unique_together = ('renewal_date', 'vremia_nazala', 'reg_nomer')


class Marshrut_model(models.Model):
    polet = models.ForeignKey(Polet_perevozka_model, related_name='marshrut',
                              on_delete=models.CASCADE)
    punkt_1 = models.CharField(max_length=100, verbose_name="Пункт взлета/посадки ")
    marshrut_is_save = models.NullBooleanField(blank=True)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        # managed = True

        db_table = 'Маршрут'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус маршрута'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о маршруте'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']

    def get_absolute_url(self):
        return reverse('detail_marshrut_url', kwargs={'pk': self.id})

    # def get_absolute_url_posadka(self):
    #     return reverse('detail_marshrut_url_posadka', kwargs={'pk': self.id})

    # def get_absolute_url_vzlet(self):
    #     return reverse('detail_marshrut_vzlet', kwargs={'pk': self.id})

    def get_absolute_url_posadka(self):
        return reverse('detail_marshrut_posadka', kwargs={'pk': self.id})

    def get_absolute_url_zagruzka1(self):
        return reverse('detail_marshrut_zagruzka1', kwargs={'pk': self.id})
    def get_absolute_url_vigruzka1(self):
        return reverse('detail_marshrut_vigruzka1', kwargs={'pk': self.id})



    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_absolute_url_1(self):
        return reverse('delete_marshrut_url', kwargs={'pk': self.id})

        # функкция для отображения изменения в шаблоне 'polet_list.html' для этой модели

    def get_absolute_url_2(self):
        return reverse('update_marshrut_url', kwargs={'pk': self.id})


    def get_absolute_url_zagruzka(self):
        return reverse('detail_marshrut_zagruzka', kwargs={'pk': self.id})
    def get_absolute_url_vigruzka(self):
        return reverse('detail_marshrut_vigruzka', kwargs={'pk': self.id})



    # def get_zagruzka(self):
    #     ddd = Marshrut_model.objects.filter(polet_id=self.id)  # подсчитываем количество
    #     # элементов маршрута соответствующей текущей запсис полета
    #     return ddd


    def __str__(self):
        return 'Пункт - {0}'.format(self.punkt_1)

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, Marshrut_model)
            print(gen_id(nomer, Marshrut_model), "Результат функции")
        self.marshrut_is_save = True
        super().save(*args, **kwargs)

    # def get_vzlet_model(self):
    #     ddd = Marshrut_model.objects.filter(polet_id=self.id).count()  # подсчитываем количество
    #     # записей в таблице маршрута по полю /polet_id/ равной текущему /id/ экземплярf
    #     # класса
    #
    #     #marshrut = self.kol_posadok + 1  # ситываем значение количества полетов , оно
    #     # меньше количества точек маршрута на единицу
    #
    #     if marshrut == ddd:
    #         message = "Маршрут заполнен, количество - " + str(ddd)
    #
    #     elif ddd == 0:
    #         message = "Маршрут отсутствует"
    #     else:
    #         message = "Нарушена целосность маршрута, количество -" + str(ddd) + " введено -" + str(marshrut)
    #     return message

# по сведениям о маршруте
class ModelVremiaVzleta(models.Model):
    marshrut = models.OneToOneField(Marshrut_model, related_name='vremiavzleta', on_delete=models.CASCADE)
    renewal_date = models.DateField(default=date.today(), verbose_name="Дата взлета")
    vremia_nazala = models.TimeField(verbose_name="Время взлета")
    vremia_vzleta_is_save = models.NullBooleanField(blank=True)

    def get_absolute_url(self):
        return reverse('detail_vremia_vzleta', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_absolute_url_1(self):
        return reverse('delete_vremia_vzleta', kwargs={'pk': self.id})

        # функкция для отображения изменения в шаблоне 'polet_list.html' для этой модели

    def get_absolute_url_2(self):
        return reverse('update_vremia_vzleta', kwargs={'pk': self.id})

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, ModelVremiaVzleta)
            print(gen_id(nomer, ModelVremiaVzleta), "Результат функции")
        self.vremia_vzleta_is_save = True
        super().save(*args, **kwargs)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        managed = True
        db_table = 'Взлет'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Взлет инфа'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о взлете'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']

    def __str__(self):
        return "%s" % self.marshrut


class Model_vremia_posadki_class(models.Model):
    marshrut = models.OneToOneField(Marshrut_model, related_name='vremia_posadki', on_delete=models.CASCADE)
    renewal_date = models.DateField(default=date.today(), verbose_name="Дата посадка")
    vremia_nazala = models.TimeField(verbose_name="Время посадка")
    vremia_posadki_is_save = models.NullBooleanField(blank=True)

    # функция записи данных моделив две разные базы данных
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, Model_vremia_posadki_class)
        self.vremia_posadki_is_save = True
        super().save(*args, **kwargs)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        managed = True
        db_table = 'посадка'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус сведения о посадке'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о посадке'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']

    def __str__(self):
        return "%s" % self.marshrut

    def get_absolute_url(self):
        return reverse('detail_vremia_posadki', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_absolute_url_1(self):
        return reverse('delete_vremia_posadki', kwargs={'pk': self.id})

        # функкция для отображения изменения в шаблоне 'polet_list.html' для этой модели

    def get_absolute_url_2(self):
        return reverse('update_vremia_posadki', kwargs={'pk': self.id})


class PoputnoOrgani(models.Model):
    polet = models.ForeignKey(Polet_perevozka_model,
                              on_delete=models.CASCADE)
    organ_bezopasnosti = models.CharField(max_length=60, default='6 OAO',
                                          verbose_name="Все орган безопасности безопсопасноси которые перевозяться",
                                          choices=organ)

    # функция записи данных моделив две разные базы данных

    def save(self, *args, **kwargs):  # ALL the signature
        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, PoputnoOrgani)

            # self.organ_bezopasnosti=self.polet.organ_bezopasnosti
        super().save(*args, **kwargs)


    class Meta:
        # параметр для изменения параметров  базы
        # данных
        # managed = True

        db_table = 'Перевезенные ОБ'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус перевезенных'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о ОБ перевезенных'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']

    def get_absolute_url(self):
        return reverse('detail_perevezeno_url', kwargs={'pk': self.id})
    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_absolute_url_1(self):
        return reverse('delete_perevezeno_url', kwargs={'pk': self.id})


    def get_absolute_url_2(self):
        return reverse('update_perevezeno_url', kwargs={'pk': self.id})

    def __str__(self):
        return 'Орган без - {0}'.format(self.organ_bezopasnosti)




''' Класс модели загрузки полета'''
class Model_zagruzka_klass(models.Model):


    marshrut = models.ForeignKey(Marshrut_model, on_delete=models.CASCADE)
    organ_bezopasnosti=models.ForeignKey(PoputnoOrgani, on_delete=models.CASCADE, verbose_name="Орган бнзопасности")
    # organ_bezopasnosti = models.CharField(max_length=60, default=' ДВКР',
    #                                       verbose_name="Орган безопасности ")#choices=organ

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

    def get_absolute_url(self):
        return reverse('detail_zagruzka', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_absolute_url_1(self):
        return reverse('delete_zagruzka', kwargs={'pk': self.id})

        # функкция для отображения изменения в шаблоне 'polet_list.html' для этой модели

    def get_absolute_url_2(self):
        return reverse('update_zagruzka', kwargs={'pk': self.id})

''' Класс модели выгрузки полета'''
class Model_vigruzka_klass(models.Model):

    marshrut = models.ForeignKey(Marshrut_model, on_delete=models.CASCADE)
    organ_bezopasnosti = models.CharField(max_length=60, default=' ДВКР',
                                          verbose_name="Орган безопасности в интересах "
                                                       "которого расходуется лктный ресурс")
    kol_gruza_vigruzeno = models.IntegerField(verbose_name="Количество гуза выгрузили (кг.)")
    kol_passazirov_vigruzeno = models.IntegerField(verbose_name="Количество пассажиров высадили")
    vigruzka_is_save = models.NullBooleanField(default=False)
    def __str__(self):
        # r(ss.vremia_posadki) + '' + str(ss.id + str(   self.organ_bezopasnosti))
        return "%s" % self.marshrut.punkt_1

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, Model_vigruzka_klass)
        self.vigruzka_is_save = True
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

    def get_absolute_url(self):
        return reverse('detail_vigruzka', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_absolute_url_1(self):
        return reverse('delete_vigruzka', kwargs={'pk': self.id})

        # функкция для отображения изменения в шаблоне 'polet_list.html' для этой модели

    def get_absolute_url_2(self):
        return reverse('update_vigruzka', kwargs={'pk': self.id})



#
# class Model_TOB(models.Model):
#
#     marshrut = models.ForeignKey(Marshrut_model, on_delete=models.CASCADE)
#     organ_bezopasnosti = models.CharField(max_length=60, default=' ДВКР',
#                                           verbose_name="Орган безопасности в интересах "
#                                                        "которого расходуется лктный ресурс",
#                                           choices=organ)
#     kol_gruza_vigruzeno = models.IntegerField(verbose_name="Количество гуза выгрузили (кг.)")
#     kol_passazirov_vigruzeno = models.IntegerField(verbose_name="Количество пассажиров высадили")
#     vigruzka_is_save = models.NullBooleanField(blank=True)
#     def __str__(self):
#         # r(ss.vremia_posadki) + '' + str(ss.id + str(   self.organ_bezopasnosti))
#         return "%s" % self.marshrut.punkt_1
#
#     def save(self, *args, **kwargs):  # ALL the signature
#
#         if not self.id:
#             nomer = 121
#             self.id = gen_id(nomer, Model_vigruzka_klass)
#         vigruzka_is_save = models.NullBooleanField(blank=True)
#         super().save(*args, **kwargs)
#
#     class Meta:
#         # параметр для изменения параметров  базы
#         # данных
#         managed = True
#         db_table = 'Выгрузка'
#         # отображение в названиe внутри в таблице админки
#         verbose_name = 'Статус выгрузки'
#         # отображение названия таблицы админки на главной сранице
#         verbose_name_plural = 'СВЕДЕНИЯ ОБЩИЕ, выгрузке'
#         # определяет по каким полям будет осуществляться сортировка
#         ordering = ['id']
#
#     def get_absolute_url(self):
#         return reverse('detail_vigruzka', kwargs={'pk': self.id})
#
#     # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
#     def get_absolute_url_1(self):
#         return reverse('delete_vigruzka', kwargs={'pk': self.id})
#
#         # функкция для отображения изменения в шаблоне 'polet_list.html' для этой модели
#
#     def get_absolute_url_2(self):
#         return reverse('update_vigruzka', kwargs={'pk': self.id})