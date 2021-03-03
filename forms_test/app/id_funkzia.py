
# Функция генерации пользовательского ID
def gen_id(nomer,obj_model):
    # считывем последнее (не текущее) значение поля
    # определяем количестов записие в базе
    nalizie_zapisi = obj_model.objects.all().count()
    # print('^^^^^^^^^^^', nalizie_zapisi)

    #  раздел для создания автоинкремента, осуществляеться
    #  к добавление к цифре "20830" счётчика элементов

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
        print(nomer2, "????")
        return z14
#
def kol_polet(obj_model_tekush, obj_model_marshrut):  # в качестве входных данных ипользуеться модель базы данных

    ''' начало блока определения ади последней записи /Polet_perevozka_model/ количества полетов '''
    obj_model = obj_model_tekush  # cоздаем класс базы на основе  класса /poezdka/
    obj_marsrut=obj_model_marshrut # класс на базе класса /маршрут/
    last = obj_model.objects.all().order_by('id').last()  # последнее значение записи в БД  /poezdka/
    zl = last.kol_posadok  # ДОСтаЕМ ЗНАЧЕНИЕ количество элементов (участков) маршрута  ИЗ "last"
    # которое являеться последней записью в базе данных
    id_poezka = last.id  # получаем id последней записи в базе данных
    """конец блока"""

    '''начало блока  добавление в словарь начальных значений поля полет для таблицы маршрут'''
    #def add_install(zl):  # функция создает список к с начальными значениями
        # поля /polet/ оно равно последнему элементу в таблице /Polet_perevozka_model/
    initiall = []
    for number in range(zl):
        dfff = {'polet': obj_model.objects.last()}
        initiall.append(dfff)
    """конец блока"""

    '''начало блока для создания списка маршрута последней введенной записи
    полета'''
    marshrut = obj_marsrut.objects.filter(polet_id=id_poezka)
    initiall_marshrut=[]
    for tut in marshrut:
        marshrut_temp={'marshrut': tut} # словарь
        initiall_marshrut.append(marshrut_temp) # добавляем в список словарь с
        # элементами маршрута
    return id_poezka, zl, initiall_marshrut  # выходные данные количество полетов и id последней
    # записи базы данных, /initiall_marshrut/ - словарь который потом будет добавлен в форму
    # для инициализации начальных значений