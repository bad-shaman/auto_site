from django.urls import reverse
from django.views.generic import ListView, UpdateView
from django.views.generic import CreateView, DeleteView, DetailView
from django.forms import modelformset_factory
from django.shortcuts import redirect
from django.contrib import messages

from app.models.model_polet_class import Marshrut_model, Polet_perevozka_model
#from app.models.model_polet_class import ModelVremiaVzleta, Model_vremia_posadki_class
#from app.forms.form_vremia import FormVremiaViezdaclass, FormVremiaPosadki
from app.models.model_polet_class import  Model_vigruzka_klass,Model_zagruzka_klass
from app.forms.form_zagruzka import FormVigruzka, FormZagruzka

from app.id_funkzia import kol_polet

'''Модуль для добавления загрузки в точках посадки '''
class AddZagruzka(CreateView):


    model = Model_zagruzka_klass  # модель данных
    form_class = FormZagruzka  # форма на основе класса
    template_name = "zagruzka/add_zagruzka.html"  # шаблон от куда данные считываются
    #success_url = reverse_lazy('add_vremia_vzlet_url')  # интернет адрес по которому будет выполнено перенаправление
    formset = None  # начальное значение формы, не определено
    obj_marshrut = None
    form_set1 = None

    ''' метод гет для начального отображения окна (пустого)'''
    def get(self, request, *args, **kwargs):# передаем в функцию

        # экземпляра класса реквест (данные содержащиеся в запросе)
        # и неопределнное количестов именнованных позиционных параметров
        id_poezka, zl,  init = kol_polet(Polet_perevozka_model, Marshrut_model)  # ПОЛЬЗОВАТЕЛЬСКАЯ
        # ФУНКЦИЯ /id_poezka/ айди последней записи базы /Polet_perevozka_model/,
        # /zl/ количество полетов
        # /init/ список точек маршрута (элементы для инициализации начальных значений
        # формы)

        """cоздаем экземпляр /modelformset_factory/ передаем в качестве параметров 
        модель базы данных, extra - сколько раз повторить элемент формы,/can_delete=True/ - элемент
        для отображения в форме пункта /удалить/, exclude - какие поля исключить"""
        form_set1 = modelformset_factory(Model_zagruzka_klass, extra=zl,
                                         can_delete=True, exclude=("zagruzka_is_save",))
        init=init[:-1] # удаляем конечную точку маршрута так как там только посадка
        # и нет взлета
        """ создаем экземпляр формы привязанный к текущему экземпляру объекта создания записи 
        и передаем параметры  /initial/ начальные параметры полей в виде словаря, queryset=Model_vremia_vzleta_class.objects.none() -
        означает что форма будет пустая, ранеевведенные данные не будут присутствовать"""
        self.formset=form_set1(initial=init, queryset=Model_zagruzka_klass.objects.none())
                                                # self.formset = form_set1(queryset=Model_vremia_vzleta_class.objects.none())  # если не нужно выводить
                                            # значения из базы ----- ВЫВЕСТИ ПУСТУЮ ФОРМУ
        return super(AddZagruzka, self).get(request, *args, **kwargs)

    """метод post для передачи заполненной формы"""
    def post(self, request, *args, **kwargs):

        # cоздаем экземпляр класса повторяющейся формы
        form_set = modelformset_factory(Model_zagruzka_klass,
                                         can_delete=True, exclude=("zagruzka_is_save",))
        self.formset = form_set(request.POST)# текущему экземпляру формы передаем пришедшие
        # данные POST запроса (в виде словаря)
        if self.formset.is_valid(): # если метод формы is_valid принимает значение True
            # тоесть форма валидна то записываем форму
            self.formset.save()
            messages.api.add_message(request, messages.SUCCESS, "List of categories successfully changed")
            return redirect("add_vigruzka_url") # перенаправляем после успеха на нужный url
            # по имени указанному в файле url
        else: # если валидация не прошла выводи ошибку и с ранее введенными параметрами
            # снова отображаем форму
            messages.api.add_message(request, messages.SUCCESS, "Ошибка какаято!")
            return super(AddZagruzka, self).get(request, *args, **kwargs)

    ''' Функция для фрмирования контекста'''
    def get_context_data(self, **kwargs):

        # cоздается контекст 'formset' который передаеться форме
        # в шаблон передаем контекст и работаем с ним
        context = super(AddZagruzka, self).get_context_data(**kwargs)
        context['form'] = self.formset # контекст формы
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
    model = Model_zagruzka_klass
    queryset = Model_zagruzka_klass.objects.all()  # атрибут класса для фильтрации
    template_name = 'zagruzka/detail_zagruzka.html'

    def guery_set(self):
        return self.request.GET.get('pk')

    # передает в шаблон объект posts которому моежт присвоен результат
    # фильтра любой таблицы (как доуточнение)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['postss'] = Polet_perevozka_model.objects.all()
        return context

