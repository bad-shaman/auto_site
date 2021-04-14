from django.contrib import messages
from django.forms import modelformset_factory
from django.shortcuts import redirect, HttpResponseRedirect
from django.urls import reverse_lazy, reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView
from django.views.generic import ListView, UpdateView

from app.forms.forms_polet import FormPolet, FormMarshrut, FormPolet1
from app.id_funkzia import kol_polet, id_polet_tekushi
from app.models.model_polet_class import ModelVremiaVzleta, Model_vremia_posadki_class
from app.models.model_polet_class import Model_zagruzka_klass
from app.models.model_polet_class import Polet_perevozka_model, Marshrut_model


def add_install(zl):  # функция создает список  с начальными значениями
    # поля /polet/ оно равно последнему элементу в таблице /Polet_perevozka_model/
    initiall = []
    ddd=Marshrut_model.objects.select_related().all()
    sss=Polet_perevozka_model.objects.select_related().all()
    for number in range(zl):
        dfff = {'polet': Polet_perevozka_model.objects.last()}
        initiall.append(dfff)
    return initiall


# ВНИМАНИЕ last() не точный вариант нужно устанавливаь по ади
def install_marshrut(zl):
    # поля /polet/ оно равно последнему элементу в таблице /Marshrut_model/
    initiall = []
    for number in range(zl):
        dfff = {'marshrut': Marshrut_model.objects.last()}
        initiall.append(dfff)
    return initiall


class AddPolet(CreateView):
    """ Добавление данных о поездке
    """
    model = Polet_perevozka_model  # модель данных
    form_class = FormPolet  # бланк формы используемой для ввода данных
    template_name = "polet/add_polet.html"  # шаблон куда данные записываются

    # в случае успешного добавления
    # функция reverse_lazy  создает
    # путь по значению 'add_marshrut' из параметров "url_poezdka.html"
    # в случае успешного добавления (реверс обратное преобразование)
    ddd=Marshrut_model.objects.select_related().all()
    sss=Polet_perevozka_model.objects.select_related().all()
    print(ddd,"XXXXXXXXXXXXXXXXXXXXXXXXXX",sss)

    success_url = reverse_lazy(
        'add_poputno')  # интернет адрес (именованный) по которому будет выполнено перенаправление после выполнения


class PoletListView(ListView):  # Класс
    # тоесть параметры выбоки записей для представления и добавляем параметры  модели, поля и адреса
    model = Polet_perevozka_model  # Модель для наследования
    fields = '__all__'  # поля отображения
    # success_url = reverse_lazy('create_pol')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'polet/list_polet.html'  #
    context_object_name = 'form'

    # context_object_name = 'polet_ttt' если не указать то контекст по умолчанию
    # будет object_list
    queryset = Polet_perevozka_model.objects.all()

    # def get_context_data(self, **kwargs):
    #     context = super(PoletListView,self).get_context_data(**kwargs)
    #
    #     context['form']=self.queryset
    #     return context


class PoletListView2(ListView):  # Класс
    # тоесть параметры выбоки записей для представления и добавляем параметры  модели, поля и адреса
    model = Polet_perevozka_model  # Модель для наследования
    fields = '__all__'  # поля отображения
    # success_url = reverse_lazy('create_pol')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'polet/list_polet2.html'  #
    context_object_name = 'form'

    # context_object_name = 'polet_ttt' если не указать то контекст по умолчанию
    # будет object_list
    queryset = Polet_perevozka_model.objects.all()

    # nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
    # # # if
    # context['marshrut'] = Marshrut_model.objects.filter(polet_id=nn)
    #
    # last =Polet_perevozka_model.objects.last()
    # #a1=Polet_perevozka_model.objects.prefetch_related('marshrut')
    # # a1 = Polet_perevozka_model.objects.filter('marshrut__model_vremia_posadki_class_set')
    # context['polet']=last # контекст крайне записи полета
    # # context ["marshrut"]=a1
    # return context



