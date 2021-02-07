from django.urls import reverse_lazy, reverse

from django.views.generic import CreateView, DeleteView
from django.forms import modelformset_factory, inlineformset_factory
from django.shortcuts import redirect
from django.contrib import messages
from django.views.generic import ListView, DetailView, UpdateView
from django.forms import BaseModelFormSet

from app.form_vremia_poezdka import form_vremia_viezda_class  # форма
from app.model_vremia import model_vremia_viezda_class  # модель базы данных
from app.model_marshrut import model_marshrut_class
from app.model_poezdka import poezdka

'''Модуль для получения количества элементов маршрута (взлет/посдка) '''


def kol_polet(obj_model_tekush):  # в качестве входных данных ипользуеться модель базы данных
    obj_model = obj_model_tekush  # cоздаем класс базы на основе  класса /poezdka/
    last = obj_model.objects.all().order_by('id').last()  # последнее значение записи в БД  /poezdka/
    zl = last.kol_uzastov_marshruta  # ДОСтаЕМ ЗНАЧЕНИЕ количество элементов (участков) маршрута  ИЗ "last"

    # блок для определения последней записи в базе
    try:
        ddf = model_marshrut_class.objects.order_by('id').last()
        id_poezka = ddf.id  # получаем id последней записи в базе данных
        print(id_poezka, 'ади маршрут край')
    except:
        id_poezka = last.id
        print(id_poezka, 'Айди из бд поездка')

    return id_poezka, zl  # выходные данные количество поездок и id последней записи базы данных


# форма для отображения нескольких записей
class BaseAuthorFormSet(BaseModelFormSet):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        id_poezka, zl = kol_polet(poezdka)
        print('id_poezka из формы равно ', id_poezka)

        last = poezdka.objects.all().order_by('id').last()

class add_vremia(CreateView):
    """ Добавление данных о маршруте
    """
    model = model_vremia_viezda_class  # модель данных
    form_class = form_vremia_viezda_class  # форма на основе класса
    template_name = "vremia/add_vremia.html"  # шаблон от куда данные считываются
    success_url = reverse_lazy('detail_poezdka_url')  # интернет адрес по которому будет выполнено перенаправление
    formset = None  # начальное значение формы, не определено
    obj_marshrut = None
    form_set1 = None

    # РАЗДЕЛ ДЛЯ ДОБВАЛЕНИЯ В ОДНОМ ОКНЕ НЕСКОЛЬКИХ ЗАПИСЕЙ
    def get(self, request, *args, **kwargs):

        id_poezka, zl = kol_polet(poezdka)

        zl = (zl + zl)


        # form_set1 = modelformset_factory(model_vremia_viezda_class,form=form_vremia_viezda_class2, extra=zl,can_delete=True)


        # !!!!!!!!!!! Важно
        # self.formset=form_set1()
        #cust = model_marshrut_class.objects.get(id=id_poezka)
       #self.form_set = form_set1(isinstance=cust)



        # self.formset = form_set1(queryset=model_vremia_viezda_class.objects.filter(poezdka__id=id_poezka))
        print('!!!!!!!!!!')
        return super(add_vremia, self).get(request, *args, **kwargs)

    # cоздается контекст 'formset' который передаеться форме
    def get_context_data(self, **kwargs):

        context = super(add_vremia, self).get_context_data(**kwargs)
        form_set1 = inlineformset_factory(poezdka, model_vremia_viezda_class, exclude=['viezd'])
        context['formset'] = form_set1

        return context

    def post(self, request, *args, **kwargs):

        form_set = modelformset_factory(model_vremia_viezda_class, form=form_vremia_viezda_class)
        self.formset = form_set(request.POST)
        print('Классс', dir(self.form_set1))
        if self.formset.is_valid():
            self.formset.save()
            messages.api.add_message(request, messages.SUCCESS, "List of categories successfully changed")
            print(self.formset.is_valid())
            return redirect("list_poezdka_url")

        else:
            messages.api.add_message(request, messages.SUCCESS, "Something is wrong!!!")
            return super(add_vremia, self).get(request, *args, **kwargs)


# класс для вывода данных по фильтру или сортировке
class vremia_list(ListView):
    model = model_vremia_viezda_class
    paginate_by = 12
    context_object_name = 'polet_ttt'
    template_name = 'vremia/list_vremia.html'


class vremia_detail(DetailView):  # класс уточнения значений е
    model = model_vremia_viezda_class  # подключаем модель к базе данных
    queryset = model_vremia_viezda_class.objects.all()  # атрибут класса для фильтрации записей бд
    template_name = 'vremia/detail_vremia.html'  # шаблон для уточнения

    # будет доступенв шаблоне 'osnovnoe/detail_poezdka.html'
    def guery_set(self):
        return self.request.GET.get('pk')

    def get_context_data(self, **kwargs):  # функция для передачи дополнительного контекста в шаблон
        context = super().get_context_data(**kwargs)
        context[
            'postss'] = poezdka.objects.all()  # выбираем все записи из бд / poezdka/ присваиваем значению 'postss' данное имя будет доступно в шаблоне /detail_vremia.html/

        return context


class vremia_update(UpdateView):  # класс для редактирования записи в аблице
    model = model_vremia_viezda_class  # модель
    form_class = form_vremia_viezda_class  # форма
    template_name = 'vremia/update_vremia.html'  # расположение шаблона изменения куда передаеться форма

    def get_success_url(self):  # функция перенаправляющая по адресу 'list_vremia_url'
        return reverse('list_vremia_url')


class vremia_delete(DeleteView):  # класс удаления записи, осущетсвляеться через polet_list.html
    model = model_vremia_viezda_class  # модель
    form_class = form_vremia_viezda_class  # форма
    template_name = 'vremia/delete_vremia.html'  # расположение шаблона удаления куда передаеться форма
    success_message = 'изменены'

    def get_success_url(self):  # функция перенаправляющая по адресу / 'list_vremia_url'/ при успешном удалении
        return reverse('list_vremia_url')
