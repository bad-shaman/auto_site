# import time
# import jsonpickle
# import json
# import plotly.express as px
# import pandas
# import numpy


from django.contrib import messages# библиотека вывода сообщений
from django.contrib.messages.views import SuccessMessageMixin# библиотека вывода сообщений
from django.forms import modelformset_factory# библиотека для создания набора форм
from django.shortcuts import redirect# библиотека перенаправления по указанному адресу входным
# параметром может быть функция /reverse, reverse_lazy/
from django.urls import  reverse, reverse_lazy# в качестве параметров принимает
# имя маршруrа из файла url и значения всех входящих в маршруr URL-параметров (если они там
# есть). Результатом станет готовый интернет-адрес тоесть url. получаться обратный переход
# от имени к адресу

from django.views.generic import CreateView, DeleteView, DetailView # классы для создания, удаления детализации записей
from django.views.generic import ListView, UpdateView# класс для вывода и изменения записей

from app.models.model_poezdka import PoezdkaModel, MarshrutModel, ModelZagruzka# классы модели БД
from app.models.model_poezdka import ModelVremiaVzleta, ModelVremiaPosadki# классы модели БД

from app.forms.forms_polet import FormPoezdka, FormPoezdka2
from app.forms.form_marshrut import FormMarshrut

from app.models.model_poezdka import ModelResursTOB

from app.id_funkzia import inizial_marshrut# /id_pezdka, zl, initiall_marshrut, kov_tob/
# выходные данные -  id_pezdka- последней записи,zl-количество полетов , initiall_marshrut-
# словарь элементов маршрута который потом будет добавлен в форму
# для инициализации начальных значений,  kov_tob количество попутчиков
from app.id_funkzia import polet_in_marshrut_install# функция создает список  с начальными значениями
    # поля /polet/ оно равно последнему элементу в таблице /Polet_perevozka_model/ тоесть
    # каждое повторяющееся окно будет иметь одно и тоже значение поля /polet/ необходимо
# для автозаполнения окна маршрута уже веденными данными о полете (устанавливаеться текущий поле(поездка))
from app.id_funkzia import id_polet_tekushi# в качестве входных данных ипользуеться модель
    # базы данных на выходе значения айди таблицы /PoezdkaModel/ с которой
    # связан текущий маршрут




# Окно № 1
# Наследуемся от класса вывода сообщений и создания объектов
class AddPoezdka(SuccessMessageMixin,CreateView):
    """ Добавление данных о поездке
    """

    model = PoezdkaModel  # модель данных
    form_class = FormPoezdka # бланк формы используемой для ввода данных
    template_name = "poezdka/add_poezdka.html"  # шаблон куда данные записываются
    # вывод сообщения в окне о добавлении информации
    success_message = "Данные полета добавлены в базу"

    # в случае успешного добавления
    # функция reverse_lazy  создает
    # путь по значению 'add_marshrut' из параметров "url_polet_all.html"
    # в случае успешного добавления (реверс обратное преобразование) если по каким-либо причинам
    # в модели нет метода get_absolute_url
    success_url = reverse_lazy(
        'add_perevezeno_tob')  # интернет адрес (именованный) по которому будет выполнено перенаправление после выполнения

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Добавление поездки'
        return context

class PoezdkaListView(ListView):  # Класс
    """класс вывода информации"""

    # тоесть параметры выбоки записей для представления и добавляем параметры  модели, поля и адреса
    model = PoezdkaModel  # Модель для наследования
    fields = '__all__'  # поля отображения
    # success_url = reverse_lazy('create_pol')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'poezdka/list_poezdka.html'  #

    # extra_context = {'title': 'Главная страница'}

    context_object_name = 'form'
    # context_object_name = 'form' если не указать то контекст по умолчанию
    # будет object_list


    # функция для филтрации полей по условию
    def get_queryset(self):
        # сортировка вывода записи по айди
        return PoezdkaModel.objects.order_by('pk')

    # функция передачи дополнительного контекста в шаблон
    resurs=[]
    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)# Здесь super()) – это обращение
        # к базовому классу и, далее, через точку, идет вызов аналогичного метода
        # с передачей ему возможных именованных параметров из словаря kwargs.
        # Сформированный базовый контекст мы сохраняем через переменную contex
        # print(self.model.obshi_nalet,"^^^^")

        context['title1'] = 'Главная страница окна 1'
        # print(jsonpickle.encode(spisok),"что это")
        # nn=json.dumps(spisok)
        # print(nn)
        # print("***",self.context_object_name)
        # context['tob']=spisok
        print(self.model.objects.all(),"%%%")

        context['tob1']=PoezdkaModel.objects.count()

        # # This dataframe has 244 lines, but 4 distinct values for `day`
        # df = px.data.tips()
        # fig = px.pie(df, values='tip', names='day')
        # fig.show()
        # pandas.
        # s1=pandas.Series([1,2,3,4,5])
        # rar=numpy.array([1,2,3,4,5])
        # d3=[{'ширина':20.2, "высота":50},{'ширина':100, "высота":51},]
        # s22=pandas.DataFrame(d3)
        # print(s22['ширина'])
        # ss=pandas.Series([40,30,30], index=['Урали', "Проебали", "Сломали"])
        # ss.plot.pie()
        # context['graf']=ss.plot.pie()

        return context

    # количество записей на странице(пагинация)
    paginate_by = 20



