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


class ModelAvTehnik(models.Model):
    ''' Класс модели cписка перевозимых'''

    reg_nomer = models.IntegerField(verbose_name="Регистрационнй номер ВС", )
    av_podrazd = models.CharField(max_length=160,
                                  verbose_name="Авиационное подразделение (чья по штату)",
                                  choices=ap)
    tip_vs = models.CharField(max_length=160, verbose_name="Тип А/Т", )
    max_kol_passashirov = models.IntegerField(verbose_name="Максимальное количество вмещаемых пассажиров)")
    max_gruz = models.IntegerField(verbose_name="Максимальная загрузка, кг")
    toplivo = models.IntegerField(verbose_name="Расход топлива, кг/час")
    max_dalnost = models.IntegerField(verbose_name="Максимальная дальность, км")
    nalizie=models.BooleanField(default=True, verbose_name="Убрать галочку если A/Т осутствует в штате")
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, ModelAvTehnik)
            # self.organ_bezopasnosti=self.polet.organ_bezopasnosti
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
        return 'Рег. номер - {0}, Тип - {1}'.format(self.reg_nomer, self.tip_vs)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        # managed = True

        db_table = 'Cвдения об АТ'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус АТ'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о ОБ АТ'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']
        # unique_together = ('reg_nomer')#'tip_vs',


class ModelKVS(models.Model):
    ''' Класс модели cписка перевозимых'''
    first_name = models.CharField(max_length=60, verbose_name="Фамилия")
    name = models.CharField(max_length=60, verbose_name="Имя")
    last_name = models.CharField(max_length=60, verbose_name="Отчество")
    pozivnoi = models.CharField(max_length=60, verbose_name="Позывной")
    klass = models.IntegerField(max_length=60, verbose_name="Класс")
    min_den = models.CharField(max_length=60, verbose_name="Минимум день")

    min_nosh = models.CharField(max_length=60, verbose_name="Минимум день")
    artivnost = models.BooleanField(default=True, verbose_name="Убрать галочку если КВС осутствует в шате")
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, ModelKVS)
            # self.organ_bezopasnosti=self.polet.organ_bezopasnosti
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
        unique_together = ('first_name', 'name')  # , 'pozivnoi'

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


class PoletModelAbstract(models.Model):
    '''_Абстрактный класс главной модели полета_'''

    vremia = (
        ('день', 'день!'),
        ('ночь', 'ночь!'),
        ('переход', 'переход (день/ночь)'),
    )
    renewal_date = models.DateField(default=date.today(), verbose_name="Дата")
    vremia_nazala = models.TimeField(verbose_name="Время начала в текущем дне")
    reg_nomer = models.ForeignKey(ModelAvTehnik, verbose_name="Регистрационнй номер ВС", on_delete=models.DO_NOTHING)
    av_podrazd = models.CharField(max_length=60, default='1 OAO',
                                  verbose_name="Авиационное подразделение выполняевшее задачу",
                                  choices=ap)
    vemia_sutok = models.CharField(max_length=60, default='день',
                                   verbose_name="время суток выполнения задачи",
                                   choices=vremia)
    organ_bezopasnosti = models.CharField(max_length=60, default='5 OAO',
                                          verbose_name="Орган безопасности в интересах "
                                                       "которого расходуется лктный ресурс",
                                          choices=organ)
    kvs = models.ForeignKey(ModelKVS, verbose_name="Командир ВС", on_delete=models.DO_NOTHING)
    obshi_nalet = models.TimeField(verbose_name="Общий налет")
    kol_posadok = models.IntegerField(verbose_name="Количество полетов")
    toplivo = models.FloatField(verbose_name="Топливо затраченное на выполнение задачи")

    class Meta:
        abstract = True  # абатрактный класс, в базу не заноситься используется в качестве родителя