# класс для редактирования записи в аблице
class ZagruzkaUpdate(UpdateView):

    model = Model_zagruzka_klass
    form_class = FormZagruzka
    template_name = 'zagruzka/update_zagruzka.html'

    # осуществляеться переход по ИМЕННОВАННОМУ идентификтору URL
    # сопоставленного пути в  url_polet.py (реверс , 'list_polet'
    # первращается в полный путь)
    def get_success_url(self):
        return reverse('list_marshrut_url')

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
    #success_url = reverse_lazy('add_vremia_vzlet_url')  # интернет адрес по которому будет выполнено перенаправление
    formset = None  # начальное значение формы, не определено
    obj_marshrut = None
    form_set1 = None

    ''' метод гет для начального отображения окна (пустого)'''
    def get(self, request, *args, **kwargs):# передаем в функцию

        # экземпляра класса реквест (данные содержащиеся в запросе)
        # и неопределнное количестов именнованных позиционных параметров
        id_poezka, zl,  init = kol_polet(Polet_perevozka_model, Marshrut_model)  # ПОЛЬЗОВАТЕЛЬСКАЯ
        # ФУНКЦИЯ /id_poezka/ айди последней записи базы /Polet_perevozka_model/,
        # /zl/ количество полетов
        # /init/ список точек маршрута (элементы для инициализации начальных значений
        # формы)

        """cоздаем экземпляр /modelformset_factory/ передаем в качестве параметров 
        модель базы данных, extra - сколько раз повторить элемент формы,/can_delete=True/ - элемент
        для отображения в форме пункта /удалить/, exclude - какие поля исключить"""
        form_set1 = modelformset_factory(Model_vigruzka_klass, extra=zl,
                                         can_delete=True, exclude=("vigruzka_is_save",))
        init=init[:-1] # удаляем конечную точку маршрута так как там только посадка
        # и нет взлета
        """ создаем экземпляр формы привязанный к текущему экземпляру объекта создания записи 
        и передаем параметры  /initial/ начальные параметры полей в виде словаря, queryset=Model_vremia_vzleta_class.objects.none() -
        означает что форма будет пустая, ранеевведенные данные не будут присутствовать"""
        self.formset=form_set1(initial=init, queryset=Model_vigruzka_klass.objects.none())
                                                # self.formset = form_set1(queryset=Model_vremia_vzleta_class.objects.none())  # если не нужно выводить
                                            # значения из базы ----- ВЫВЕСТИ ПУСТУЮ ФОРМУ
        return super(AddVigruzka, self).get(request, *args, **kwargs)

    """метод post для передачи заполненной формы"""
    def post(self, request, *args, **kwargs):

        # cоздаем экземпляр класса повторяющейся формы
        form_set = modelformset_factory(Model_vigruzka_klass,
                                         can_delete=True, exclude=("vigruzka_is_save",))
        self.formset = form_set(request.POST)# текущему экземпляру формы передаем пришедшие
        # данные POST запроса (в виде словаря)
        if self.formset.is_valid(): # если метод формы is_valid принимает значение True
            # тоесть форма валидна то записываем форму
            self.formset.save()
            messages.api.add_message(request, messages.SUCCESS, "List of categories successfully changed")
            return redirect("add_polet") # перенаправляем после успеха на нужный url
            # по имени указанному в файле url
        else: # если валидация не прошла выводи ошибку и с ранее введенными параметрами
            # снова отображаем форму
            messages.api.add_message(request, messages.SUCCESS, "Ошибка какаято!")
            return super(AddVigruzka, self).get(request, *args, **kwargs)

    ''' Функция для фрмирования контекста'''
    def get_context_data(self, **kwargs):

        # cоздается контекст 'formset' который передаеться форме
        # в шаблон передаем контекст и работаем с ним
        context = super(AddVigruzka, self).get_context_data(**kwargs)
        context['form'] = self.formset # контекст формы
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
    model = Model_vigruzka_klass
    queryset = Model_vigruzka_klass.objects.all()  # атрибут класса для фильтрации
    template_name = 'zagruzka/detail_zagruzka.html'

    def guery_set(self):
        return self.request.GET.get('pk')

    # передает в шаблон объект posts которому моежт присвоен результат
    # фильтра любой таблицы (как доуточнение)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['postss'] = Polet_perevozka_model.objects.all()
        return context

# класс для редактирования записи в аблице
class VigruzkaUpdate(UpdateView):

    model = Model_vigruzka_klass
    form_class = FormVigruzka
    template_name = 'zagruzka/update_zagruzka.html'

    # осуществляеться переход по ИМЕННОВАННОМУ идентификтору URL
    # сопоставленного пути в  url_polet.py (реверс , 'list_polet'
    # первращается в полный путь)
    def get_success_url(self):
        return reverse('list_marshrut_url')

# класс удаления записи, осущетсвляеться через polet_list.html
class VigruzkakaDelete(DeleteView):

    model = Model_vigruzka_klass
    form_class = FormVigruzka
    template_name = 'zagruzka/delete_zagruzka.html'
    success_message = 'изменены'

    def get_success_url(self):
        return reverse('list_marshrut_url')

