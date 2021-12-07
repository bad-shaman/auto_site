
from django.http import HttpResponseRedirect

from django.views.generic import ListView, UpdateView
from django.views.generic import CreateView, DeleteView, DetailView
from django.forms import modelformset_factory
from django.shortcuts import redirect, reverse
from django.contrib import messages

from app.models.model_polet import MarshrutModel, PoletModel
from app.models.model_polet import ModelVremiaVzleta, ModelVremiaPosadki
from app.forms.form_vremia import FormVremiaVzleta, FormVremiaPosadki
from app.forms.form_vremia import BaseVremiaVzletaFormSet
from app.id_funkzia import inizial_marshrut
from app.id_funkzia import id_polet_zagruzka


class AddVremiaVzleta(CreateView):
    '''Модуль для добавления времени взлета '''


    model = ModelVremiaVzleta  # модель данных
    form_class = FormVremiaVzleta  # форма на основе класса
    template_name = "vremia/add_vremia_vzleta.html"  # шаблон от куда данные считываются
    #success_url = reverse_lazy('add_vremia_vzlet_url')  # интернет адрес по которому будет выполнено перенаправление
    formset = None  # начальное значение формы, не определено
    obj_marshrut = None
    form_set1 = None

    ''' метод гет для начального отображения окна (пустого)'''
    def get(self, request, *args, **kwargs):# передаем в функцию
        # экземпляра класса реквест (данные содержащиеся в запросе)
        # и неопределнное количестов именнованных позиционных параметров
        id_poezka, zl,  init, kol_tob = inizial_marshrut(PoletModel, MarshrutModel)  # ПОЛЬЗОВАТЕЛЬСКАЯ
        # ФУНКЦИЯ /id_poezka/ айди последней записи базы /Polet_perevozka_model/,
        # /zl/ количество полетов
        # /init/ список точек маршрута (элементы для инициализации начальных значений
        # формы)

        """cоздаем экземпляр /modelformset_factory/ передаем в качестве параметров 
        модель базы данных, extra - сколько раз повторить элемент формы,/can_delete=True/ - элемент
        для отображения в форме пункта /удалить/, exclude - какие поля исключить"""
        form_set1 = modelformset_factory(ModelVremiaVzleta, extra=zl,
                                         can_delete=True, form=FormVremiaVzleta, formset=BaseVremiaVzletaFormSet)
        init=init[:-1] # удаляем конечную точку маршрута так как там только посадка
        # и нет взлета
        """ создаем экземпляр формы привязанный к текущему экземпляру объекта создания записи 
        и передаем параметры  /initial/ начальные параметры полей в виде словаря, queryset=Model_vremia_vzleta_class.objects.none() -
        означает что форма будет пустая, ранеевведенные данные не будут присутствовать"""
        self.formset=form_set1(initial=init, queryset=ModelVremiaVzleta.objects.none())
                                                # self.formset = form_set1(queryset=Model_vremia_vzleta_class.objects.none())  # если не нужно выводить
                                            # значения из базы ----- ВЫВЕСТИ ПУСТУЮ ФОРМУ
        return super(AddVremiaVzleta, self).get(request, *args, **kwargs)

    """метод post для передачи заполненной формы"""
    def post(self, request, *args, **kwargs):

        # cоздаем экземпляр класса повторяющейся формы
        form_set = modelformset_factory(ModelVremiaVzleta,
                                         can_delete=True, form=FormVremiaVzleta, formset=BaseVremiaVzletaFormSet)
        self.formset = form_set(request.POST)# текущему экземпляру формы передаем пришедшие
        # данные POST запроса (в виде словаря)
        if self.formset.is_valid(): # если метод формы is_valid принимает значение True
            # тоесть форма валидна то записываем форму
            self.formset.save()
            messages.api.add_message(request, messages.SUCCESS, "List of categories successfully changed")
            return redirect("add_posadka_url") # перенаправляем после успеха на нужный url
            # по имени указанному в файле url
        else: # если валидация не прошла выводи ошибку и с ранее введенными параметрами
            # снова отображаем форму
            messages.api.add_message(request, messages.SUCCESS, "Ошибка какаято!")
            return super(AddVremiaVzleta, self).get(request, *args, **kwargs)

    ''' Функция для фрмирования контекста'''
    def get_context_data(self, **kwargs):

        # cоздается контекст 'formset' который передаеться форме
        # в шаблон передаем контекст и работаем с ним
        context = super(AddVremiaVzleta, self).get_context_data(**kwargs)
        context['form'] = self.formset # контекст формы
        last =PoletModel.objects.last()
        context ["marshrut"]=MarshrutModel.objects.filter(polet_id=last.id)
        return context

