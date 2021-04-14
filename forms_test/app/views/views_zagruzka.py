from django.contrib import messages
from django.forms import modelformset_factory
from django.shortcuts import redirect, HttpResponseRedirect
from django.urls import reverse
from django.views.generic import CreateView, DeleteView, DetailView
from django.views.generic import ListView, UpdateView

from django.urls import reverse_lazy

from app.forms.form_zagruzka import FormVigruzka, FormZagruzka, BaseZagruzkaFormSet
from app.id_funkzia import kol_polet_zagruzka, id_polet_tekushi, id_polet_zagruzka
from app.models.model_polet_class import Marshrut_model, Polet_perevozka_model, PoputnoOrgani
# from app.models.model_polet_class import ModelVremiaVzleta, Model_vremia_posadki_class
# from app.forms.form_vremia import FormVremiaViezdaclass, FormVremiaPosadki
from app.models.model_polet_class import Model_vigruzka_klass, Model_zagruzka_klass

'''Модуль для добавления загрузки в точках посадки '''


class AddZagruzka(CreateView):
    model = Model_zagruzka_klass  # модель данных
    form_class = FormZagruzka  # форма на основе класса
    template_name = "zagruzka/add_zagruzka.html"  # шаблон от куда данные считываются
    # success_url = reverse_lazy('add_vremia_vzlet_url')  # интернет адрес по которому будет выполнено перенаправление
    formset = None  # начальное значение формы, не определено
    obj_marshrut = None
    form_set1 = None
    #queryset = Marshrut_model.objects.last()
    ''' метод гет для начального отображения окна (пустого)'''

    def get(self, request, *args, **kwargs):  # передаем в функцию

        # экземпляра класса реквест (данные содержащиеся в запросе)
        # и неопределнное количестов именнованных позиционных параметров

        nn = self.kwargs['pk']  # текущее значение id (Маршрута)

        marshrut, kov_tob = kol_polet_zagruzka(nn, Marshrut_model, Polet_perevozka_model, PoputnoOrgani)  # передаем функции

        """cоздаем экземпляр /modelformset_factory/ передаем в качестве параметров 
        модель базы данных, extra - сколько раз повторить элемент формы,/can_delete=True/ - элемент
        для отображения в форме пункта /удалить/, exclude - какие поля исключить"""
        # kol_tob=Polet_perevozka_model.objects.get(id_poezka)
        # dd=kol_tob.kol_poputo_organov
        # print(dd,"^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^")
        form_set1 = modelformset_factory(Model_zagruzka_klass, extra=kov_tob,
                                         can_delete=True, exclude=("zagruzka_is_save",),formset=BaseZagruzkaFormSet)#formset=BaseZagruzkaFormSet

        """ создаем экземпляр формы привязанный к текущему экземпляру объекта создания записи 
        и передаем параметры  /initial/ начальные параметры полей в виде словаря, queryset=Model_vremia_vzleta_class.objects.none() -
        означает что форма будет пустая, ранеевведенные данные не будут присутствовать"""
        self.formset = form_set1(initial=marshrut, queryset=Model_zagruzka_klass.objects.none())

        # self.formset = form_set1(queryset=Model_vremia_vzleta_class.objects.none())  # если не нужно выводить
        # значения из базы ----- ВЫВЕСТИ ПУСТУЮ ФОРМУ
        return super(AddZagruzka, self).get(request, *args, **kwargs)

    """метод post для передачи заполненной формы"""

    def post(self, request, *args, **kwargs):

        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi = id_polet_tekushi(nn, Marshrut_model)  # передаем функци
        # cоздаем экземпляр класса повторяющейся формы
        form_set = modelformset_factory(Model_zagruzka_klass,
                                        can_delete=True, exclude=("zagruzka_is_save",))
        self.formset = form_set(request.POST)  # текущему экземпляру формы передаем пришедшие
        # данные POST запроса (в виде словаря)
        if self.formset.is_valid():  # если метод формы is_valid принимает значение True
            # тоесть форма валидна то записываем форму
            self.formset.save()
            messages.api.add_message(request, messages.SUCCESS, "List of categories successfully changed")

            # url=reverse('detail_polet_2', args=[Model_zagruzka_klass.pk])
            # print(url, " XXXXXXX")
            # return redirect(['detail_polet_2/(?P<pk>[0-9]+)/$'])  # перенаправляем после успеха на нужный url
            # dd=self.model.pk
            #
            # print(dd.__dict__, ")))))")
            # return redirect('detail_polet_2/(?P<pk>[0-9]+)/$')
            # return HttpResponseRedirect(['detail_marshrut_zagruz_2/<int:pk>/'])
            # dd=reverse('detail_marshrut_zagruz_2')
            # print(dd, "значения реверса")
            return redirect('detail_polet_2', pk=id_tekushi)

            # return redirect(['detail_marshrut_zagruz_1/(?P<pk>[0-9]+)/$'])
            # по имени указанному в файле url


        else:  # если валидация не прошла выводи ошибку и с ранее введенными параметрами
            # снова отображаем форму
            messages.api.add_message(request, messages.SUCCESS, "Ошибка какаято!")
            return super(AddZagruzka, self).get(request, *args, **kwargs)

    ''' Функция для фрмирования контекста'''

    def get_context_data(self, **kwargs):

        # cоздается контекст 'formset' который передаеться форме
        # в шаблон передаем контекст и работаем с ним
        context = super(AddZagruzka, self).get_context_data(**kwargs)
        context['form'] = self.formset  # контекст формы
        # last =Polet_perevozka_model.objects.last()
        # context['polet']=last # контекст крайне записи полета
        # context ["marshrut"]=Marshrut_model.objects.filter(polet_id=last.id)
        return context


