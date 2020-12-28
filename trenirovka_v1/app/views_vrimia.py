from django.urls import reverse_lazy, reverse

from django.views.generic import CreateView, DeleteView
from django.forms import modelformset_factory
from django.shortcuts import redirect
from django.contrib import messages
from django.views.generic import ListView, DetailView, UpdateView
from django.forms import BaseModelFormSet

from app.form_vremia_poezdka2 import form_vremia_viezda_class2
from app.form_vremia_poezdka import form_vremia_viezda_class  # форма
from app.model_vremia import model_vremia_viezda_class  # модель базы данных
from app.model_marshrut import model_marshrut_class
from app.model_poezdka import poezdka

'''Модуль для получения количества элементов маршрута (взлет/посдка) '''


def kol_polet(obj_model_tekush):  # в качестве входных данных ипользуеться модель базы данных
    obj_model = obj_model_tekush  # cоздаем класс базы на основе  класса /poezdka/
    last = obj_model.objects.all().order_by('id').last()  # последнее значение записи в БД  /poezdka/
    zl = last.kol_uzastov_marshruta  # ДОСтаЕМ ЗНАЧЕНИЕ количество элементов (участков) маршрута  ИЗ "last"
    # которое являеться последней записью в базе данных

    # id_poezka = last.id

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
        print('id_poezka из формы равно ',id_poezka)

        #ddd = poezdka.objects.last()
        #id_poezka=ddd.id

        last = poezdka.objects.all().order_by('id').last()

        #self.queryset= model_vremia_viezda_class.objects.filter(poezdka_id=last.id)# отображает форме выбранные записи

        #self.queryset = model_marshrut_class.objects.filter(viezd__id=last.id) #
        #ddd = poezdka.objects.last()
        #self.fields['poezdka'].queryset = model_marshrut_class.objects.filter(viezd_id=ddd.id)
        print('кверисет', self.queryset, 'id=',last.id)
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

    # def get_queryset(self):
    #    return model_vremia_viezda_class.objects.get(self.pk_url_kwarg)

    # РАЗДЕЛ ДЛЯ ДОБВАЛЕНИЯ В ОДНОМ ОКНЕ НЕСКОЛЬКИХ ЗАПИСЕЙ
    def get(self, request, *args, **kwargs):

        id_poezka, zl = kol_polet(poezdka)
        # определение последней записи маршрута
        # obj_marshrut = model_vremia_viezda_class.objects.filter(poezdka__id=id_poezka)
        # ob11=model_marshrut_class.objects.get(pk=id_poezka)

        # if obj_marshrut.count() == 0:
        #    print('ещё нет значения Времени___')
        # else:
        #    print('есть значени!!!! Времени!!!', obj_marshrut)

        zl = (zl + zl)
        print('количнство элемнентов', zl)

        # cоздаем объект класса/modelformset_factory/
        # form_set1 = modelformset_factory(model_vremia_viezda_class, form=form_vremia_viezda_class, extra=zl)
        #form_set1 = modelformset_factory(model_vremia_viezda_class,  fields=('poezdka', 'date_viezda','vremia_viezda','element'),formset=BaseAuthorFormSet, extra=zl)
        # form_set(isinstance=ob11)

        form_set1 = modelformset_factory(model_vremia_viezda_class,form=form_vremia_viezda_class2, extra=zl,can_delete=True)

        # !!!!!!!!!!! Важно
        #self.formset=form_set1()

        self.formset=form_set1(queryset=model_vremia_viezda_class.objects.none()) # если не нужно выводить значения
        # из базы ----- ВЫВЕСТИ ПУСТУЮ ФОРМУ

        #self.formset = form_set1(queryset=model_vremia_viezda_class.objects.filter(poezdka__id=id_poezka))
        print('!!!!!!!!!!')
        return super(add_vremia, self).get(request, *args, **kwargs)

    # cоздается контекст 'formset' который передаеться форме
    def get_context_data(self, **kwargs):

        context = super(add_vremia, self).get_context_data(**kwargs)

        context['formset'] = self.formset

        return context

    def post(self, request, *args, **kwargs):

        form_set = modelformset_factory(model_vremia_viezda_class, form=form_vremia_viezda_class)
        self.formset = form_set(request.POST)
        if self.formset.is_valid():
            self.formset.save()
            messages.api.add_message(request, messages.SUCCESS, "List of categories successfully changed")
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
