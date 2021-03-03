from datetime import date  # моуль для работы  c датой

from django.db import models
from django.shortcuts import reverse  # модуль реверс , по условному имени возвращает url адрес

from app.id_funkzia import gen_id  # функция генерации пользовательского id
from app.settings_proekt.organ_nomer import ap, organ  # словарь соответствия номера и знапчения отрядов и органов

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
    kol_posadok = models.IntegerField(verbose_name="Количество посадок")

    class Meta:
        abstract = True  # абатрактный класс, в базу не заноситься используется в качестве родителя


class Polet_perevozka_model(Polet_model, models.Model):
    '''_класс модели воздушной перевозки_'''
    poputno = models.BooleanField(verbose_name="Перевозка попутным рейсом (да или нет)")
    kol_poputo_organov = models.IntegerField(verbose_name='Количество органов безоасности перевозимых попутно')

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

    def __str__(self):
        return 'АП - {0}, Дата - {1}, Время - {2}, Номер - {3} , Основная задача - {4}'.format(self.av_podrazd,
                                                                                               self.renewal_date,
                                                                                               self.vremia_nazala,
                                                                                               self.reg_nomer,
                                                                                               self.zadaza_shastnaia)

    # функция записи данных моделив две разные базы данных
    # функция записи данных моделив две разные базы данных
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, Polet_perevozka_model)
            print(gen_id(nomer, Polet_perevozka_model), "Результат функции")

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
    polet = models.ForeignKey(Polet_perevozka_model,
                               related_name='modules',
                               on_delete=models.CASCADE)
    punkt_1 = models.CharField(max_length=100, blank=True, verbose_name="Пункт взлета/посадки ")
    marshrut_is_save = models.NullBooleanField(blank=True)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        #managed = True

        db_table = 'Маршрут'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус маршрута'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о маршруте'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']
    def get_absolute_url(self):
        return reverse('detail_marshrut_url', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_absolute_url_1(self):
        return reverse('delete_marshrut_url', kwargs={'pk': self.id})

        # функкция для отображения изменения в шаблоне 'polet_list.html' для этой модели

    def get_absolute_url_2(self):
        return reverse('update_marshrut_url', kwargs={'pk': self.id})

    def __str__(self):
        #
        return "Пункт маршрута %s" % (self.punkt_1)
    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            nomer = 121
            self.id = gen_id(nomer, Marshrut_model)
            print(gen_id(nomer, Marshrut_model), "Результат функции")
        self.marshrut_is_save = True
        super().save(*args, **kwargs)

# class Nalizie_model(models.Model):
#     polet = models.ForeignKey(Polet_perevozka_model,
#                               related_name='modules',
#                               on_delete=models.CASCADE)
#     marshrut_is_save = models.BooleanField(default=False)
#     vremia_vzleta_is_save = models.BooleanField(default=False)
#     vremia_posadki_is_save = models.BooleanField(default=False)
#     zagruzka_is_save=models.BooleanField(default=False)
#     vigruzka_is_save=models.BooleanField(default=False)
#     def save(self, *args, **kwargs):  # ALL the signature
#
#         if not self.id:
#             nomer = 121
#             self.id = gen_id(nomer, Marshrut_model)
#             print(gen_id(nomer, Marshrut_model), "Результат функции")
#
#         super().save(*args, **kwargs)
#