class ZagruzkaList(ListView):
    model = Model_zagruzka_klass
    paginate_by = 15
    context_object_name = 'polet_zagruzka'
    template_name = 'zagruzka/list_zagruzka.html'

    # def get_queryset(self):
    #     return Model_vremia_vzleta_class.objects.all()
    # def get_context_data(self, **kwargs):
    #     # В первую очередь получаем базовую реализацию контекста
    #     context = super(vzlet_list, self).get_context_data(**kwargs)
    #     context['polett_2'] = Model_vremia_vzleta_class.objects.all()
    #     return context

    def guery_set(self):
        return self.request.GET.get('pk')

    def get_success_url(self):
        return reverse('list_marshrut_url')


# класс уточнения одной записи в таблице

class ZagruzkaDetail(DetailView):
    # подключаем модель к базе данных
    model = Marshrut_model
    queryset = Marshrut_model.objects.all()  # атрибут класса для фильтрации
    template_name = 'zagruzka/detail_zagruzka.html'

    def guery_set(self):
        return self.request.GET.get('pk')

    # передает в шаблон объект posts которому моежт присвоен результат
    # фильтра любой таблицы (как доуточнение)

    """ функция для создания контекста 'vzlet' и передачи его в шаблон отображения 
    осуществляеться выборка значени маршрута для текуще записи"""

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)  # обращение к свойствам родителя
        nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
        context['vzlet1'] = Model_zagruzka_klass.objects.filter(marshrut_id=nn)  # все точки маршрута

        return context

    def get_success_url(self):  # функция перенаправления на страницу после
        # успешного изменения по именнованному url
        return reverse('list_poezdka_url')


# класс для редактирования записи в аблице
class ZagruzkaUpdate(UpdateView):
    model = Model_zagruzka_klass
    form_class = FormZagruzka
    template_name = 'zagruzka/update_zagruzka.html'

    # осуществляеться переход по ИМЕННОВАННОМУ идентификтору URL
    # сопоставленного пути в  url_polet.py (реверс , 'list_polet'
    # первращается в полный путь)
    # def get_success_url(self):
    #     return reverse('list_marshrut_url')
    def get_success_url(self):

        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi=id_polet_zagruzka(nn, Model_zagruzka_klass, Marshrut_model)
        return reverse('detail_polet', args=[id_tekushi])

# класс удаления записи, осущетсвляеться через polet_list.html
class ZagruzkaDelete(DeleteView):
    model = Model_zagruzka_klass
    form_class = FormZagruzka
    template_name = 'zagruzka/delete_zagruzka.html'
    success_message = 'изменены'

    def get_success_url(self):
        return reverse('list_marshrut_url')


'''Модуль для добавления выгрузки в точках посадки '''


