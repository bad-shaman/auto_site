# библиотека вывода сообщений
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages

from django.forms import modelformset_factory
from django.shortcuts import redirect
from django.urls import  reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView
from django.views.generic import ListView, UpdateView
from app.models.model_polet import PoletModel, MarshrutModel, ModelZagruzka, ModelVremiaVzleta, ModelVremiaPosadki
from app.forms.forms_polet import FormPolet, FormMarshrut
from app.id_funkzia import inizial_marshrut, polet_in_marshrut_install, id_polet_tekushi


# Окно № 1
# Наследуемся от класса вывода сообщений и создания объектов
class AddPolet(SuccessMessageMixin,CreateView):
    """ Добавление данных о поездке
    """

    model = PoletModel  # модель данных
    form_class = FormPolet  # бланк формы используемой для ввода данных
    template_name = "polet/add_polet.html"  # шаблон куда данные записываются
    # вывод сообщения в окне о добавлении информации
    success_message = "Данные полета добавлены в базу"

    # в случае успешного добавления
    # функция reverse_lazy  создает
    # путь по значению 'add_marshrut' из параметров "url_polet_all.html"
    # в случае успешного добавления (реверс обратное преобразование)
    success_url = reverse_lazy(
        'add_perevezeno_tob')  # интернет адрес (именованный) по которому будет выполнено перенаправление после выполнения

class PoletListView(ListView):  # Класс


    # тоесть параметры выбоки записей для представления и добавляем параметры  модели, поля и адреса
    model = PoletModel  # Модель для наследования
    fields = '__all__'  # поля отображения
    # success_url = reverse_lazy('create_pol')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'polet/list_polet.html'  #
    context_object_name = 'form'

    # context_object_name = 'polet_ttt' если не указать то контекст по умолчанию
    # будет object_list
    queryset = PoletModel.objects.all()

    # def get_context_data(self, **kwargs):
    #     context = super(PoletListView,self).get_context_data(**kwargs)
    #     context['form']=self.queryset
    #     return context

class PoletUpdateView(UpdateView):


    model = PoletModel  # подключаем модель к базе данных
    form_class = FormPolet  # бланк формы используемой для ввода данных
    template_name = 'polet/update_polet.html'  # шаблон куда данные записываются

    def get_success_url(self):
        return reverse('list_polet_url')

class PoletDeleteView(DeleteView):
    """КЛАСС удаления текущей записи"""


    # тоесть параметры выбоки записей для представления и добавляем параметры  модели, поля и адреса
    model = PoletModel  # Модель для наследования
    fields = '__all__'  # поля отображения
    success_url = reverse_lazy('list_polet_url')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'polet/delete_polet.html'
    success_msg = 'Запись удалена'


# ОКНО № 2
class PoletDetail(DetailView):
    ''' Отображение детализации маршрута при нажатии кнопки выводяться записи
    маршрута привязанные   к текущей записи полета '''


    model = PoletModel  # подключаем модель к базе данных
    # queryset = poezdka.objects.all()  # атрибут класса для фильтрации
    template_name = 'polet/detail_marshrut.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
        context['marshrut'] = MarshrutModel.objects.filter(polet_id=nn) # кверисет(список)
        # пунктов всего маршрута
        marshrut=MarshrutModel.objects.filter(polet_id=nn)
        marshrut_status=marshrut.last()
        print(marshrut_status, "cтатус")
        context["status"]=marshrut_status

        return context

    def get_success_url(self):  # функция перенаправления на страницу после
        # успешного изменения по именнованному url
        return reverse('list_polet_url')


# ОКНО № 3
class PoletDetail2(DetailView):
    ''' Отображение детализации маршрута при нажатии кнопки выводяться записи
    маршрута привязанные   к текущей записи полета '''


    model = PoletModel  # подключаем модель к базе данных
    # queryset = poezdka.objects.all()  # атрибут класса для фильтрации
    template_name = 'polet/detail_marshrut2.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
        context['marshrut'] = MarshrutModel.objects.filter(polet_id=nn)
        context['zagruzka'] = ModelZagruzka.objects.filter(marshrut_id=nn)
        # context['zagruz']=
        return context

    def get_success_url(self):  # функция перенаправления на страницу после
        # успешного изменения по именнованному url
        return reverse('list_poezdka_url')



