from django.urls import  reverse, reverse_lazy

# модуль для ограничения к методам в зависимости от прав пользователя
from django.contrib.auth.mixins import LoginRequiredMixin

from django.views.generic import CreateView, DeleteView, DetailView
from django.views.generic import ListView, UpdateView

from app.models.model_poezdka import ModelAvTehnik, ModelVoditel, ModelResursTOB
from app.forms.form_at_kvs import FormAvTeshika, FormVoditel, FormResurs

# Окно № 3

class AddAvTechnika(CreateView):
    """ Добавление данных об  авиационной технике
    """

    model = ModelAvTehnik  # модель данных
    form_class = FormAvTeshika  # бланк формы используемой для ввода данных
    template_name = "av_teshika/add_av_teshika.html"  # шаблон куда данные записываются

    # в случае успешного добавления
    # функция reverse_lazy  создает
    # путь по значению 'add_marshrut' из параметров "url_polet_all.html"
    # в случае успешного добавления (реверс обратное преобразование)
    success_url = reverse_lazy(
        'list_av_teshik_url')  # интернет адрес (именованный) по которому будет выполнено перенаправление после выполнения

class AvTehnikListView(ListView):  # Класс вывода информации на экран


    model = ModelAvTehnik  # Модель для наследования
    fields = '__all__'  # поля отображения
    # success_url = reverse_lazy('create_pol')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'av_teshika/list_av_teshikat.html'  #
    context_object_name = 'form'
    # context_object_name = 'polet_ttt' если не указать то контекст по умолчанию
    # будет object_list
    queryset = ModelAvTehnik.objects.all()
    # def get_context_data(self, **kwargs):
    #     context = super(PoletListView,self).get_context_data(**kwargs)
    #     context['form']=self.queryset
    #     return context

class AvTehnikUpdateView(UpdateView):


    model =ModelAvTehnik  # подключаем модель к базе данных
    form_class = FormAvTeshika  # бланк формы используемой для ввода данных
    template_name = 'av_teshika/update_av_teshnika.html'  # шаблон куда данные записываются

    def get_success_url(self):
        return reverse('list_av_teshik_url')


# КЛАСС удаления записи добавляем к нему класс LoginRequiredMixin
# который ограничивает удаление если пользователь не авторизован
class AvTehnikDeleteView(LoginRequiredMixin,DeleteView):
    """КЛАСС удаления текущей записи"""


    # тоесть параметры выбоки записей для представления и добавляем параметры  модели, поля и адреса
    model = ModelAvTehnik  # Модель для наследования
    fields = '__all__'  # поля отображения
    success_url = reverse_lazy('list_av_teshik_url')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'av_teshika/delete_av_teshika.html'
    success_msg = 'Запись удалена'
    # если пользователь не автоизован будет выдано исключение 403
    raise_exception = True



# Окно № 4

class AddKVS(CreateView):
    """ Добавление данных об  авиационной технике
    """

    model = ModelVoditel # модель данных
    form_class = FormVoditel  # бланк формы используемой для ввода данных
    template_name = "av_teshika/add_kvs.html"  # шаблон куда данные записываются

    # в случае успешного добавления
    # функция reverse_lazy  создает
    # путь по значению 'add_marshrut' из параметров "url_polet_all.html"
    # в случае успешного добавления (реверс обратное преобразование)
    success_url = reverse_lazy(
        'list_kvs_url')  # интернет адрес (именованный) по которому будет выполнено перенаправление после выполнения



class KVSListView(ListView):  # Класс вывода информации на экран


    model = ModelVoditel  # Модель для наследования
    fields = '__all__'  # поля отображения
    # success_url = reverse_lazy('create_pol')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'av_teshika/list_kvs.html'  #
    context_object_name = 'form'
    # context_object_name = 'polet_ttt' если не указать то контекст по умолчанию
    # будет object_list
    queryset = ModelVoditel.objects.all()
    # def get_context_data(self, **kwargs):
    #     context = super(PoletListView,self).get_context_data(**kwargs)
    #     context['form']=self.queryset
    #     return context