class AddVigruzka(CreateView):
    model = Model_vigruzka_klass  # модель данных
    form_class = FormVigruzka  # форма на основе класса
    template_name = "zagruzka/add_zagruzka.html"  # шаблон от куда данные считываются
    # success_url = reverse_lazy('add_vremia_vzlet_url')  # интернет адрес по которому будет выполнено перенаправление
    formset = None  # начальное значение формы, не определено
    obj_marshrut = None
    form_set1 = None

    ''' метод гет для начального отображения окна (пустого)'''

    def get(self, request, *args, **kwargs):  # передаем в функцию

        # экземпляра класса реквест (данные содержащиеся в запросе)
        # и неопределнное количестов именнованных позиционных параметров

        """cоздаем экземпляр /modelformset_factory/ передаем в качестве параметров 
        модель базы данных, extra - сколько раз повторить элемент формы,/can_delete=True/ - элемент
        для отображения в форме пункта /удалить/, exclude - какие поля исключить"""

        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        marshrut1, kov_tob = kol_polet_zagruzka(nn, Marshrut_model, Polet_perevozka_model, PoputnoOrgani)


        form_set1 = modelformset_factory(Model_vigruzka_klass, extra=kov_tob,
                                         can_delete=True, exclude=("vigruzka_is_save",))

        """ создаем экземпляр формы привязанный к текущему экземпляру объекта создания записи 
        и передаем параметры  /initial/ начальные параметры полей в виде словаря, queryset=Model_vremia_vzleta_class.objects.none() -
        означает что форма будет пустая, ранеевведенные данные не будут присутствовать"""
        self.formset = form_set1(initial=marshrut1, queryset=Model_vigruzka_klass.objects.none())
        # self.formset = form_set1(queryset=Model_vremia_vzleta_class.objects.none())  # если не нужно выводить
        # значения из базы ----- ВЫВЕСТИ ПУСТУЮ ФОРМУ
        return super(AddVigruzka, self).get(request, *args, **kwargs)

    """метод post для передачи заполненной формы"""

    def post(self, request, *args, **kwargs):

        # cоздаем экземпляр класса повторяющейся формы
        form_set = modelformset_factory(Model_vigruzka_klass,
                                        can_delete=True, exclude=("vigruzka_is_save",))
        self.formset = form_set(request.POST)  # текущему экземпляру формы передаем пришедшие
        # данные POST запроса (в виде словаря)
        if self.formset.is_valid():  # если метод формы is_valid принимает значение True
            # тоесть форма валидна то записываем форму
            self.formset.save()
            messages.api.add_message(request, messages.SUCCESS, "List of categories successfully changed")
            return redirect("add_polet")  # перенаправляем после успеха на нужный url
            # по имени указанному в файле url
        else:  # если валидация не прошла выводи ошибку и с ранее введенными параметрами
            # снова отображаем форму
            messages.api.add_message(request, messages.SUCCESS, "Ошибка какаято!")
            return super(AddVigruzka, self).get(request, *args, **kwargs)

    ''' Функция для фрмирования контекста'''

    def get_context_data(self, **kwargs):

        # cоздается контекст 'formset' который передаеться форме
        # в шаблон передаем контекст и работаем с ним
        context = super(AddVigruzka, self).get_context_data(**kwargs)
        context['form'] = self.formset  # контекст формы
        # last =Polet_perevozka_model.objects.last()
        # context['polet']=last # контекст крайне записи полета
        # context ["marshrut"]=Marshrut_model.objects.filter(polet_id=last.id)
        return context


class VigruzkaList(ListView):
    model = Model_vigruzka_klass
    paginate_by = 15
    context_object_name = 'polet_zagruzka'
    template_name = 'zagruzka/list_zagruzka.html'

    # def get_queryset(self):
    #     return Model_vremia_vzleta_class.objects.all()
    # def get_context_data(self, **kwargs):
    #     # В первую очередь получаем базовую реализацию контекста
    #     context = super(vzlet_list, self).get_context_data(**kwargs)
    #     context['polett_2'] = Model_vremia_vzleta_class.objects.all()
    #     return context

    def guery_set(self):
        return self.request.GET.get('pk')

    def get_success_url(self):
        return reverse('list_marshrut_url')


# класс уточнения одной записи в таблице
class VigruzkaDetail(DetailView):
    # подключаем модель к базе данных
    model = Marshrut_model
    queryset = Marshrut_model.objects.all()  # атрибут класса для фильтрации
    template_name = 'zagruzka/detail_vigruzka.html'

    def guery_set(self):
        return self.request.GET.get('pk')

    # передает в шаблон объект posts которому моежт присвоен результат
    # фильтра любой таблицы (как доуточнение)

    """ функция для создания контекста 'vzlet' и передачи его в шаблон отображения 
    осуществляеться выборка значени маршрута для текуще записи"""

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)  # обращение к свойствам родителя
        nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
        context['vzlet1'] = Model_vigruzka_klass.objects.filter(marshrut_id=nn)  # все точки маршрута

        return context

    def get_success_url(self):  # функция перенаправления на страницу после
        # успешного изменения по именнованному url
        return reverse('list_poezdka_url')


# класс для редактирования записи в аблице
class VigruzkaUpdate(UpdateView):
    model = Model_vigruzka_klass
    form_class = FormVigruzka
    template_name = 'zagruzka/update_zagruzka.html'

    # осуществляеться переход по ИМЕННОВАННОМУ идентификтору URL
    # сопоставленного пути в  url_polet.py (реверс , 'list_polet'
    # первращается в полный путь)
    # def get_success_url(self):
    #     return reverse('list_marshrut_url')
    def get_success_url(self):

        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi=id_polet_zagruzka(nn, Model_vigruzka_klass, Marshrut_model)
        return reverse('detail_polet', args=[id_tekushi])


# класс удаления записи, осущетсвляеться через polet_list.html
class VigruzkakaDelete(DeleteView):
    model = Model_vigruzka_klass
    form_class = FormVigruzka
    template_name = 'zagruzka/delete_zagruzka.html'
    success_message = 'изменены'

    def get_success_url(self):
        return reverse('list_marshrut_url')