# класс для редактирования записи в аблице
class VzletUpdate(UpdateView):

    model = ModelVremiaVzleta
    form_class = FormVremiaVzleta
    template_name = 'vremia/update_vremia_vzleta.html'

    def get_success_url(self):

        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi=id_polet_zagruzka(nn, ModelVremiaVzleta, MarshrutModel)
        return reverse('detail_polet_url', args=[id_tekushi])


# класс удаления записи, осущетсвляеться через polet_list.html
class VzletDelete(DeleteView):

    model = ModelVremiaVzleta
    form_class = FormVremiaVzleta
    template_name = 'vremia/delete_vremia_vzleta.html'
    success_message = 'изменены'

    def get_success_url(self):

        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi=id_polet_zagruzka(nn, ModelVremiaPosadki, MarshrutModel)
        return reverse('detail_polet_url', args=[id_tekushi])


#AddVremiaPosadki

class AddVremiaPosadki(CreateView):
    '''Модуль для добавления времени посадки '''

    model = ModelVremiaPosadki  # модель данных
    form_class = FormVremiaPosadki  # форма на основе класса
    template_name = "vremia/add_vremia_vzleta.html"  # шаблон от куда данные считываются
    #success_url = reverse_lazy('add_vremia_vzlet_url')  # интернет адрес по которому будет выполнено перенаправление
    formset = None  # начальное значение формы, не определено
    obj_marshrut = None
    form_set1 = None

    ''' метод гет для начального отображения окна (пустого)'''
    def get(self, request, *args, **kwargs):# передаем в функцию

        # экземпляра класса реквест (данные содержащиеся в запросе)
        # и неопределнное количестов именнованных позиционных параметров
        id_poezka, zl,  init, kol_tob = inizial_marshrut(PoletModel, MarshrutModel)  # ПОЛЬЗОВАТЕЛЬСКАЯ
        # ФУНКЦИЯ /id_poezka/ айди последней записи базы /Polet_perevozka_model/,
        # /zl/ количество полетов
        # /init/ список точек маршрута

        # nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        #
        # print(nn, 'текущее значение id (Маршрута)')
        """cоздаем экземпляр /modelformset_factory/ передаем в качестве параметров
        модель базы данных, extra - сколько раз повторить элемент формы,/can_delete=True/ - элемент
        для отображения в форме пункта /удалить/, exclude - какие поля исключить"""
        form_set1 = modelformset_factory(ModelVremiaPosadki, extra=zl,
                                         can_delete=True, exclude=("vremia_posadki_is_save",))
        init=init[1:] # удаляем конечную точку маршрута так как там только посадка
        # и нет взлета
        """ создаем экземпляр формы привязанный к текущему экземпляру объекта создания записи
        и передаем параметры  /initial/ начальные параметры полей в виде словаря, queryset=Model_vremia_vzleta_class.objects.none() -
        означает что форма будет пустая, ранеевведенные данные не будут присутствовать"""
        self.formset=form_set1(initial=init, queryset=ModelVremiaPosadki.objects.none())
                                                # self.formset = form_set1(queryset=Model_vremia_vzleta_class.objects.none())  # если не нужно выводить
                                            # значения из базы ----- ВЫВЕСТИ ПУСТУЮ ФОРМУ
        return super(AddVremiaPosadki, self).get(request, *args, **kwargs)

    """метод post для передачи заполненной формы"""
    def post(self, request, *args, **kwargs):

        form_set = modelformset_factory(ModelVremiaPosadki,
                                         can_delete=True, exclude=("vremia_posadki_is_save",))

        self.formset = form_set(request.POST)# текущему экземпляру формы передаем пришедшие
        # данные POST запроса (в виде словаря)
        if self.formset.is_valid(): # если метод формы is_valid принимает значение True
            # тоесть форма валидна то записываем форму
            self.formset.save()
            messages.api.add_message(request, messages.SUCCESS, "List of categories successfully changed")


            return redirect('add_polet_url')
            #return HttpResponseRedirect(reverse('detail_polet',args=(nn,))) # перенаправляем после успеха на нужный url
            # по имени указанному в файле url
        else: # если валидация не прошла выводи ошибку и с ранее введенными параметрами
            # снова отображаем форму
            messages.api.add_message(request, messages.SUCCESS, "Ошибка!")
            return super(AddVremiaPosadki, self).get(request, *args, **kwargs)


    def get_context_data(self, **kwargs):

        # cоздается контекст 'formset' который передаеться форме
        # в шаблон передаем контекст и работаем с ним
        context = super(AddVremiaPosadki, self).get_context_data(**kwargs)
        context['form'] = self.formset # контекст формы
        last =PoletModel.objects.last()

        context ["marshrut"]=MarshrutModel.objects.filter(polet_id=last.id)
        return context