class PoezdkaUpdateView(UpdateView):
    """класс для изменения введенной записи"""

    model = PoezdkaModel  # подключаем модель к базе данных
    form_class = FormPoezdka2  # бланк формы используемой для ввода данных
    template_name = 'poezdka/update_poezdka.html'  # шаблон куда данные записываются

    def get_success_url(self):
        return reverse_lazy('list_poezdka_url')

class PoezdkaDeleteView(DeleteView):
    """КЛАСС удаления текущей записи"""


    # тоесть параметры выбоки записей для представления и добавляем параметры  модели, поля и адреса
    model = PoezdkaModel  # Модель для наследования
    fields = '__all__'  # поля отображения
    success_url = reverse_lazy('list_poezdka_url')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'poezdka/delete_poezdka.html'
    success_msg = 'Запись удалена'

# ОКНО № 2
class PoletDetail(DetailView):
    ''' Отображение детализации маршрута при нажатии кнопки выводяться записи
    маршрута привязанные   к текущей записи полета '''


    model = PoezdkaModel  # подключаем модель к базе данных
    # queryset = poezdka.objects.all()  # атрибут класса для фильтрации
    template_name = 'poezdka/detail_marshrut.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
        context['marshrut'] = MarshrutModel.objects.filter(pezdka_id=nn) # кверисет(список)
        return context

    def get_success_url(self):  # функция перенаправления на страницу после
        # успешного изменения по именнованному url
        return reverse_lazy('list_poezdka_url')





# РАЗДЕЛ МАРШРУТА
# добавление маршрута
class AddMarshrut(CreateView):
    """ класс создания маршрута"""

    model = MarshrutModel  # модель данных
    form_class = FormMarshrut  # форма на основе класса
    template_name = "marshrut/add_marshrut.html"  # шаблон от куда данные считываются
    # success_url = reverse_lazy('add_vremia_vzlet_url')  # интернет адрес по которому будет выполнено перенаправление

    # экземпляра класса реквест (данные содержащиеся в запросе)
    # и неопределнное количестов именнованных позиционных параметров
    def get(self, request, *args, **kwargs):  # передаем в функцию
        ''' метод гет для начального отображения окна (пустого)'''
        id_poezka, zl, init, kol_tob = inizial_marshrut(PoezdkaModel,MarshrutModel)  # соответственно передаем значения из функции переменным /id_poezka, zl/
        zl = zl + 1
        # ФУНКЦИЯ /id_poezka/ айди последней записи базы /Polet_perevozka_model/,
        # /zl/ количество полетов
        # /init/ список точек маршрута
        # cоздаем экземпляр /modelformset_factory/ передаем в качестве параметров
        # модель базы данных, extra - сколько раз повторить элемент формы,/can_delete=True/ - элемент
        # для отображения в форме пункта /удалить/, exclude - какие поля исключить
        form_set1 = modelformset_factory(MarshrutModel, extra=zl,
                                        can_delete=True, form=FormMarshrut,)
        #zl - количество полетов
        init = polet_in_marshrut_install(zl, PoezdkaModel)  # функция для создания списка точек маршрута и передачу
        # их в качестве начальных значений в форму каждое поле /polet/
        # таблицы MarshrutModel будет иметь последнее значение для всех окон

        # создаем экземпляр формы привязанный к текущему экземпляру объекта создания записи
        # и передаем параметры  /initial/ начальные параметры полей в виде словаря, queryset=Model_vremia_vzleta_class.objects.none() -
        # означает что форма будет пустая, ранеевведенные данные не будут присутствовать
        self.formset = form_set1( initial=init,queryset=MarshrutModel.objects.none())
        # self.formset = form_set1(queryset=Model_vremia_vzleta_class.objects.none())  # если не нужно выводить
        # значения из базы ----- ВЫВЕСТИ ПУСТУЮ ФОРМУ
        return super(AddMarshrut, self).get(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        """метод post для передачи заполненной формы"""
        id_poezka, zl, init, kol_tob = inizial_marshrut(
            PoezdkaModel,
            MarshrutModel)  # соответственно передаем значения из функции переменным /id_poezka, zl/
        zl = zl + 1
        # cоздаем экземпляр класса повторяющейся формы
        form_set = modelformset_factory(MarshrutModel, extra=zl,
                                         can_delete=True, form=FormMarshrut,)
        self.formset = form_set(request.POST)  # текущему экземпляру формы передаем пришедшие
        # данные POST запроса (в виде словаря)
        if self.formset.is_valid():  # если метод формы is_valid принимает значение True
            # тоесть форма валидна то записываем форму
            self.formset.save() # запись формы
            # messages.api.add_message(request, messages.SUCCESS, "Информация добавлена")
            messages.success(request, "Информация добавлена")# вывод сообщения в окне в
            # случае успешного добавления
            return redirect("add_vzlet_url")  # перенаправляем после успеха на нужный url
            # по имени указанному в файле url
        else:  # если валидация не прошла выводи ошибку и с ранее введенными параметрами
            # снова отображаем форму
            # messages.api.add_message(request, messages.SUCCESS, "Ошибка!")
            messages.success(request, "ОШИБКА ДАННЫХ")  # вывод сообщения в окне в
            # случае ошибки
            return super(AddMarshrut, self).get(request, *args, **kwargs)

    # cоздается контекст 'formset' который передаеться форме
    # в шаблон передаем контекст и работаем с ним
    def get_context_data(self, **kwargs):
        context = super(AddMarshrut, self).get_context_data(**kwargs)
        context['form'] = self.formset  # контекст формы которую передаем в шаблон
        last = PoezdkaModel.objects.last()# последняя запись таблицы /PoletModel/
        context["marshrut"] = MarshrutModel.objects.filter(pezdka_id=last.id)# контекст для
        # вывода в шаблоне текущего маршрута
        return context

class MarshrutUpdate(UpdateView):  # класс для редактирования записи в аблице
    model = MarshrutModel
    form_class = FormMarshrut  # класс формы необходимы для передачи в шаблон
    template_name = 'marshrut/update_marshrut.html'

    def get_success_url(self):  # функция формирования url адреса
        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi = id_polet_tekushi(nn, MarshrutModel)  # передаем в функцию
        # текущее значение айди маршрута и модель / Marshrut_model/ и на
        # выходе получаем айди текущей главной записи
        # ПРИМЕР выбока из таблицы/MarshrutModel/ по текущему айди
        rtt = MarshrutModel.objects.select_related('pezdka').get(id=nn)
        # поиск записи в модели/MarshrutModel/ по условию в певичной модели
        # tut=MarshrutModel.objects.filter(pezdka__kol_poputo=2)
        # на основании именнованных маршрутов в файле /url/ формируем интернет
        # адрес передаем в качестве параметра позиционную последовательность параметров
        # а именно полученной значение айди главной записи
        return reverse('detail_poezdka_url', args=[id_tekushi])

# детализация марщрута вывод данных о времени
class MarshrutDetailVzlet(DetailView):  # класс уточнения одной записи в таблице
    # или для отображения выборочных данных

    model = MarshrutModel  # подключаем модель к базе данных
    queryset = MarshrutModel.objects.all()  # атрибут класса для фильтрации
    template_name = 'marshrut/detail_marshrut_vzlet.html'
    context_object_name = 'post' # имя контекста доступного в шаблоне

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)  # обращение к свойствам родителя
        nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
        context['vzlet1'] = ModelVremiaVzleta.objects.filter(marshrut_id=nn)  # все точки
        # текущего маршрута связанного с главной записью
        return context

