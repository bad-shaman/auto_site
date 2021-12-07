#from app.models.model_polet_class import Marshrut_model
# Функция генерации пользовательского ID
def gen_id(nomer,obj_model):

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
        # И ПРЕОБРАЗУМ В ЧИСЛО
        zl2 = int(zl_str[3:dlina])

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

# функция установки в автоматическом режиме пунктов маршрута в наборе форм
def inizial_marshrut(obj_model_tekush, obj_model_marshrut):  # в качестве входных данных ипользуеться модель базы данных
    ''' начало определения ади последней записи /Polet_perevozka_model/ количества полетов '''

    obj_model = obj_model_tekush  # cоздаем класс базы на основе  класса /poelet/
    obj_marsrut=obj_model_marshrut # класс на базе класса /маршрут/
    last = obj_model.objects.all().order_by('id').last()  # последнее значение записи в БД  /poelet/
    zl = last.kol_posadok  # ДОСтаЕМ ЗНАЧЕНИЕ количество элементов (участков) маршрута  ИЗ "last"
    # которое являеться последней записью в базе данных
    id_polet = last.id  # получаем id последней записи в базе данных
    kov_tob=last.kol_poputo_organov # количество перевезенныз органов попутно

    #начало блока для создания списка маршрута последней введенной записи
    #полета
    marshrut = obj_marsrut.objects.filter(polet_id=id_polet) # кверизет таблицы  marshrut по
    # значению текущей записи в бд /poelet/
    initiall_marshrut=[]
    for tut in marshrut: # цикл по кверисету маршрута текущей записи  БД  /poelet/
        marshrut_temp={'marshrut': tut} # словарь каждому значению 'marshrut' мы добавляем пункт
        # точки маршрута
        initiall_marshrut.append(marshrut_temp) # добавляем в список словарь с
        # элементами маршрута
    return id_polet, zl, initiall_marshrut, kov_tob  # выходные данные количество полетов и id последней
    # записи базы данных, /initiall_marshrut/ - словарь элементов маршрута который потом будет добавлен в форму
    # для инициализации начальных значений, zl количество полетов


# данная функеция в автоматическом режиме в окне загрузка проставляет список органов безопасности
# загрузаемых /разгружаемых/ в текщей точке маршрута
# в качестве входных данных ипользуеться
# модель базы данных полёта, маршрута и списка перевозимых органов безопасности
# id_tekush текущее айди точки маршрута
def inizial_zagruzka(id_tekush, Marshrut_model, Polet_model, PoputnoOrgani,  ModelZagruzka):
    ''' Функция установки начальных значений поля organ_bezopasnosti в окне загрузка'''


    marshrut_tekush = Marshrut_model.objects.get(id=id_tekush) # запись текущего значения точки маршрута
    id_polet=marshrut_tekush.polet_id # определяем айди главной записи модели полета
    polet_tekush=Polet_model.objects.get(id=id_polet) #определяем текущую запись модели полета
    kol_poputno_tekushie=polet_tekush.kol_poputo_organov # определяем количество попутчиков для текущей записи
    initiall = [] # пустой список
    tob_spisok_tekushi=PoputnoOrgani.objects.filter(polet_id=id_polet) # текущий cписок органов
    # безопасности (свзанных с текущей записью модели полет)
    tob_spisok_marshrut=ModelZagruzka.objects.filter(marshrut_id=marshrut_tekush.id) # кверизет загрузки
    kol_tekushie_tob=ModelZagruzka.objects.filter(marshrut_id=marshrut_tekush.id).count()
    # связанной стекуще точко маршрута
    initiall_spisok_tob = []
    for tut in tob_spisok_tekushi:      # цикл по текущему кверизету органов безопасности
        initiall_spisok_tob.append(tut)  # добавляем в список пошагово органы безопасности

    i = 0 # проход по списку начиаем с нулевого элемента
    # print(tob_spisok_marshrut,"Текущий список",kol_tekushie_tob)
    for number in range(kol_poputno_tekushie): # итерация по списку количеству перевезенных

        dfff = {'marshrut': Marshrut_model.objects.get(id=id_tekush), 'organ_bezopasnosti': initiall_spisok_tob[i]}
        # создаем элемент словаря и добавляем в него текущее значение маршрута и списка органов безопасности
        i = i+1 # итерация для перебора по списку органов безопасности
        initiall.append(dfff)# добавляем в список сформированный элемент словаря

    kol_poputno_tekushie=kol_poputno_tekushie-kol_tekushie_tob # из числа общего списка органов безопасности
    # вычитаем количество уже введенных
    try:
        if kol_tekushie_tob>0:
            for i in range(kol_tekushie_tob):
                initiall.pop(i)
    except:
        pass

    print(initiall, "начальные значения")
    return  initiall, kol_poputno_tekushie  # выходные данные словарь /initiall/ с начальными
    # значениями маршрута и списка органов безопасности для окна загрузки выгрузки
    # /kol_poputno_tekushie/ количетво органов безопасности перевезенные