class PosadkaUpdate(UpdateView):

    model = ModelVremiaPosadki
    form_class = FormVremiaPosadki
    template_name = 'vremia/update_vremia_posadki.html'

    # осуществляеться переход по ИМЕННОВАННОМУ идентификтору URL
    # сопоставленного пути в  url_polet.py (реверс , 'list_polet'
    # первращается в полный путь)

    def get_success_url(self):

        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi=id_polet_zagruzka(nn, ModelVremiaPosadki, MarshrutModel)
        return reverse('detail_polet_url', args=[id_tekushi])

# класс удаления записи, осущетсвляеться через polet_list.html
class PosadkaDelete(DeleteView):

    model = ModelVremiaPosadki
    form_class = FormVremiaPosadki
    template_name = 'vremia/delete_vremia_vzleta.html'
    success_message = 'изменены'

# функция для перехода на туже страницу откуда происходило удаление
    def get_success_url(self):

        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi=id_polet_zagruzka(nn, ModelVremiaPosadki, MarshrutModel)
        return reverse('detail_polet_url', args=[id_tekushi])
#




#




#
# class VzletaList(ListView):
#
#     model = ModelVremiaVzleta
#     paginate_by = 15
#     context_object_name = 'polet_vzlet'
#     template_name = 'vremia/list_vremia2.html'
#
#     # def get_queryset(self):
#     #     return Model_vremia_vzleta_class.objects.all()
#     # def get_context_data(self, **kwargs):
#     #     # В первую очередь получаем базовую реализацию контекста
#     #     context = super(vzlet_list, self).get_context_data(**kwargs)
#     #     context['polett_2'] = Model_vremia_vzleta_class.objects.all()
#     #     return context
#
#     def guery_set(self):
#          return self.request.GET.get('pk')
#
#     def get_success_url(self):
#         return reverse('list_marshrut_url')
#
# # класс уточнения одной записи в таблице
# class VzletDetail(DetailView):
#
#     # подключаем модель к базе данных
#     model = ModelVremiaVzleta
#     queryset = ModelVremiaVzleta.objects.all()  # атрибут класса для фильтрации
#     template_name = 'vremia/detail_vremia_vzleta.html'
#
#     def guery_set(self):
#         return self.request.GET.get('pk')
#
#     # передает в шаблон объект posts которому моежт присвоен результат
#     # фильтра любой таблицы (как доуточнение)
#
#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context['postss'] = Polet_perevozka_model.objects.all()
#         return context
# class PosadkaDetail(DetailView):
#
#     # подключаем модель к базе данных
#     model = Model_vremia_posadki_class
#     queryset = Model_vremia_posadki_class.objects.all()  # атрибут класса для фильтрации
#     template_name = 'vremia/detail_vremia_vzleta.html'
#
#     def guery_set(self):
#         return self.request.GET.get('pk')
#
#     # передает в шаблон объект posts которому моежт присвоен результат
#     # фильтра любой таблицы (как доуточнение)
#
#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context['postss'] = Polet_perevozka_model.objects.all()
#         return context
#
#
# # класс для редактирования записи в аблице
# class VzletUpdate(UpdateView):
#
#     model = ModelVremiaVzleta
#     form_class = FormVremiaViezdaclass
#     template_name = 'vremia/update_vremia_vzleta.html'
#
#     # осуществляеться переход по ИМЕННОВАННОМУ идентификтору URL
#     # сопоставленного пути в  url_polet.py (реверс , 'list_polet'
#     # первращается в полный путь)
#     # def get_success_url(self):
#     #     nn = self.kwargs['pk']  # текущее значение id (Маршрута)
#     #     print(nn,"___ взлет")
#     #     id_tekushi = id_polet_tekushi(nn, Marshrut_model)  # передаем функци
#     #     vv=reverse('detail_polet', args=[id_tekushi])
#     #     print(id_tekushi, "&&&&&&&&&&&&&&&", vv)
#     #     return reverse('detail_polet', args=[id_tekushi])
#
#     def get_success_url(self):
#
#         nn = self.kwargs['pk']  # текущее значение id (Маршрута)
#         id_tekushi=id_polet_zagruzka(nn, ModelVremiaVzleta, Marshrut_model)
#         return reverse('detail_polet', args=[id_tekushi])
#
#
# # класс удаления записи, осущетсвляеться через polet_list.html
# class VzletDelete(DeleteView):
#
#     model = ModelVremiaVzleta
#     form_class = FormVremiaViezdaclass
#     template_name = 'vremia/delete_vremia_vzleta.html'
#     success_message = 'изменены'
#
#     def get_success_url(self):
#         return reverse('list_marshrut_url')
#
#
#

