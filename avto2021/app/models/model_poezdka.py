from datetime import date  # моуль для работы  c датой

from django.db import models
from django.shortcuts import reverse  # модуль реверс , по условному имени возвращает url адрес

from app.data.organ_nomer import ap, zakazshik  # словарь соответствия номера и знапчения отрядов и органов
from app.data.organ_nomer import ap_tekushi, tip_at, nomer_id_ap
from app.id_funkzia import gen_id  # функция генерации пользовательского id
from app.data.organ_nomer import zadaza_plan

# модули для работы с сигналами

# from app.models.model_vremia_poleta import ModelVremiaVzleta
# from app.models.model_vremia_poleta import Model_vremia_vzleta_class, Model_vremia_posadki_class
# модель данных  о текущем полете родительская таблица всех таблиц
# по сведениям о задачах
# zadaza = (
#     ('Перевозка', 'Перевозка органов безопасности'),
#     ('Сводный_план', 'По сводному плану воздушных перевозок'),
# )


class ModelAvTehnik(models.Model):
    ''' Класс модели cписка перевозимых'''

    reg_nomer = models.IntegerField(verbose_name="Регистрационнй номер ВС", )
    av_podrazd = models.CharField(max_length=160,
                                  verbose_name="Авто подразделение (чья по штату)",
                                  choices=ap)
    tip_vs = models.CharField(max_length=160, verbose_name="Тип А/Т", )
    modifikaz = models.CharField(max_length=160, verbose_name="Модификация А/Т", default=None)
    max_kol_passashirov = models.IntegerField(verbose_name="Максимальное количество вмещаемых пассажиров)")
    max_gruz = models.IntegerField(verbose_name="Максимальная загрузка, кг")
    toplivo = models.IntegerField(verbose_name="Расход топлива, кг/час")
    max_dalnost = models.IntegerField(verbose_name="Максимальная дальность, км")
    nalizie = models.BooleanField(default=True, verbose_name="Убрать галочку если авто осутствует в штате")

    # выполняем дополнительное дейссвтие перед сохранением так же можно и
    # перед удалением /def delete(self, using=None, keep_parents=False):/

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:

            self.id = gen_id(nomer_id_ap, ModelAvTehnik)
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

        db_table = 'Cвдения об ато'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус авто'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о ОБ авто'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']
        # unique_together = ('reg_nomer')#'tip_vs',


class ModelVoditel(models.Model):
    ''' Класс модели cписка перевозимых'''
    first_name = models.CharField(max_length=60, verbose_name="Фамилия")
    name = models.CharField(max_length=60, verbose_name="Имя")
    last_name = models.CharField(max_length=60, verbose_name="Отчество")
    klass = models.IntegerField(max_length=60, verbose_name="Класс")

    artivnost = models.BooleanField(default=True, verbose_name="Убрать галочку если водитель осутствует в шате")

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:

            self.id = gen_id(nomer_id_ap, ModelVoditel)
            # self.organ_bezopasnosti=self.polet.organ_bezopasnosti

        super().save(*args, **kwargs)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        # managed = True

        db_table = 'Водитель'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус Водитель'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о Водителе'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']
        unique_together = ('first_name', 'name')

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


class PoezdkaModelAbstract(models.Model):
    '''_Абстрактный класс главной модели полета_'''

    vremia = (
        ('день', 'день!'),
        ('ночь', 'ночь!'),
        ('переход', 'переход (день/ночь)'),
    )
    renewal_date = models.DateField(default=date.today(), verbose_name="Дата")
    vremia_nazala = models.TimeField(verbose_name="Время начала в текущем дне")
    reg_nomer = models.ForeignKey(ModelAvTehnik, verbose_name="Регистрационнй номер авто", on_delete=models.DO_NOTHING)
    av_podrazd = models.CharField(max_length=60,
                                  verbose_name="Авто подразделение выполняевшее задачу",
                                  choices=ap)
    vemia_sutok = models.CharField(max_length=60, default='день',
                                   verbose_name="время суток выполнения задачи",
                                   choices=vremia)
    zakazshik_gl = models.CharField(max_length=60,
                                    verbose_name="Заказчик в интересах "
                                                 "которого расходуется ресурс",
                                    choices=zakazshik)
    voditl = models.ForeignKey(ModelVoditel, verbose_name="ФИО водитель", on_delete=models.DO_NOTHING)
    obshi_nalet = models.DurationField(verbose_name="Общее время поездки")
    kol_posadok = models.IntegerField(verbose_name="Количество поездок")
    toplivo = models.FloatField(verbose_name="Топливо затраченное на выполнение задачи")
    nomer_zadania = models.IntegerField(verbose_name="Номер полетного задания", null=True, blank=True)
    primezanie=models.CharField(max_length=60, verbose_name=" Краткое пояснение например - По учению НАК НАБАТ",
                                null=True, blank=True)

    class Meta:
        abstract = True  # абатрактный класс, в базу не заноситься используется в качестве родителя


