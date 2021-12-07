
# Функция генерации пользовательского ID
def gen_id(nomer, obj_model):
    # считывем последнее (не текущее) значение поля
    # определяем количестов записие в базе
    nalizie_zapisi = obj_model.objects.all().count()
    # print('^^^^^^^^^^^', nalizie_zapisi)
    #  раздел для создания автоинкремента, осуществляеться
    #  к добавление к цифре "12" счётчика элементов
    # если элементов в базе данных нет то к значению идентификатора
    # nomer=20830  добавляем в конце /1/
    if nalizie_zapisi != 0:
        # считывем последнее (не текущее) значение поля
        last_helpdesk = obj_model.objects.all().order_by('id').last()

        # ДОСЕМ ЗНАЧЕНИЕ ID  ИЗ "last_helpdesk"
        zl = last_helpdesk.id

        # ПЕРЕВОД В ЗНАЧЕНИЯ В СТРОКУ
        zl_str = str(zl)

        # ОПРЕДЕЛЯЕМ ДЛИНУ СТРОКМИ
        dlina = len(zl_str)

        # ОБРЕЗАЕМ ЗНАЧЕНИЕ ID (ЭЛЕМЕНТА №0 И №1 УБИРАЕМ),
        # СЧИТЫВАЕМ НАЧИНАЯ СО 2 ЭЛЕМЕНТА ДО КОНЦА СТРОКИ
        # И ПРЕОБРАЗУМ В ЧИСЛО если йди базы будет 2-х значное то обрезать с 2
        zl2 = int(zl_str[2:dlina])

        # УВЕЛИЧИВАМ ПОЛУЧЕННОЕ ЗНАЧЕНИЕ НА ЕДИНИЦУ
        zl2 = zl2 + 1

        # соединяем строки (идентификатор отряда и приращение)
        z13 = str(nomer) + str(zl2)

        # преобразование полученного згачения в число
        z14 = int(z13)

        # ВОЗВРАЩАЕМ ПОЛУЧЕННОЕ ЗНАЧЕНИ
        return z14

    else:
        nomer2 = str(nomer) + '1'
        z14 = int(nomer2)

        return z14

# функция для определения количества заказчиков из главной таблицы и установления начальных
# данных в наборе форм для заказчиков
def kol_polet_tob(obj_model_tekush):  # в качестве входных данных ипользуеться модель базы данных
    ''' функция для определения количества заказчиков'''

    obj_model = obj_model_tekush  # cоздаем класс базы на основе  класса /poezdka/
    last = obj_model.objects.all().order_by('id').last()  # сортируем по Id
    #   и находим последнию запись в БД  /poezdka/
    kov_tob = last.kol_poputo  # определяем число перевозимых
    # создаем пустой список в который будем
    # добавлять значения текущей поездки и заказчика
    initiall_polet = []
    # чикл по количеству заказчиков
    for number in range(kov_tob):
        if number == 0:
            # словарь поле равно значение
            dfff = {'pezdka': obj_model.objects.last(), 'poputno': last.zakazshik_gl}
            initiall_polet.append(dfff)   # добавляем словарь в списсок
        else:
            dfff = {'pezdka': obj_model.objects.last(),'poputno': last.zakazshik_gl}
            initiall_polet.append(dfff)
    return initiall_polet, kov_tob  # выходные данные количество полетов и спсиок
    # начальных значений записей в наборе форм




# функция установки в автоматическом режиме пунктов маршрута в наборе форм
def inizial_marshrut(obj_model_tekush, obj_model_marshrut):  # в качестве входных данных ипользуеться модель базы данных
    ''' начало определения ади последней записи /Polet_perevozka_model/ количества полетов '''

    obj_model = obj_model_tekush  # cоздаем класс базы на основе  класса /poelet/
    obj_marsrut = obj_model_marshrut  # класс на базе класса /маршрут/
    last = obj_model.objects.all().order_by('id').last()  # последнее значение записи в БД  /poelet/
    zl = last.kol_posadok  # ДОСтаЕМ ЗНАЧЕНИЕ количество элементов (участков) маршрута  ИЗ "last"
    # которое являеться последней записью в базе данных
    id_pezdka = last.id  # получаем id последней записи в базе данных
    kov_tob = last.kol_poputo  # количество перевезенныз органов попутно

    # начало блока для создания списка маршрута последней введенной записи
    # полета
    marshrut = obj_marsrut.objects.filter(pezdka_id=id_pezdka)  # кверизет таблицы  marshrut по
    # значению текущей записи в бд /poelet/
    initiall_marshrut = []
    for tut in marshrut:  # цикл по кверисету маршрута текущей записи  БД  /poelet/
        marshrut_temp = {'marshrut': tut, 'list2': tut}  # словарь каждому значению 'marshrut' мы добавляем пункт
        # точки маршрута
        initiall_marshrut.append(marshrut_temp)  # добавляем в список словарь с
        # элементами маршрута
    return id_pezdka, zl, initiall_marshrut, kov_tob  # выходные данные количество полетов и id последней
    # записи базы данных, /initiall_marshrut/ - словарь элементов маршрута который потом будет добавлен в форму
    # для инициализации начальных значений, zl количество полетов