# РАЗДЕЛ МАРШРУТА
class AddMarshrut(CreateView):
    model = MarshrutModel  # модель данных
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

        id_poezka, zl, init, kol_tob = inizial_marshrut(
            PoletModel,
            MarshrutModel)  # соответственно передаем значения из функции переменным /id_poezka, zl/
        zl = zl + 1
        # ФУНКЦИЯ /id_poezka/ айди последней записи базы /Polet_perevozka_model/,
        # /zl/ количество полетов
        # /init/ список точек маршрута

        """cоздаем экземпляр /modelformset_factory/ передаем в качестве параметров 
        модель базы данных, extra - сколько раз повторить элемент формы,/can_delete=True/ - элемент
        для отображения в форме пункта /удалить/, exclude - какие поля исключить"""
        form_set1 = modelformset_factory(MarshrutModel, extra=zl,
                                         can_delete=True, exclude=("marshrut_is_save",),form=FormMarshrut,)

        #zl - количество полетов
        init = polet_in_marshrut_install(zl, PoletModel)  # функция для создания списка точек маршрута и передачу
        # их в качестве начальных значений в форму каждое поле /polet/
        # таблицы MarshrutModel будет иметь последнее значение для всех окон

        """ создаем экземпляр формы привязанный к текущему экземпляру объекта создания записи 
        и передаем параметры  /initial/ начальные параметры полей в виде словаря, queryset=Model_vremia_vzleta_class.objects.none() -
        означает что форма будет пустая, ранеевведенные данные не будут присутствовать"""
        self.formset = form_set1(initial=init, queryset=MarshrutModel.objects.none())
        # self.formset = form_set1(queryset=Model_vremia_vzleta_class.objects.none())  # если не нужно выводить
        # значения из базы ----- ВЫВЕСТИ ПУСТУЮ ФОРМУ

        return super(AddMarshrut, self).get(request, *args, **kwargs)


    def post(self, request, *args, **kwargs):
        """метод post для передачи заполненной формы"""
        id_poezka, zl, init, kol_tob = inizial_marshrut(
            PoletModel,
            MarshrutModel)  # соответственно передаем значения из функции переменным /id_poezka, zl/
        zl = zl + 1
        # cоздаем экземпляр класса повторяющейся формы

        form_set = modelformset_factory(MarshrutModel, extra=zl,
                                         can_delete=True, exclude=("marshrut_is_save",),form=FormMarshrut,)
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
        last = PoletModel.objects.last()# последняя запись таблицы /PoletModel/
        context["marshrut"] = MarshrutModel.objects.filter(polet_id=last.id)# контекст для
        # вывода в шаблоне текущего маршрута
        return context

# детализация марщрута вывод данных о времени
class MarshrutDetailVzlet(DetailView):  # класс уточнения одной записи в таблице
    model = MarshrutModel  # подключаем модель к базе данных
    queryset = MarshrutModel.objects.all()  # атрибут класса для фильтрации
    template_name = 'marshrut/detail_marshrut_vzlet.html'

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
        return reverse('list_polet_url')

class MarshrutDetailPosadka(DetailView):  # класс уточнения одной записи в таблице
    model = MarshrutModel  # подключаем модель к базе данных
    queryset = MarshrutModel.objects.all()  # атрибут класса для фильтрации
    template_name = 'marshrut/detail_marshrut_posadka.html'

    def guery_set(self):
        return self.request.GET.get('pk')

    """ функция для создания контекста 'vzlet' и передачи его в шаблон отображения 
    осуществляеться выборка значени маршрута для текуще записи"""

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)  # обращение к свойствам родителя
        nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
        context['vzlet1'] = ModelVremiaPosadki.objects.filter(marshrut_id=nn)  # все точки маршрута

        return context

    def get_success_url(self):  # функция перенаправления на страницу после
        # успешного изменения по именнованному url
        return reverse('list_polet_url')



class MarshrutUpdate(UpdateView):  # класс для редактирования записи в аблице
    model = MarshrutModel
    form_class = FormMarshrut  # класс формы необходимы для передачи в шаблон
    template_name = 'marshrut/update_marshrut.html'

    def get_success_url(self):  # функция перенаправления на страницу после
        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi = id_polet_tekushi(nn, MarshrutModel)  # передаем в функцию
        # текущее значение айди маршрута и модель / Marshrut_model/ и на
        # выходе получаем айди текущей главной записи

        # print(id_tekushi, "ТЕКУЩИЙ АЙДИ", reverse('detail_polet', args=[nn]))

        # на основании именнованных маршрутов в файле /url/ формируем интернет
        # адрес передаем в качестве параметра позиционную последовательность параметров
        # а именно полученной значение айди главной записи

        # выбока
        rtt = MarshrutModel.objects.select_related('polet').get(id=nn)
        # rtt=ModelZagruzka.objects.select_related('marshrut').get(pk)
        print(rtt,"((((")
        # for ss in rtt:
        #     print(ss, ' Cелект____')
        return reverse('detail_polet_url', args=[id_tekushi])



class MarshrutDelete(DeleteView):  # класс удаления записи, осущетсвляеться через polet_viezdlist.html
    model = MarshrutModel
    form_class = FormMarshrut
    template_name = 'marshrut/delete_marshrut.html'
    success_message = 'изменены'

    def get_success_url(self):
        return reverse('list_marshrut_url')

# Класс для добавления дополнительных сведений к маршруту или полету
class PoletListAdd(ListView):
    ''' Класс для обеспечения добавления допол. сведений'''

    model = PoletModel  # Модель для наследования
    fields = '__all__'  # поля отображения
    # success_url = reverse_lazy('create_pol')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'polet/list_polet_add.html'  #
    context_object_name = 'form'

    # context_object_name = 'polet_ttt' если не указать то контекст по умолчанию
    # будет object_list
    queryset = PoletModel.objects.all()