# class PosadkaUpdate(UpdateView):
#
#     model = Model_vremia_posadki_class
#     form_class = FormVremiaPosadki
#     template_name = 'vremia/update_vremia_vzleta2.html'
#
#     # осуществляеться переход по ИМЕННОВАННОМУ идентификтору URL
#     # сопоставленного пути в  url_polet.py (реверс , 'list_polet'
#     # первращается в полный путь)
#
#     def get_success_url(self):
#
#         nn = self.kwargs['pk']  # текущее значение id (Маршрута)
#         id_tekushi=id_polet_zagruzka(nn, Model_vremia_posadki_class, Marshrut_model)
#         return reverse('detail_polet', args=[id_tekushi])
#
#
# # класс удаления записи, осущетсвляеться через polet_list.html
# class PosadkaDelete(DeleteView):
#
#     model = Model_vremia_posadki_class
#     form_class = FormVremiaPosadki
#     template_name = 'vremia/delete_vremia_vzleta.html'
#     success_message = 'изменены'
#
#     def get_success_url(self):
#         return reverse('list_marshrut_url')
# class Posadka(DetailView):
#
#     # подключаем модель к базе данных
#     model = Model_vremia_posadki_class
#     queryset = Model_vremia_posadki_class.objects.all()  # атрибут класса для фильтрации
#     template_name = 'vremia/detail_vremia_vzleta.html'
#
#     def guery_set(self):
#         return self.request.GET.get('pk')
# #
