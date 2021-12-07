

# основные классы для вывода, изменения, удаления, добавления
from django.views.generic import ListView,CreateView, DeleteView, DetailView,UpdateView

from django.views.generic import  TemplateView
from django.contrib import messages# библиотека вывода сообщений

from django.contrib.messages.views import SuccessMessageMixin# библиотека вывода сообщений
from ustanovki.model.model_av_podrazdelen import Av_Podrazdelenie_Model

from django.urls import  reverse, reverse_lazy# в качестве параметров принимает
# имя маршруrа из файла url и значения всех входящих в маршруr URL-параметров (если они там
# есть). Результатом станет готовый интернет-адрес тоесть url. получаться обратный переход
# от имени к адресу

from ustanovki.model.model_av_podrazdelen import Av_Podrazdelenie_Model
from ustanovki.forms.form_av_podrazd import Form_Av_Podrazd

# Окно № 1
# Наследуемся от класса вывода сообщений и создания объектов
class Add_Av_Podrazdelen(SuccessMessageMixin,CreateView):
    """ Класс добавления данных о ав. подразделении
    """

    model = Av_Podrazdelenie_Model  # модель данных
    form_class = Form_Av_Podrazd # бланк формы используемой для ввода данных
    template_name = "av_podrazdelen/add_av_podrazdelen.html"  # шаблон куда данные записываются
    # вывод сообщения в окне о добавлении информации
    success_message = "Данные полета добавлены в базу"
    success_url = reverse_lazy(
        'add_av_podrazd_url')  # интернет адрес (именованный) по которому будет выполнено перенаправление после выполнения


class Av_Podrazd_ListView(ListView):  # Класс вывода информации на экран

    model = Av_Podrazdelenie_Model  # Модель для наследования
    fields = '__all__'  # поля отображения
    # success_url = reverse_lazy('create_pol')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'av_podrazdelen/list_av_podrazd.html'  #
    context_object_name = 'form_av_podrazd'
    # context_object_name  если не указать то контекст по умолчанию
    # будет object_list
    queryset = Av_Podrazdelenie_Model.objects.all()

class Av_Podrazdelen_UpdateView(UpdateView):
    """класс для изменения введенной записи"""

    model = Av_Podrazdelenie_Model  # подключаем модель к базе данных
    form_class = Form_Av_Podrazd  # бланк формы используемой для ввода данных
    template_name = 'av_podrazdelen/update_av_podrazdelen.html'  # шаблон куда данные записываются

    def get_success_url(self):
        return reverse_lazy('list_av_podrazd_url')

class Av_Podrazdelen_DeleteView(DeleteView):
    """КЛАСС удаления текущей записи"""

    # тоесть параметры выбоки записей для представления и добавляем параметры  модели, поля и адреса
    model = Av_Podrazdelenie_Model  # Модель для наследования
    fields = '__all__'  # поля отображения
    success_url = reverse_lazy('list_av_podrazd_url')  # url адрес куда переходим после успешного
    # выполнения операции
    template_name = 'av_podrazdelen/delete_av_podrazdelen.html'
    success_msg = 'Запись удалена'