# функция для определения айди текущего значения пример /detail_polet/1212//
def id_polet_zagruzka(id_tekush, Model_zagruzka_klass, Marshrut_model):  # в качестве входных данных ипользуеться модель базы данных

    zagruzka_tekush = Model_zagruzka_klass.objects.get(id=id_tekush) # запись текущего значения записи загрузки
    id_marshrut=zagruzka_tekush.marshrut_id # определяем айди маршрута из записи загрузки
    id_polet1=Marshrut_model.objects.get(id=id_marshrut) # определяем текущее значение точки маршрута

    id_polet = id_polet1.polet_id # из текущего значения маршрута получаем текущее айди поля главной записи

    return   id_polet  # выходные данные количество полетов и id последней
    # записи базы данных /polet/





def kol_polet_tob(obj_model_tekush, obj_model_marshrut):  # в качестве входных данных ипользуеться модель базы данных

    ''' начало блока определения ади последней записи /Polet_perevozka_model/ количества полетов '''
    obj_model = obj_model_tekush  # cоздаем класс базы на основе  класса /poezdka/
    obj_marsrut=obj_model_marshrut # класс на базе класса /маршрут/
    last = obj_model.objects.all().order_by('id').last()  # последнее значение записи в БД  /poezdka/
    zl = last.kol_posadok  # ДОСтаЕМ ЗНАЧЕНИЕ количество элементов (участков) маршрута  ИЗ "last"
    # которое являеться последней записью в базе данных
    id_poezka = last.id  # получаем id последней записи в базе данных
    """конец блока"""
    organ_zakazshik=last.organ_bezopasnosti
    '''начало блока  добавление в словарь начальных значений поля полет для таблицы маршрут'''
    #def add_install(zl):  # функция создает список к с начальными значениями
        # поля /polet/ оно равно последнему элементу в таблице /Polet_perevozka_model/
    kov_tob=last.kol_poputo_organov
    print(kov_tob,"^^^^^^^^^^^^^^^^^^")
    initiall_polet = []
    for number in range(kov_tob):
        if number==0:
            dfff={'polet': obj_model.objects.last(),'organ_bezopasnosti': organ_zakazshik}
            initiall_polet.append(dfff)
        else:
            dfff = {'polet': obj_model.objects.last()}
            initiall_polet.append(dfff)
    """конец блока"""
    print(initiall_polet,"^^^^^^^^^^^^^^^")
    return initiall_polet, kov_tob  # выходные данные количество полетов и id последней
    # записи базы данных, /initiall_marshrut/ - словарь элементов маршрута который потом будет добавлен в форму
    # для инициализации начальных значений


def id_polet_tekushi(id_tekush, Marshrut_model):  # в качестве входных данных ипользуеться модель базы данных

    marshrut_tekush = Marshrut_model.objects.get(id=id_tekush) # запись текущего значения точки маршрута
    print(marshrut_tekush,"--")
    id_polet=marshrut_tekush.polet_id # определяем айди главной записи

    print(id_polet)
    return   id_polet  # выходные данные id последней
    # записи базы данных


def polet_in_marshrut_install(zl,PoletModel):  # функция создает список  с начальными значениями
    # поля /polet/ оно равно последнему элементу в таблице /Polet_perevozka_model/ тоесть
    # каждое повторяющееся окно будет иметь одно и тоже значение поля /polet/
    initiall = []
    for number in range(zl):
        dfff = {'polet': PoletModel.objects.last()}
        initiall.append(dfff)
    return initiall