"""Класс изменения текущей записи"""


class PoletUpdateView(UpdateView):
    model = Polet_perevozka_model  # подключаем модель к базе данных
    form_class = FormPolet1  # бланк формы используемой для ввода данных
    template_name = 'update_polet.html'  # шаблон куда данные записываются

    def get_success_url(self):
        return reverse('list_poezdka_url')


"""КЛАСС удаления текущей записи"""


class PoletDeleteView(DeleteView):
    # тоесть параметры выбоки записей для представления и добавляем параметры  модели, поля и адреса
    model = Polet_perevozka_model  # Модель для наследования
    fields = '__all__'  # поля отображения
    success_url = reverse_lazy('list_poezdka_url')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'delete_polet.html'
    success_msg = 'Запись удалена'


# ОКНО № 2
class PoletDetail(DetailView):
    ''' Отображение детализации маршрута при нажатии кнопки выводяться записи
    маршрута привязанные   к текущей записи полета '''
    model = Polet_perevozka_model  # подключаем модель к базе данных
    # queryset = poezdka.objects.all()  # атрибут класса для фильтрации
    template_name = 'polet/detail_marshrut.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
        context['marshrut'] = Marshrut_model.objects.filter(polet_id=nn)
        # ddd=ModelVremiaVzleta.objects.filter(marshrut_id=nn)
        #
        # context['vzlet11']=ddd

        return context

    def get_success_url(self):  # функция перенаправления на страницу после
        # успешного изменения по именнованному url
        return reverse('list_poezdka_url')


# ОКНО № 3
class PoletDetail2(DetailView):
    ''' Отображение детализации маршрута при нажатии кнопки выводяться записи
    маршрута привязанные   к текущей записи полета '''
    model = Polet_perevozka_model  # подключаем модель к базе данных
    # queryset = poezdka.objects.all()  # атрибут класса для фильтрации
    template_name = 'polet/detail_marshrut2.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
        context['marshrut'] = Marshrut_model.objects.filter(polet_id=nn)
        context['zagruzka'] = Model_zagruzka_klass.objects.filter(marshrut_id=nn)
        # ddd=ModelVremiaVzleta.objects.filter(marshrut_id=nn)
        #
        # context['vzlet11']=ddd

        return context

    def get_success_url(self):  # функция перенаправления на страницу после
        # успешного изменения по именнованному url
        return reverse('list_poezdka_url')


''' ДОБАВЛЕНИЕ ЭЛЕМЕНТОВ МАРШРУТА'''


