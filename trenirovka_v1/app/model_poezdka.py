from django.db import models
from django.shortcuts import reverse


# функция генерации id ПУТЕМ ДОБАВЛЕНИЯ К НОМЕРУ  2083 В КОНЦЕ
# СЧЕТЧИКА  НАПРИМЕР 20831  2083   И КОНЦЕ ДОБАВЛЯЕМ
# АВТОИНКРЕМЕНТ
def gen_id(nomer):

    # определяем количестов записие в базе
    nalizie_zapisi = poezdka.objects.all().count()

    # если элементов в базе данных нет (база пустая ещё )то к значению идентификатора
    # nomer=20830  добавляем в конце /1/ т.е получаем значение 208301 и выходит из функции со значением z14
    if nalizie_zapisi == 0:
        nomer2 = str(nomer) + '1'
        z14 = int(nomer2)
        print(nomer2, "????")
        return z14

    # ВЫПОЛНЯЕТЬСЯ ЕСЛИ ВПРЕДИДУЩЕЕ УСЛОВИЕ БЫЛО ЛОЖНЫМ
    # считывем последнее (не текущее) значение поля
    last_helpdesk = poezdka.objects.all().order_by('id').last()

    # ДОСТАЕМ ЗНАЧЕНИЕ ID  ИЗ "last_helpdesk"
    zl = last_helpdesk.id

    # ПЕРЕВОД В ЗНАЧЕНИЯ В СТРОКУ
    zl_str = str(zl)

    # ОПРЕДЕЛЯЕМ ДЛИНУ СТРОКМИ
    dlina = len(zl_str)

    # ОБРЕЗАЕМ ЗНАЧЕНИЕ ID (ЭЛЕМЕНТА №0 И №1 УБИРАЕМ),
    # СЧИТЫВАЕМ НАЧИНАЯ СО 2 ЭЛЕМЕНТА ДО КОНЦА СТРОКИ
    # И ПРЕОБРАЗУМ В ЧИСЛО
    zl2 = int(zl_str[4:dlina])

    # УВЕЛИЧИВАМ ПОЛУЧЕННОЕ ЗНАЧЕНИЕ НА ЕДИНИЦУ
    zl2 = zl2 + 1

    # соединяем строки (идентификатор отряда и приращение)
    z13 = str(nomer) + str(zl2)

    # преобразование полученного згачения в число
    z14 = int(z13)

    # ВОЗВРАЩАЕМ ПОЛУЧЕННОЕ ЗНАЧЕНИ
    return z14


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

    id = models.IntegerField(primary_key=True, verbose_name="Ключ",)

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

    # функция для отображения определенных (в дунккции) данных, если не указать отображаеться объект модели
    def __str__(self):
        return ' ID - {0}, АП - {1}, Дата - {2}, Время - {3}, Номер - {4} , Основная задача - {5}'.format(self.id,
                                                                                                          self.av_park,
                                                                                                          self.renewal_date,
                                                                                                          self.vremia_nazala,
                                                                                                          self.reg_nomer,

                                                                                                          self.zadaza_shastnaia)
# функция добавление пользовательского ID
    def save(self, *args, **kwargs):  # ALL the signature
        if not self.id:
            nomer = 20830
            self.id = gen_id(nomer)
            print(gen_id(nomer), "?????")

        super().save(*args, **kwargs)


class Meta:
    # параметр для изменения параметров  базы
    # данных
    #managed = True

    #db_table = 'Общие сведенеия о полете'

    # отображение в названиe внутри в таблице админки
    verbose_name = 'Статус поездки'

    # отображение названия таблицы админки на главной сранице
    verbose_name_plural = 'СВЕДЕНИЯ ОБЩИЕ поездки'

    # определяет по каким полям будет осуществляться сортировка
    ordering = ['-renewal_date']

    # определяет совокупность каких столбцов таблицы должны быть
    # уникальными и не повторяться в таблице , можно добавить сюда ключ и будет
    # сурогатный составной ключ
    unique_together = ('renewal_date', 'vremia_nazala', 'reg_nomer')