class MarshrutDetailPosadka(DetailView):  #
    # класс уточнения одной записи в таблице

    model = MarshrutModel  # подключаем модель к базе данных
    queryset = MarshrutModel.objects.all()  # атрибут класса для фильтрации
    template_name = 'marshrut/detail_marshrut_posadka.html'
    context_object_name = 'post'  # имя контекста доступного в шаблоне
    # """ функция для создания контекста 'vzlet' и передачи его в шаблон отображения
    # осуществляеться выборка значени маршрута для текуще записи"""
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)  # обращение к свойствам родителя
        nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
        context['vzlet1'] = ModelVremiaPosadki.objects.filter(marshrut_id=nn)  # все точки маршрута
        return context

# Класс для добавления дополнительных сведений к маршруту или полету

class PoletListAdd(ListView):
    ''' Класс для обеспечения добавления допол. сведений'''

    model = PoezdkaModel  # Модель для наследования
    fields = '__all__'  # поля отображения
    # success_url = reverse_lazy('create_pol')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'poezdka/list_polet_add.html'  #
    context_object_name = 'form'

    # context_object_name = 'polet_ttt' если не указать то контекст по умолчанию
    # будет object_list
    queryset = PoezdkaModel.objects.all()

# ОКНО № 3
class PoletDetail2(DetailView):
    ''' Отображение детализации маршрута при нажатии кнопки выводяться записи
    маршрута привязанные   к текущей записи полета '''


    model =  PoezdkaModel  # подключаем модель к базе данных
    # queryset = poezdka.objects.all()  # атрибут класса для фильтрации
    template_name = 'poezdka/detail_marshrut2.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
        context['marshrut'] = MarshrutModel.objects.filter(pezdka_id=nn)
        context['zagruzka'] = ModelZagruzka.objects.filter(marshrut_id=nn)
        # context['zagruz']=
        return context

    def get_success_url(self):  # функция перенаправления на страницу после
        # успешного изменения по именнованному url
        return reverse('list_poezdka_url')