class AddMarshrut(CreateView):
    model = Marshrut_model  # модель данных
    form_class = FormMarshrut  # форма на основе класса
    template_name = "marshrut/add_marshrut.html"  # шаблон от куда данные считываются
    # success_url = reverse_lazy('add_vremia_vzlet_url')  # интернет адрес по которому будет выполнено перенаправление
    formset = None  # начальное значение формы, не определено
    obj_marshrut = None
    form_set1 = None

    ''' метод гет для начального отображения окна (пустого)'''

    def get(self, request, *args, **kwargs):  # передаем в функцию
        # экземпляра класса реквест (данные содержащиеся в запросе)
        # и неопределнное количестов именнованных позиционных параметров

        id_poezka, zl, init, kol_tob = kol_polet(
            Polet_perevozka_model,
            Marshrut_model)  # соответственно передаем значения из функции переменным /id_poezka, zl/
        zl = zl + 1
        # ФУНКЦИЯ /id_poezka/ айди последней записи базы /Polet_perevozka_model/,
        # /zl/ количество полетов
        # /init/ список точек маршрута

        """cоздаем экземпляр /modelformset_factory/ передаем в качестве параметров 
        модель базы данных, extra - сколько раз повторить элемент формы,/can_delete=True/ - элемент
        для отображения в форме пункта /удалить/, exclude - какие поля исключить"""
        form_set1 = modelformset_factory(Marshrut_model, extra=zl,
                                         can_delete=True, exclude=("marshrut_is_save",))

        init = add_install(zl)  # функция для создания списка точек маршрута и передачу
        # их в качестве начальных значений в форму

        """ создаем экземпляр формы привязанный к текущему экземпляру объекта создания записи 
        и передаем параметры  /initial/ начальные параметры полей в виде словаря, queryset=Model_vremia_vzleta_class.objects.none() -
        означает что форма будет пустая, ранеевведенные данные не будут присутствовать"""
        self.formset = form_set1(initial=init, queryset=Marshrut_model.objects.none())
        # self.formset = form_set1(queryset=Model_vremia_vzleta_class.objects.none())  # если не нужно выводить
        # значения из базы ----- ВЫВЕСТИ ПУСТУЮ ФОРМУ

        return super(AddMarshrut, self).get(request, *args, **kwargs)

    """метод post для передачи заполненной формы"""

    def post(self, request, *args, **kwargs):
        # initial = [{'marshrut': "iiiii"}]

        # cоздаем экземпляр класса повторяющейся формы
        form_set = modelformset_factory(Marshrut_model,
                                        can_delete=True, exclude=("marshrut_is_save",))

        self.formset = form_set(request.POST)  # текущему экземпляру формы передаем пришедшие
        # данные POST запроса (в виде словаря)
        if self.formset.is_valid():  # если метод формы is_valid принимает значение True
            # тоесть форма валидна то записываем форму
            self.formset.save()
            messages.api.add_message(request, messages.SUCCESS, "List of categories successfully changed")
            return redirect("add_vzlet_url")  # перенаправляем после успеха на нужный url
            # по имени указанному в файле url
        else:  # если валидация не прошла выводи ошибку и с ранее введенными параметрами
            # снова отображаем форму
            messages.api.add_message(request, messages.SUCCESS, "Ошибка!")
            return super(AddMarshrut, self).get(request, *args, **kwargs)

            # cоздается контекст 'formset' который передаеться форме

    # в шаблон передаем контекст и работаем с ним
    def get_context_data(self, **kwargs):
        context = super(AddMarshrut, self).get_context_data(**kwargs)
        context['form'] = self.formset  # контекст формы
        last = Polet_perevozka_model.objects.last()
        context['polet'] = last  # контекст крайне записи полета
        context["marshrut"] = Marshrut_model.objects.filter(polet_id=last.id)

        return context


class MarshrutList(ListView):  # класс вывода элементо бд на страницу
    model = Marshrut_model  # модель таблицы данных о маршруте
    paginate_by = 15  # пагинатор (сколько записей будет на странице)
    context_object_name = 'form'  # имя контекста доступное в шаблоне /marshrut/list_marshrut.html/
    template_name = 'marshrut/marshrut_list.html'  # расположение шабона в проекте

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     nn=self.kwargs['pk'] # текущее значения ади главной таблицы (таблицы )
    #     context['marshrut'] = Marshrut_model.objects.filter(polet_id=nn)
    #     # ddd=ModelVremiaVzleta.objects.filter(marshrut_id=nn)
    #     #
    #     # context['vzlet11']=ddd
    #
    #     return context


# детализация марщрута вывод данных о времени
class MarshrutDetail(DetailView):  # класс уточнения одной записи в таблице
    model = Marshrut_model  # подключаем модель к базе данных
    queryset = Marshrut_model.objects.all()  # атрибут класса для фильтрации
    template_name = 'marshrut/detail_marshrut.html'

    def guery_set(self):
        return self.request.GET.get('pk')

    """ функция для создания контекста 'vzlet' и передачи его в шаблон отображения 
    осуществляеться выборка значени маршрута для текуще записи"""

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)  # обращение к свойствам родителя
        nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
        context['vzlet1'] = ModelVremiaVzleta.objects.filter(marshrut_id=nn)  # все точки маршрута

        return context

    def get_success_url(self):  # функция перенаправления на страницу после
        # успешного изменения по именнованному url
        return reverse('list_poezdka_url')