class PoezdkaModel(PoezdkaModelAbstract, models.Model):
    '''_класс модели перевозки_'''

    zadaza_shastnaia = models.CharField(default='Межрегион', max_length=60, verbose_name="Задача основная",
                                        choices=zadaza_plan)

    kol_poputo = models.IntegerField(default=1, verbose_name='Общее количество перевозимых заказчиков',
                                     blank=True, null=True)

    # !!!!! БЛОК ФУНКЦИЙ ДЕЙСТВИЙ ДЛЯ ГЛАВНОГО ОКНА /БД ПОЛЕТ/
    def get_detail_poezdka_url(self):  # функция для получения реверса для уточнения (детализации)
        # связка именованного маршрута с  текущим /id/ модели

        return reverse('detail_poezdka_url', kwargs={'pk': self.id})

    def get_delete_poezdka_url(self):  # функция для получения реверса для удаления

        return reverse('delete_poezdka_url', kwargs={'pk': self.id})

    def get_update_poezdka_url(self):  # функция для получения реверса для удаления

        return reverse('update_poezdka_url', kwargs={'pk': self.id})

    def get_detail_poezdka_url2(self):  # функция для получения реверса для уточнения (детализации)
        # связка именованного маршрута с  текущим /id/ модели

        return reverse('detail_polet_add_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА

    # БЛОК ФУНКЦИЙ ДЛЯ ПРОВЕРКИ ЦЕЛОСНОСТИ ВВЕДЕННЫХ ДАННЫХ И ИХ СООТВЕТСТВИЯ ГЛАВНОЙ БД
    # для дополнительного раздела  ввода данных по загрузке разгрузке переход
    # на страницу ввода данных по загрузке
    def get_detail_polet_add_url(self):
        return reverse('detail_polet_add_url', kwargs={'pk': self.id})

        # функция проверки целосности (соответствия маршрута) т.е количество
        # введенных  точек маршрута должно соответствовать количеству поездок +1

    def get_polet_marshrut_url(self):

        ddd = MarshrutModel.objects.filter(pezdka_id=self.id).count()  # подсчитываем количество
        # записей в таблице маршрута по полю /pezdka_id/ равной текущему /id/
        marshrut = self.kol_posadok + 1  # ситываем значение количества поездок , оно
        # меньше количества точек маршрута на единицу
        # если количество введенных значений маршрута равно количеству введенных
        # в главной таблице PoezdkaModel то маршрут заполнен верно
        if marshrut == ddd:
            message = "Маршрут заполнен, количество - " + str(ddd)
        elif ddd == 0:
            message = "Маршрут отсутствует"
        else:
            message = "ВНИМАНИЕ!!!!!!!!!! Нарушена целосность маршрута, текущее -" + str(ddd) + " введено -" + str(
                marshrut)
        return message

    # функция проверки целосности взлета
    def get_polet_vzlet(self):

        ddd = MarshrutModel.objects.filter(pezdka_id=self.id)  # подсчитываем количество
        # точек маршрута соответствующей текущей записи полета (имеющих polet_id равного
        # текущему значению id таблицы PoletModel)
        polet = PoezdkaModel.objects.get(id=self.id)  # запоминаем текущую запись /PoletModel/
        organi_perevezeno = ModelPoputno.objects.filter(pezdka_id=self.id)
        add = []
        for ss in ddd:  # перебираем отобранный список мрашрута по полученному кверисету
            add.append(ss.id)  # айди каждой записи добавляем в созданный список /add /
        nnn = ModelVremiaVzleta.objects.filter(marshrut_id__in=add).count()  # получаем кверисет
        # по условию /marshrut_id/ имеющейся в с писке add и преобразуем вколичесто
        # элементов взлета соответствующих точкам маршрута

        if nnn == polet.kol_posadok:  # если фактическое количество элементов взлета
            # равно введенным значениям то выводим сообщения
            message = "Взлет заполнен, количество - " + str(nnn)
        elif nnn == 0:
            message = "Влет отсутствует"
        else:
            message = "ВНИМАНИЕ!!!!!!!!!! Нарушена целосность взлета, количество -" + str(nnn) + " введено -" + str(
                polet.kol_posadok)
        return message

    # функция проверки целосности посадки
    def get_polet_posadka(self):

        ddd = MarshrutModel.objects.filter(pezdka_id=self.id)  # подсчитываем количество
        # элементов маршрута соответствующей текущей запсис полета
        polet = PoezdkaModel.objects.get(id=self.id)
        add = []
        for ss in ddd:  # перебираем отобранный список мрашрута
            add.append(ss.id)  # айди каждой записи добавляем в созданный список /add /
        nnn = ModelVremiaPosadki.objects.filter(marshrut_id__in=add).count()  #
        if nnn == polet.kol_posadok:
            message = "Посадка заполнена, количество - " + str(nnn)
        elif nnn == 0:
            message = "Посадка отсутствует"
        else:
            message = "ВНИМАНИЕ!!!!!!!!!! Нарушена целосность посадки, текущее -" + str(nnn) + " введено -" + str(
                polet.kol_posadok)
        return message

    # КОНЕЦ БЛОКА ФУНКЦИЙ ПРОВЕРКИ ЦЕЛОСНОСТИ ДАННЫХ

    # Блок для проверки правильности заполнения загрузки, и выгрузки
    def get_zagruzka_vigruzka(self):

        ddd = MarshrutModel.objects.filter(pezdka_id=self.id)  # подсчитываем количество
        # точек маршрута соответствующей текущей записи полета (имеющих polet_id равного
        # текущему значению id таблицы PoletModel)
        perevezen_zakazhiki = ModelPoputno.objects.filter(pezdka_id=self.id)

        add = []  # cписок точек маршрута
        for ss in ddd:  # перебираем отобранный список мрашрута по полученному кверисету
            add.append(ss.id)  # айди каждой записи добавляем в созданный список /add /

        spisok_id_organi = []  # cписок айди перевезенных заказчиков для текущей записи
        for dd in perevezen_zakazhiki:
            spisok_id_organi.append(dd.poputno)

        tekush_zagruzka = ModelZagruzka.objects.filter(marshrut_id__in=add)  # получаем кверисет

        # filter22=ModelZagruzka.objects.filter(organ_bezopasnosti__in=spisok_id_organi)
        tekush_vigruzka = ModelVigruzka.objects.filter(marshrut_id__in=add)

        ss = []
        summa = 0
        summa_gruz = 0
        # проходим по циклу и добаляем в список по каждому органу сумму загрузки
        # груза и пассажиров
        for zz in spisok_id_organi:
            for zagruz in tekush_zagruzka:
                if zz == zagruz.organ_bezopasnosti:

                    if zagruz.kol_passazirov_zagruzeno:
                        summa = summa + zagruz.kol_passazirov_zagruzeno
                    if zagruz.kol_gruza_zagruzeno:
                        summa_gruz = summa_gruz + zagruz.kol_gruza_zagruzeno
                ddd = {"орган": zz, "загружено пассажиров": summa, "груз": summa_gruz}
            ss.append(ddd)
            summa = 0
            summa_gruz = 0

        ss1 = []
        ddd1 = {}
        summa = 0
        summa_gruz = 0
        for zz in spisok_id_organi:
            for vigruzka in tekush_vigruzka:
                if zz == vigruzka.organ_bezopasnosti:
                    summa = summa + vigruzka.kol_passazirov_vigruzeno
                    summa_gruz = summa_gruz + vigruzka.kol_gruza_vigruzeno
                ddd1 = {"орган": zz, "выгружено пассажиров": summa, "груз": summa_gruz}
            ss1.append(ddd1)
            summa = 0
            summa_gruz = 0
        # iter_zagruzka=iter(ss)
        # print("Итератор",next(iter_zagruzka))

        s=0
        # cоздаем 2 словаря куда будем помещать данные несооответствия по загрузке
        # if not
        if not tekush_zagruzka or not tekush_vigruzka:
            nesootvetstvie_guza='Груз не заполнен!!!'
            nesootvetstvie_passazirov="Пассажиры не заполнены!!!"
            print("НИЧЕГО НЕТ")
        else:
            nesootvetstvie_guza=[]
            nesootvetstvie_passazirov = []
            print("есть данные")
        # создаем цикл по списку загрузки и разрузки
        for zz in ss:
            for nn in ss1:
                try:
                    # сравниваем если в словаре загруки и разгрузки
                    # заказчики одинаковые по разнице значений одинаковых
                    # ключей делаем вывод о правильности ввода данных,
                    if zz.get('орган')==nn.get('орган'):
                        rasnost_passazir = zz.get('загружено пассажиров') - nn.get("выгружено пассажиров")
                        rasnost_gruz = zz.get('груз') - nn.get("груз")
                        # если разность не равна 0 то создаем словарь ошибки и добавляем егов список
                        if rasnost_passazir!=0:
                            df1 = {'орган': zz.get('орган'), 'несоответствие пасажиров': rasnost_passazir}
                            # при наличие разности добавляем словарь ошибки
                            nesootvetstvie_passazirov.append(df1)
                        # else:
                        #     nesootvetstvie_passazirov="Пассажиры заполнены"
                        if rasnost_gruz!=0:
                            df2 = {'орган': zz.get('орган'), 'несоответствие груза': rasnost_gruz}
                            nesootvetstvie_guza.append(df2)
                        # else:
                        #     nesootvetstvie_guza="Груз заполнен"

                        break
                except:
                    pass
        if not nesootvetstvie_guza:
          
            nesootvetstvie_guza="Груз заполнен+"
        if not nesootvetstvie_passazirov:
            nesootvetstvie_passazirov="Пасажиры заполнен+"

        return nesootvetstvie_passazirov, nesootvetstvie_guza,ss,ss1
    def __str__(self):
        return 'АП - {0}, Дата - {1}, Время - {2}, Номер - {3} , Основная задача - {4}'.format(self.av_podrazd,
                                                                                               self.renewal_date,
                                                                                               self.vremia_nazala,
                                                                                               self.reg_nomer,
                                                                                               self.zadaza_shastnaia)

    # переопределяем функцию записи для генерации пользовательского id
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:

            self.id = gen_id(nomer_id_ap, PoezdkaModel)

        super().save(*args, **kwargs)

    class Meta:

        # параметр для изменения параметров  базы
        # данных

        managed = True
        db_table = 'Общие сведенеия о поездке'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус поездки общий'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ ОБЩИЕ ПОЕздке'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']

        # определяет совокупность каких столбцов таблицы должны быть
        # уникальными и не повторяться в таблице , можно добавить сюда ключ и будет
        # сурогатный составной ключ
        unique_together = ('renewal_date', 'vremia_nazala', 'reg_nomer')


# класс для сбора сведений об перевозимых ТОБ
class ModelPoputno(models.Model):
    ''' Класс модели cписка перевозимых'''
    pezdka = models.ForeignKey(PoezdkaModel,
                               on_delete=models.CASCADE, verbose_name="АП выполняющее задачу")
    poputno = models.CharField(max_length=60,
                               verbose_name=" Заказчики которые перевозиться",
                               choices=zakazshik)

    kol_gruza_zagruzeno = models.IntegerField(verbose_name="Количество гуза (кг.)", blank=True, default=0)
    kol_passazirov_zagruzeno = models.IntegerField(verbose_name="Количество пассажиров", blank=True, default=0)

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:

            self.id = gen_id(nomer_id_ap, ModelPoputno)
            # self.organ_bezopasnosti=self.polet.organ_bezopasnosti
        super().save(*args, **kwargs)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        # managed = True

        db_table = 'Перевезенные клиенты'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус перевезенных'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ  ОБ перевезенных'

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
        return '{0}'.format(self.poputno)


# КЛАСС БД МАРШРУТА ПОЛЕТА
class MarshrutModel(models.Model):
    pezdka = models.ForeignKey(PoezdkaModel,
                               on_delete=models.CASCADE, verbose_name="АП выполняющее задачу")
    punkt = models.CharField(max_length=100, verbose_name="Пункт выезда/приезда ")

    # marshrut_is_save = models.NullBooleanField(blank=True)
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:

            self.id = gen_id(nomer_id_ap, MarshrutModel)
            # self.organ_bezopasnosti=self.polet.organ_bezopasnosti
        super().save(*args, **kwargs)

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
        # ВЗЛЕТА, ПОСАДКИ, ЗАГРУЗКИ И ВЫЗГРУЗКИ
        # функция для перехода на страницу изменения времени взлета по текущему айди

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
        return '{0}'.format(self.punkt)


# по сведениям о времни взлета
class ModelVremiaVzleta(models.Model):
    marshrut = models.OneToOneField(MarshrutModel, on_delete=models.CASCADE, verbose_name="Точка маршрута")
    renewal_date = models.DateField(default=date.today(), verbose_name="Дата выезда из точки")
    vremia_nazala = models.TimeField(verbose_name="Время выездп")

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

            self.id = gen_id(nomer_id_ap, ModelVremiaVzleta)
        super().save(*args, **kwargs)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        managed = True
        db_table = 'ВЫЕЗД'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Выезд инфа'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о выезде'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']

    def __str__(self):
        return "%s" % self.marshrut


class ModelVremiaPosadki(models.Model):
    marshrut = models.OneToOneField(MarshrutModel, on_delete=models.CASCADE, verbose_name="Точка маршрута")
    renewal_date = models.DateField(default=date.today(), verbose_name="Дата прибытия в точку")
    vremia_nazala = models.TimeField(verbose_name="Время прибытия")

    # vremia_posadki_is_save = models.NullBooleanField(blank=True)

    # функция записи данных моделив две разные базы данных
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:

            self.id = gen_id(nomer_id_ap, ModelVremiaPosadki)
        # self.vremia_posadki_is_save = True
        super().save(*args, **kwargs)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        managed = True
        db_table = 'ПРИБЫТИЕ'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус сведения о прибытие'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о прибытии'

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


class ModelZagruzka(models.Model):
    ''' Класс модели загрузки полета'''

    marshrut = models.ForeignKey(MarshrutModel, on_delete=models.CASCADE, verbose_name="тЕКУЩАЯ ТОЧКА")
    organ_bezopasnosti = models.CharField(max_length=60, default=' ДВКР',
                                          verbose_name="Орган безопасности в интересах "
                                                       "которого расходуется лктный ресурс")

    kol_gruza_zagruzeno = models.IntegerField(verbose_name="Количество гуза загрузили (кг.)", blank=True, default=0)
    kol_passazirov_zagruzeno = models.IntegerField(verbose_name="Количество пассажиров загрузили", blank=True,
                                                   default=0)

    # zagruzka_is_save = models.NullBooleanField(blank=True)

    def __str__(self):
        return 'маршрут - {0},  {1}, груз - {2}, пассажиры - {3} '.format(self.marshrut,
                                                                          self.organ_bezopasnosti,
                                                                          self.kol_gruza_zagruzeno,
                                                                          self.kol_passazirov_zagruzeno)

    def save(self, *args, **kwargs):  # ALL the signature
        if not self.id:
            self.id = gen_id(nomer_id_ap, ModelZagruzka)
        super().save(*args, **kwargs)
    # Переопределяем метод для удаления (вычитания)значений загрузки из
    # таблицы ModelPoputno
    def delete(self, using=None, keep_parents=False):
        # БЛОК УДАЛЕНИЯ ЗНАЧЕНИЙ ИЗ ТАБЛИЦЫ ModelPoputno
        ddd = MarshrutModel.objects.get(id=self.marshrut_id)  # кверисет
        # точек маршрута соответствующей текущей записи загрузка
        perevezen_zakazhiki = ModelPoputno.objects.filter(pezdka_id=ddd.pezdka_id)# кверисет
        # текущего списка заказчиков
        # цикл по кверисету текущего спи ска заказчико
        for sort in perevezen_zakazhiki:
            # если  текщее значения кверизет /sort/ равно зачению удаляемому
            # тоесть выбираем занчения с одинаковым значение заказчиков
            if sort.poputno == self.organ_bezopasnosti:
                # из таблицы  /ModelPoputno/ от общего значения груза и пассажиров
                # отнимаем удаляемое значени и записываем
                try:
                    sort.kol_passazirov_zagruzeno = sort.kol_passazirov_zagruzeno-self.kol_passazirov_zagruzeno
                    sort.kol_gruza_zagruzeno = sort.kol_gruza_zagruzeno-self.kol_gruza_zagruzeno
                except:
                    pass
                sort.save()
        # КОНЕЦ БЛОКА
        super().delete(using=using)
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
    kol_gruza_vigruzeno = models.IntegerField(verbose_name="Количество гуза выгрузили (кг.)", blank=True, default=0)
    kol_passazirov_vigruzeno = models.IntegerField(verbose_name="Количество пассажиров высадили", blank=True, default=0)

    # vigruzka_is_save = models.NullBooleanField(blank=True)
    def __str__(self):
        # r(ss.vremia_posadki) + '' + str(ss.id + str(   self.organ_bezopasnosti))
        return "%s" % self.marshrut.punkt

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:

            self.id = gen_id(nomer_id_ap, ModelVigruzka)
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


class ModelResursTOB(models.Model):
    ''' Класс модели '''

    zakazshik = models.CharField(max_length=60,
                                 verbose_name=" Заказчики ресурса",
                                 choices=zakazshik)
    tip_vs = models.CharField(max_length=160, verbose_name="Тип техники", choices=tip_at)

    # , choices = ModelAvTehnik.objects.filter(av_podrazd=ap_tekushi)
    av_podrazd = models.CharField(max_length=160,
                                  verbose_name="Подразделение (выполняющее задачу)",
                                  default=ap_tekushi)

    renewal_date = models.DateField(default=date.today(), verbose_name="В каком году запланировано")

    zadaza_shastnaia = models.CharField(default='Межрегион', max_length=60, verbose_name="Задача основная",
                                        choices=zadaza_plan)
    zaplanirovan_nalet = models.DurationField(verbose_name="Запланированный ресурc в часах")
    resurs_izrashodovan=models.DurationField(verbose_name="израсходован ресурс ресурc в часах")
    zaplanirovano_toplivo=models.FloatField(verbose_name="Запланированный топливо в тоннах")
    izrashodovan_toplivo=models.FloatField(verbose_name="Текущий расход топлива в тоннах")

    # выполняем дополнительное дейссвтие перед сохранением так же можно и
    # перед удалением /def delete(self, using=None, keep_parents=False):/

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:

            self.id = gen_id(nomer_id_ap, ModelResursTOB)
        super().save(*args, **kwargs)

    # БЛОК ФУНКЦИЙ ДЛЯ ДЕЙСТВИЙ С ЭЛЕМЕНТАМИ БД О ТОБ
    def get_detail_resurs_url(self):
        return reverse('detail_resurs_url', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_delete_resurs_url(self):
        return reverse('delete_resurs_url', kwargs={'pk': self.id})

    def get_update_resurs_url(self):
        return reverse('update_resurs_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА

    def __str__(self):
        return 'Заказчик - {0}, Тип - {1}, Ресурс - {2}'.format(self.zakazshik, self.tip_vs, self.zaplanirovan_nalet)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        # managed = True

        db_table = 'Cвдения об ресурсе'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус ресурса'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о ресурсе'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']
        # unique_together = ('reg_nomer')#'tip_vs',
        unique_together = ('zakazshik', 'zadaza_shastnaia')