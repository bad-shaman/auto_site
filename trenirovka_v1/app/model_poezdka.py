from django.db import models
from django.shortcuts import reverse
from app.id_funkzia import gen_id


# функция генерации id ПУТЕМ ДОБАВЛЕНИЯ К НОМЕРУ  2083 В КОНЦЕ
# СЧЕТЧИКА  НАПРИМЕР 20831  2083   И КОНЦЕ ДОБАВЛЯЕМ
# АВТОИНКРЕМЕНТ


kov_marsh = None
num=0





class poezdka(models.Model):

    av_par = (
        ('1_park', '1 автопарк (Воронеж)'),
        ('2_park', '2 автопарк (Белгород)'),
        ('3_park', '3 автопарк (Ставрополь)'),
        ('4_park', '4 автопарк (Волгоград)')

    )
    organ = (
        ('Атормет', 'ПАО Атормет'),
        ('Роскосмос', 'ПАО Роскосмос'),
        ('Сельхозпром', 'ПАО Сельхозпром'),
        ('Теле-2', 'ПАО Теле-2'),

    )
    vremia = (
        ('день', 'день!'),
        ('ночь', 'ночь'),
        ('переход', 'переход (день/ночь)'),
    )
    zadaza1 = (
        ('personal', 'Доставка персонала'),
        ('gruz', 'Доставка груза'),
        ('spezial', 'Доставка спец. оборудования'),
    )

    id = models.IntegerField(primary_key=True, verbose_name="Ключ", )

    renewal_date = models.DateField(verbose_name="Дата поездки")
    vremia_nazala = models.TimeField(verbose_name="Время начала выезда")
    reg_nomer = models.IntegerField(verbose_name="Регистрационнй номер ТС")
    # renewal_date = models.CharField(max_length=60, verbose_name="Дата")  # дата вылета

    av_park = models.CharField(max_length=60, default='1 автопарк (Воронеж)',
                               verbose_name="Автопарк выполнявший задачу",
                               choices=av_par)

    voditel = models.CharField(default='Зюзюкин', max_length=60, verbose_name="водитель ТС")

    zadaza_shastnaia = models.CharField(default='Транспортные', max_length=60, verbose_name="Задача основная",
                                        choices=zadaza1)
    zakazic = models.CharField(max_length=60,
                               verbose_name="Заказчик в интересах "
                                            "которого выполняется заказ",
                               choices=organ)

    obshi_vremia_poezki = models.TimeField(verbose_name="Общий время затраченное на поездку")
    kol_uzastov_marshruta = models.IntegerField(verbose_name="Количество частей маршрута")

    # функция для формирования url при нажатии кнопки /дополнительные сведения/ шаблон /detail_poezdka.html/
    def get_absolute_url(self):
        return reverse('detail_poezdka_url', kwargs={'pk': self.id})

    # функция для формирования url при нажатии кнопки /УДАЛИТЬ/ шаблон /delete_poezdka.html/
    def get_absolute_url_1(self):
        return reverse('delete_poezdka_url', kwargs={'pk': self.id})

    # функкция cоздания адреса для изменения записи  (шаблон 'update_poezdka.html')
    def get_absolute_url_2(self):
        return reverse('update_poezdka_url', kwargs={'pk': self.id})

    def get_absolute_url_3(self):
        return reverse('update_marshrut_url', kwargs={'pk': self.id})

    def nomer(self):
        self.n12=self.kol_uzastov_marshruta
        print('___',self.n12)
        return self.n12
    # функция для отображения определенных (в дунккции) данных, если не указать отображаеться объект модели
    def __str__(self):
        return ' ID - {0}, АП - {1}, Дата - {2}, Время - {3}, Номер - {4} , Количество - {5}'.format(self.id,
                                                                                                     self.av_park,
                                                                                                     self.renewal_date,
                                                                                                     self.vremia_nazala,
                                                                                                     self.reg_nomer,

                                                                                                     self.kol_uzastov_marshruta)

    # функция добавление пользовательского ID
    def save(self, *args, **kwargs):  # ALL the signature
        global kov_marsh
        # если нет ещё ади то входим в условие
        if not self.id:
            nomer = 20830
            self.id = gen_id(nomer, poezdka)
            # print(gen_id(nomer), "?????")

        '''
        участок отвечающий за передачу оличества участков маршрута из базы 
        данных /poezdka/ в вьюху /views_marshrut/ что бы формировать в форме 
        нужное количество записей для ввода одновременно
        '''

        kov_marsh=self.kol_uzastov_marshruta  # текущее значение попля (столбца)
        self.proekt = self.kol_uzastov_marshruta
        # kol_marsh(tekushi) # передаем её глобальной функции см. выше
        print('#####', kov_marsh)
        super().save(*args, **kwargs)
        return self.proekt

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        # managed = True

        # db_table = 'Общие сведенеия о полете'

        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус поездки'

        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ ОБЩИЕ поездки'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']

        # определяет совокупность каких столбцов таблицы должны быть
        # уникальными и не повторяться в таблице , можно добавить сюда ключ и будет
        # сурогатный составной ключ
        unique_together = ('renewal_date', 'vremia_nazala', 'reg_nomer')