class MarshrutDetailPosadka(DetailView):  # класс уточнения одной записи в таблице
    model = Marshrut_model  # подключаем модель к базе данных
    queryset = Marshrut_model.objects.all()  # атрибут класса для фильтрации
    template_name = 'marshrut/detail_marshrut_posadka.html'

    def guery_set(self):
        return self.request.GET.get('pk')

    """ функция для создания контекста 'vzlet' и передачи его в шаблон отображения 
    осуществляеться выборка значени маршрута для текуще записи"""

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)  # обращение к свойствам родителя
        nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
        context['vzlet1'] = Model_vremia_posadki_class.objects.filter(marshrut_id=nn)  # все точки маршрута

        return context

    def get_success_url(self):  # функция перенаправления на страницу после
        # успешного изменения по именнованному url
        return reverse('list_poezdka_url')


class MarshrutListZagruzka(ListView):  # класс вывода элементо бд на страницу
    model = Marshrut_model  # модель таблицы данных о маршруте
    paginate_by = 15  # пагинатор (сколько записей будет на странице)
    context_object_name = 'form'  # имя контекста доступное в шаблоне /marshrut/list_marshrut.html/
    template_name = 'zagruzka/marshrut_list_zagruzka.html'  # расположение шабона в проекте


# class MarshrutDetailZagruzka(DetailView):# класс уточнения одной записи в таблице
#     model =Marshrut_model # подключаем модель к базе данных
#     #queryset = Marshrut_model.objects.all()  # атрибут класса для фильтрации
#     template_name = 'zagruzka/detail_marshrut_zagruzka.html'
#
#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs) # обращение к свойствам родителя
#         nn=self.kwargs['pk'] # текущее значения ади главной таблицы (таблицы )
#         context['vzlet1'] =ModelVremiaVzleta.objects.filter(marshrut_id=nn) # все точки маршрута
#

# def guery_set(self):
#     return self.request.GET.get('pk')
#
# """ функция для создания контекста 'vzlet' и передачи его в шаблон отображения
# осуществляеться выборка значени маршрута для текуще записи"""
# def get_context_data(self, **kwargs):
#     context = super().get_context_data(**kwargs) # обращение к свойствам родителя
#     nn=self.kwargs['pk'] # текущее значения ади главной таблицы (таблицы )
#     context['vzlet1'] =ModelVremiaVzleta.objects.filter(marshrut_id=nn) # все точки маршрута
#
#     return context
# def get_success_url(self): # функция перенаправления на страницу после
#     # успешного изменения по именнованному url
#     return reverse('list_poezdka_url')
#


class MarshrutUpdate(UpdateView):  # класс для редактирования записи в аблице
    model = Marshrut_model
    form_class = FormMarshrut  # класс формы необходимы для передачи в шаблон
    template_name = 'marshrut/update_marshrut.html'

    def get_success_url(self):  # функция перенаправления на страницу после
        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi = id_polet_tekushi(nn, Marshrut_model)  # передаем в функцию
        # текущее значение айди маршрута и модель / Marshrut_model/ и на
        # выходе получаем айди текущей главной записи

        # print(id_tekushi, "ТЕКУЩИЙ АЙДИ", reverse('detail_polet', args=[nn]))

        # на основании именнованных маршрутов в файле /url/ формируем интернет
        # адрес передаем в качестве параметра позиционную последовательность параметров
        # а именно полученной значение айди главной записи
        return reverse('detail_polet', args=[id_tekushi])


class MarshrutDelete(DeleteView):  # класс удаления записи, осущетсвляеться через polet_viezdlist.html
    model = Marshrut_model
    form_class = FormMarshrut
    template_name = 'marshrut/delete_marshrut.html'
    success_message = 'изменены'

    def get_success_url(self):
        return reverse('list_marshrut_url')