class KVSUpdateView(UpdateView):

    model =ModelVoditel  # подключаем модель к базе данных
    form_class = FormVoditel  # бланк формы используемой для ввода данных
    template_name = 'av_teshika/update_kvs.html'  # шаблон куда данные записываются

    def get_success_url(self):
        return reverse('list_kvs_url')

# КЛАСС удаления записи добавляем к нему класс LoginRequiredMixin
# который ограничивает удаление если пользователь не авторизован
class KVSDeleteView(LoginRequiredMixin,DeleteView):
    """КЛАСС удаления текущей записи"""

    # тоесть параметры выбоки записей для представления и добавляем параметры  модели, поля и адреса
    model = ModelVoditel  # Модель для наследования
    fields = '__all__'  # поля отображения
    success_url = reverse_lazy('list_kvs_url')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'av_teshika/delete_av_teshika.html'
    success_msg = 'Запись удалена'
    # если пользователь не автоизован будет выдано исключение 403
    raise_exception = True

# Окно № 5

class AddResurs(CreateView):
    """ Добавление данных об  авиационной технике
    """

    model = ModelResursTOB  # модель данных
    form_class = FormResurs  # бланк формы используемой для ввода данных
    template_name = "resurs/add_resurs.html"  # шаблон куда данные записываются

    # в случае успешного добавления
    # функция reverse_lazy  создает
    # путь по значению 'add_marshrut' из параметров "url_polet_all.html"
    # в случае успешного добавления (реверс обратное преобразование)
    success_url = reverse_lazy(
        'list_resurs_url')  # интернет адрес (именованный) по которому будет выполнено перенаправление после выполнения

class ResursListView(ListView):  # Класс вывода информации на экран


    model = ModelResursTOB  # Модель для наследования
    fields = '__all__'  # поля отображения
    # success_url = reverse_lazy('create_pol')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'resurs/list_resurs.html'  #
    context_object_name = 'form1'
    # context_object_name = 'polet_ttt' если не указать то контекст по умолчанию
    # будет object_list
    queryset = ModelResursTOB.objects.all()
    # def get_context_data(self, **kwargs):
    #     context = super(PoletListView,self).get_context_data(**kwargs)
    #     context['form']=self.queryset
    #     return context

class ResurskUpdateView(UpdateView):


    model =ModelResursTOB  # подключаем модель к базе данных
    form_class = FormResurs  # бланк формы используемой для ввода данных
    template_name = 'resurs/update_resurs.html'  # шаблон куда данные записываются

    def get_success_url(self):
        return reverse('list_resurs_url')


# КЛАСС удаления записи добавляем к нему класс LoginRequiredMixin
# который ограничивает удаление если пользователь не авторизован
class ResursDeleteView(LoginRequiredMixin,DeleteView):
    """КЛАСС удаления текущей записи"""


    # тоесть параметры выбоки записей для представления и добавляем параметры  модели, поля и адреса
    model = ModelResursTOB  # Модель для наследования
    fields = '__all__'  # поля отображения
    success_url = reverse_lazy('list_resurs_url')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'resurs/delete_resurs.html'
    success_msg = 'Запись удалена'
    # если пользователь не автоизован будет выдано исключение 403
    raise_exception = True

# вьюха для вывода графиков по расходу сводного плана
class ResursListViewSvodniPlan(ListView):  # Класс вывода информации на экран


    model = ModelResursTOB  # Модель для наследования
    fields = '__all__'  # поля отображения
    # success_url = reverse_lazy('create_pol')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'resurs/list_grafik.html'  #
    context_object_name = 'form_sv_plan'
    # context_object_name = 'polet_ttt' если не указать то контекст по умолчанию
    # будет object_list
    queryset = ModelResursTOB.objects.filter(zadaza_shastnaia='План_распределения')

    # def get_context_data(self, **kwargs):
    #     context = super(PoletListView,self).get_context_data(**kwargs)
    #     context['form']=self.queryset
    #     return context