def polet_in_marshrut_install(zl, PoletModel):  # функция создает список  с начальными значениями
    # поля /polet/ оно равно последнему элементу в таблице /Polet_perevozka_model/ тоесть
    # каждое повторяющееся окно будет иметь одно и тоже значение поля /polet/
    initiall = []
    for number in range(zl):
        dfff = {'pezdka': PoletModel.objects.last()}
        initiall.append(dfff)
    return initiall


# функция для определения айди текущего значения пример /detail_polet/1212//
def id_polet_zagruzka(id_tekush, Model_zagruzka_klass,
                      Marshrut_model):  # в качестве входных данных ипользуеться модель базы данных

    zagruzka_tekush = Model_zagruzka_klass.objects.get(id=id_tekush)  # запись текущего значения записи загрузки
    id_marshrut = zagruzka_tekush.marshrut_id  # определяем айди маршрута из записи загрузки
    id_polet1 = Marshrut_model.objects.get(id=id_marshrut)  # определяем текущее значение точки маршрута

    id_polet = id_polet1.pezdka_id  # из текущего значения маршрута получаем текущее айди поля главной записи

    return id_polet  # выходные данные количество полетов и id последней
    # записи базы данных /polet/


def id_polet_tekushi(id_tekush, Marshrut_model):  # в качестве входных данных ипользуеться модель
    # базы данных на выходе значения айди таблицы /PoezdkaModel/ с которой
    # связан текущий маршрут
    """определяем айди главной таблицы(PoezdkaModel)"""

    marshrut_tekush = Marshrut_model.objects.get(id=id_tekush)  # запись текущего значения точки маршрута
    id_polet = marshrut_tekush.pezdka_id  # определяем айди главной записи


    return id_polet  # выходные данные id последней
    # записи базы данных


# данная функеция в автоматическом режиме в окне загрузка проставляет список органов безопасности
# загрузаемых /разгружаемых/ в текщей точке маршрута
# в качестве входных данных ипользуеться
# модель базы данных полёта, маршрута и списка перевозимых органов безопасности
# id_tekush текущее айди точки маршрута
def inizial_zagruzka(id_tekush, Marshrut_model, Polet_model, PoputnoOrgani,  ModelZagruzka):
    ''' Функция установки начальных значений поля organ_bezopasnosti в окне загрузка'''

    # id_tekush - значение текущего айди точки маршрута
    marshrut_tekush = Marshrut_model.objects.get(id=id_tekush) # запись текущего значения точки маршрута
    id_pezdka=marshrut_tekush.pezdka_id # определяем айди главной записи модели полета
    polet_tekush=Polet_model.objects.get(id=id_pezdka) #определяем текущую запись модели полета
    kol_poputno=polet_tekush.kol_poputo # определяем количество попутчиков для текущей записи ВСЕГО
    initiall = [] # пустой список
    tob_spisok_tekushi=PoputnoOrgani.objects.filter(pezdka_id=id_pezdka) # текущий cписок органов
    # безопасности (свзанных с текущей записью модели полет)
    kol_tekushie_tob=ModelZagruzka.objects.filter(marshrut_id=marshrut_tekush.id).count()# текущее
    # количество элементов(заказчиков) в табице загрузки УЖЕ ЗАПОЛНЕННЫХ!!!!!!!
    kol_poputno_tekushie=kol_poputno-kol_tekushie_tob # количество ЭЛЕМЕНТОА НЕ ЗАПОЛНЕННЫХ
    # об органов безопасности



    initiall_spisok_tob = []
    for tut in tob_spisok_tekushi:      # цикл по текущему кверизету органов безопасности
        initiall_spisok_tob.append(tut)  # добавляем в список пошагово органы безопасности

    i = 0 # проход по списку начиаем с нулевого элемента
    # print(tob_spisok_marshrut,"Текущий список",kol_tekushie_tob)
    for number in range(kol_poputno): # итерация по списку количеству перевезенных

        dfff = {'list1': Marshrut_model.objects.get(id=id_tekush), 'list2': initiall_spisok_tob[i],'marshrut': Marshrut_model.objects.get(id=id_tekush), 'organ_bezopasnosti': initiall_spisok_tob[i]}
        # создаем элемент словаря и добавляем в него текущее значение маршрута и списка органов безопасности
        i = i+1 # итерация для перебора по списку органов безопасности
        initiall.append(dfff)# добавляем в список сформированный элемент словаря

    return  initiall, kol_poputno_tekushie  # выходные данные словарь /initiall/ с начальными
    # значениями маршрута и списка органов безопасности для окна загрузки выгрузки
    # /kol_poputno_tekushie/ количетво органов безопасности перевезенные