class PoletModel(PoletModelAbstract, models.Model):
    '''_класс модели воздушной перевозки_'''

    zadaza_shastnaia = models.CharField(default='Межрегион', max_length=60, verbose_name="Задача основная",
                                        choices=zadaza)
    poputno = models.BooleanField(verbose_name="Перевозка попутным рейсом (да или нет)")
    kol_poputo_organov = models.IntegerField(default=1, verbose_name='Общее количество перевозимых органов безоасности',
                                             blank=True, null=True)

    # !!!!! БЛОК ФУНКЦИЙ ДЕЙСТВИЙ ДЛЯ ГЛАВНОГО ОКНА /БД ПОЛЕТ/
    def get_detail_polet_url(self):  # функция для получения реверса для уточнения (детализации)
        # связка именованного маршрута с  текущим /id/ модели

        return reverse('detail_polet_url', kwargs={'pk': self.id})

    def get_delete_polet_url(self):  # функция для получения реверса для удаления

        return reverse('delete_polet_url', kwargs={'pk': self.id})

    def get_update_polet_url(self):  # функция для получения реверса для удаления

        return reverse('update_polet_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА

    # БЛОК ФУНКЦИЙ ДЛЯ ПРОВЕРКИ ЦЕЛОСНОСТИ ВВЕДЕННЫХ ДАННЫХ И ИХ СООТВЕТСТВИЯ ГЛАВНОЙ БД
    # для дополнительного раздела  ввода данных по загрузке разгрузке переход
    # на страницу ввода данных по загрузке
    def get_detail_polet_add_url(self):
        return reverse('detail_polet_add_url', kwargs={'pk': self.id})

    # функция проверки целосности (соответствия маршрута) т.е количество
    # введенных  точек маршрута должно соответствовать количеству полето +1
    def get_polet_marshrut_url(self):

        ddd = MarshrutModel.objects.filter(polet_id=self.id).count()  # подсчитываем количество
        # записей в таблице маршрута по полю /polet_id/ равной текущему /id/ экземплярf
        # класса
        marshrut = self.kol_posadok + 1  # ситываем значение количества полетов , оно
        # меньше количества точек маршрута на единицу
        if marshrut == ddd:
            message = "Маршрут заполнен, количество - " + str(ddd)
        elif ddd == 0:
            message = "Маршрут отсутствует"
        else:
            message = "ВНИМАНИЕ!!!!!!!!!! Нарушена целосность маршрута, количество -" + str(ddd) + " введено -" + str(
                marshrut)
        return message

    # функция проверки целосности (соответствия времени) т.е количество
    # введенных  точек взлета должно соответствовать количеству полетов +1
    def get_polet_vzlet(self):

        ddd = MarshrutModel.objects.filter(polet_id=self.id)  # подсчитываем количество
        # точек маршрута соответствующей текущей записи полета (имеющих polet_id равного
        # текущему значению id таблицы PoletModel)
        polet = PoletModel.objects.get(id=self.id)  # запоминаем текущую запись /PoletModel/
        add = []
        for ss in ddd:  # перебираем отобранный список мрашрута по полученному кверисету
            add.append(ss.id)  # айди каждой записи добавляем в созданный список /add /
        nnn = ModelVremiaVzleta.objects.filter(marshrut_id__in=add).count()  # получаем кверисет
        # по условию /marshrut_id/ имеющейся в с писке add и преобразуем вколичесто
        # элементов взлета соответствующих точкам маршрута

        print(nnn, "--+++++++", polet.id)
        if nnn == polet.kol_posadok:  # если фактическое количество элементов взлета
            # равно введенным значениям то выводим сообщения
            message = "Взлет заполнен, количество - " + str(nnn)
        elif nnn == 0:
            message = "Влет отсутствует"
        else:
            message = "ВНИМАНИЕ!!!!!!!!!! Нарушена целосность взлета, количество -" + str(nnn) + " введено -" + str(
                polet.kol_posadok)
        return message

    # функция проверки целосности (соответствия времени) т.е количество
    # введенных  точек посадки должно соответствовать количеству полетов +1
    def get_polet_posadka(self):

        ddd = MarshrutModel.objects.filter(polet_id=self.id)  # подсчитываем количество
        # элементов маршрута соответствующей текущей запсис полета
        polet = PoletModel.objects.get(id=self.id)

        add = []
        for ss in ddd:  # перебираем отобранный список мрашрута
            add.append(ss.id)  # айди каждой записи добавляем в созданный список /add /

        nnn = ModelVremiaPosadki.objects.filter(marshrut_id__in=add).count()  #

        print(nnn, "--+++++++", polet.id)
        if nnn == polet.kol_posadok:
            message = "Посадка заполнена, количество - " + str(nnn)
        elif nnn == 0:
            message = "Посадка отсутствует"
        else:
            message = "ВНИМАНИЕ!!!!!!!!!! Нарушена целосность посадки, количество -" + str(nnn) + " введено -" + str(
                polet.kol_posadok)

        return message

    # КОНЕЦ БЛОКА ФУНКЦИЙ ПРОВЕРКИ ЦЕЛОСНОСТИ ДАННЫХ

    def __str__(self):
        return 'АП - {0}, Дата - {1}, Время - {2}, Номер - {3} , Основная задача - {4}'.format(self.av_podrazd,
                                                                                               self.renewal_date,
                                                                                               self.vremia_nazala,
                                                                                               self.reg_nomer,
                                                                                               self.zadaza_shastnaia)

    # переопределяем функцию записи для генерации пользовательского id
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121  # условный номер АП 120-основной отряд 121- агоб
            self.id = gen_id(nomer, PoletModel)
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


# КЛАСС БД МАРШРУТА ПОЛЕТА
class MarshrutModel(models.Model):
    polet = models.ForeignKey(PoletModel,
                              on_delete=models.CASCADE, verbose_name="АП выполняющее задачу")
    punkt = models.CharField(max_length=100, verbose_name="Пункт взлета/посадки ")

    # marshrut_is_save = models.NullBooleanField(blank=True)

    class Meta:
        default_related_name = 'marshrut'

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

    # БЛОК ФУНКЦИЙ ДЛЯ ДЕЙСТВИЙ С ЭЛЕМЕНАМИ МАРШРУТА
    def get_detail_marshrut_url(self):  # получение id для функции уточнения
        return reverse('detail_marshrut_url', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_delete_marshrut_url(self):
        return reverse('delete_marshrut_url', kwargs={'pk': self.id})

    # Функция изменения данных о маршруте
    def get_update_marshrut_url(self):
        return reverse('update_marshrut_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА ФУНКЦИЙ ДЕЙСТВИЙ С МАРШРУТОМ

    # БЛОК ФУНКЦИЙ ДЛЯ ПЕРЕХОДА СО СТРАНИЦЫ ДЕТАЛИЗАЦИИ ПОЛЕТА
    # НА СООТВЕТСВУЮЩИЕ СТРАНИЦЫ РЕДАКТИРОВАНИЯ ЭЛЕМЕНТОВ
    # ВЗЛЕТА, ПОСАДКИ, ЗАГРУЗКИ И ВЫЗГРУЗКИ
    # функция для перехода на страницу изменения времени взлета по текущему айди
    def get_detail_marshrut_vzlet_url(self):
        return reverse('detail_marshrut_vzlet_url', kwargs={'pk': self.id})

    def get_detail_marshrut_posadka_url(self):
        return reverse('detail_marshrut_posadka_url', kwargs={'pk': self.id})

    def get_detail_zagruzka_url(self):
        return reverse('detail_marshrut_zagruzka_url', kwargs={'pk': self.id})

    def get_detail_vigruzka_url(self):
        return reverse('detail_marshrut_vigruzka_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА

    # БЛОК ФУНКЦИЙ ВВОДА ДАННЫХ О ЗАГРУЗКЕ И ВЫГРУЗКЕ ДЛЯ СООТВЕТСВУЮЩИХ
    # ТЕКУЩИХ ЗАПИСЕЙ (ПОЛУЧАЕМ ТЕКУЩЕЕ АЙДИ ИЗ УРЛА)
    def get_add_zagruzka_url(self):
        return reverse('add_marshrut_zagruzka_url', kwargs={'pk': self.id})

    def get_add_vigruzka_url(self):
        return reverse('add_marshrut_vigruzka_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА

    def get_views_zagruska(self):

        zagruzka_vews = ModelZagruzka.objects.filter(id=self.id)
        if zagruzka_vews == 0:
            message = "Загрузка отсутствует"
        else:

            message = "загружено" + zagruzka_vews
        return message

    # функция проверки целосности (соответствия времени) т.е количество
    # введенных  точек взлета должно соответствовать количеству полетов +1

    # Функция для форматирования даных модели в удобной форме
    def __str__(self):
        return 'Пункт - {0}'.format(self.punkt)

    # функция переопределения функции записи для создания автоматичекого ади
    # пользователя по индивидуальному алгоритму
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, MarshrutModel)
        # self.marshrut_is_save = True
        super().save(*args, **kwargs)


# по сведениям о времни взлета
class ModelVremiaVzleta(models.Model):
    marshrut = models.OneToOneField(MarshrutModel, on_delete=models.CASCADE)
    renewal_date = models.DateField(default=date.today(), verbose_name="Дата взлета")
    vremia_nazala = models.TimeField(verbose_name="Время взлета")

    # vremia_vzleta_is_save = models.NullBooleanField(blank=True)

    # БЛОК ФУНКЦИЙ ДЛЯ ДЕЙСТВИЙ С ЭЛЕМЕНТАМИ БД ВЗЛЕТА
    # функция для получения айди из урла
    def get_detail_vremia_vzleta_url(self):
        return reverse('detail_vremia_vzleta_url', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_delete_vremia_vzleta_url(self):
        return reverse('delete_vremia_vzleta_url', kwargs={'pk': self.id})
        # функкция для отображения изменения в шаблоне 'polet_list.html' для этой модели

    def get_update_vremia_vzleta_url(self):
        return reverse('update_vremia_vzleta_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, ModelVremiaVzleta)
            print(gen_id(nomer, ModelVremiaVzleta), "Результат функции")
        # self.vremia_vzleta_is_save = True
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


class ModelVremiaPosadki(models.Model):
    marshrut = models.OneToOneField(MarshrutModel, on_delete=models.CASCADE)
    renewal_date = models.DateField(default=date.today(), verbose_name="Дата посадка")
    vremia_nazala = models.TimeField(verbose_name="Время посадка")

    # vremia_posadki_is_save = models.NullBooleanField(blank=True)

    # функция записи данных моделив две разные базы данных
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, ModelVremiaPosadki)
        # self.vremia_posadki_is_save = True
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

    # БЛОК ФУНКЦИЙ ДЛЯ ДЕЙСТВИЙ С ЭЛЕМЕНТАМИ БД ПОСАДКИ
    def get_detail_vremia_posadki_url(self):
        return reverse('detail_vremia_posadki_url', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_delete_vremia_posadki_url(self):
        return reverse('delete_vremia_posadki_url', kwargs={'pk': self.id})
        # функкция для отображения изменения в шаблоне 'polet_list.html' для этой модели

    def get_update_vremia_posadki_url(self):
        return reverse('update_vremia_posadki_url', kwargs={'pk': self.id})
    # КОНЕЦ БЛОКА


# класс для сбора сведений об перевозимых ТОБ
class ModelPoputnoOrgani(models.Model):
    ''' Класс модели cписка перевозимых'''
    polet = models.ForeignKey(PoletModel,
                              on_delete=models.CASCADE, verbose_name="АП выполняющее задачу")
    organ_bezopasnosti = models.CharField(max_length=60, default='6 OAO',
                                          verbose_name="Орган безопасности безопасноси который перевозиться",
                                          choices=organ)



    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, ModelPoputnoOrgani)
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

    # БЛОК ФУНКЦИЙ ДЛЯ ДЕЙСТВИЙ С ЭЛЕМЕНТАМИ БД О ТОБ
    def get_detail_perevezeno_url(self):
        return reverse('detail_perevezeno_url', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_delete_perevezeno_url(self):
        return reverse('delete_perevezeno_url', kwargs={'pk': self.id})

    def get_update_perevezeno_url(self):
        return reverse('update_perevezeno_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА
    def __str__(self):
        return 'орган - {0}'.format(self.organ_bezopasnosti)



class ModelZagruzka(models.Model):
    ''' Класс модели загрузки полета'''

    marshrut = models.ForeignKey(MarshrutModel, on_delete=models.CASCADE)
    organ_bezopasnosti = models.ForeignKey(ModelPoputnoOrgani, on_delete=models.CASCADE,
                                           verbose_name="Орган бнзопасности")

    kol_gruza_zagruzeno = models.IntegerField(verbose_name="Количество гуза загрузили (кг.)")
    kol_passazirov_zagruzeno = models.IntegerField(verbose_name="Количество пассажиров загрузили")

    # zagruzka_is_save = models.NullBooleanField(blank=True)

    def __str__(self):
        return 'маршрут - {0},  орган - {1}, груз - {2}, пассажиры - {3} '.format(self.marshrut,
                                                                                  self.organ_bezopasnosti,
                                                                                  self.kol_gruza_zagruzeno,
                                                                                  self.kol_passazirov_zagruzeno)

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, ModelZagruzka)
        # self.zagruzka_is_save = True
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

    # БЛОК ФУНКЦИЙ ДЛЯ ДЕЙСТВИЙ С ЭЛЕМЕНТАМИ БД О ЗАГРУЗКЕ
    def get_detail_zagruzka_url(self):
        return reverse('detail_zagruzka_url', kwargs={'pk': self.id})

    def get_delete_zagruzka_url(self):
        return reverse('delete_zagruzka_url', kwargs={'pk': self.id})

    def get_update_zagruzka_url(self):
        return reverse('update_zagruzka_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА

    def get_views_zagruska(self):

        zagruzka_vews = ModelZagruzka.objects.filter(id=self.id)
        if zagruzka_vews == 0:
            message = "Загрузка отсутствует"
        else:

            message = "загружено" + zagruzka_vews
        return message


''' Класс модели выгрузки полета'''


class ModelVigruzka(models.Model):
    marshrut = models.ForeignKey(MarshrutModel, on_delete=models.CASCADE)
    organ_bezopasnosti = models.CharField(max_length=60, default=' ДВКР',
                                          verbose_name="Орган безопасности в интересах "
                                                       "которого расходуется лктный ресурс")
    kol_gruza_vigruzeno = models.IntegerField(verbose_name="Количество гуза выгрузили (кг.)")
    kol_passazirov_vigruzeno = models.IntegerField(verbose_name="Количество пассажиров высадили")

    # vigruzka_is_save = models.NullBooleanField(blank=True)
    def __str__(self):
        # r(ss.vremia_posadki) + '' + str(ss.id + str(   self.organ_bezopasnosti))
        return "%s" % self.marshrut.punkt

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, ModelVigruzka)
        # vigruzka_is_save = models.NullBooleanField(blank=True)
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

    # БЛОК ФУНКЦИЙ ДЛЯ ДЕЙСТВИЙ С ЭЛЕМЕНТАМИ БД О ВЫГРУЗКЕ
    def get_detail_vigruzka_url(self):
        return reverse('detail_vigruzka_url', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_delete_vigruzka_url(self):
        return reverse('delete_vigruzka_url', kwargs={'pk': self.id})

    def get_update_vigruzka_url(self):
        return reverse('update_vigruzka_url', kwargs={'pk': self.id})
    #   КОНЕЦ БЛОКА
