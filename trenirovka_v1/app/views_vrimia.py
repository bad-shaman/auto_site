from django.urls import reverse_lazy, reverse

from django.views.generic import CreateView, DeleteView
from django.forms import modelformset_factory
from django.shortcuts import redirect
from django.contrib import messages
from django.views.generic import ListView, DetailView, UpdateView

from app.form_vremia_poezdka import form_vremia_viezda_class
from app.model_vremia import model_vremia_viezda_class


from app.model_poezdka import poezdka




class add_vremia(CreateView):
    """ Добавление данных о маршруте
    """
    model = model_vremia_viezda_class  # модель данных
    form_class = form_vremia_viezda_class

    template_name = "vremia/add_vremia.html"  # шаблон от куда данные считываются
    success_url = reverse_lazy('add_vremia_url')
    formset = None

    def get_queryset(self):
        return model_vremia_viezda_class.objects.get(self.pk_url_kwarg)


    # РАЗДЕЛ ДЛЯ ДОБВАЛЕНИЯ В ОДНОМ ОКНЕ НЕСКОЛЬКИХ ЗАПИСЕЙ
    def get(self, request, *args, **kwargs):


        '''Модуль для получения количества элементов маршрута (взлет/посдка) '''
        obj_model = poezdka # cоздаем класс базы на основе  класса /poezdka/
        last = obj_model.objects.all().order_by('id').last()# последнее значение запсиси в БД  /poezdka/
        # ДОСЕМ ЗНАЧЕНИЕ количество элементов (участков) маршрута  ИЗ "last_helpdesk"
        zl = last. kol_uzastov_marshruta
        # ПЕРЕВОД В ЗНАЧЕНИЯ В СТРОКУ
        zl_str = str(zl)
        id_poezka=last.id

        # определение последней записи маршрута
        obj_marshrut=model_vremia_viezda_class.objects.filter(poezdka__id=id_poezka)
        #ob11=model_marshrut_class.objects.get(pk=id_poezka)
        print(id_poezka,"ID крайнее значение базы  +++   ", zl_str,"количество маршрута  ")

        if obj_marshrut.count()==0:
            print('ещё нет значения Времени___')
        else:
            print('есть значени!!!! Времени!!!', obj_marshrut)

        form_set = modelformset_factory(model_vremia_viezda_class, form=form_vremia_viezda_class, extra=zl)
        #form_set(isinstance=ob11)

        #!!!!!!!!!!! Важно
        self.formset = form_set(queryset=model_vremia_viezda_class.objects.filter(poezdka__id=id_poezka))
        print('!!!!!!!!!!')
        return super(add_vremia, self).get(request, *args, **kwargs)

    # cоздается контекст 'formset' который передаеться форме
    def get_context_data(self, **kwargs):


        context = super(add_vremia, self).get_context_data(**kwargs)

        context['formset'] = self.formset

        return context

    def post(self, request, *args, **kwargs):

        form_set = modelformset_factory(model_vremia_viezda_class, form=form_vremia_viezda_class, extra=0)
        self.formset = form_set(request.POST)
        if self.formset.is_valid():
            self.formset.save()
            messages.api.add_message(request, messages.SUCCESS, "List of categories successfully changed")
            return redirect("add_vremia_url")
        else:
            messages.api.add_message(request, messages.SUCCESS, "Something is wrong!!!")
            return super(add_vremia, self).get(request, *args, **kwargs)


# класс для вывода данных по фильтру или сортировке
class vremia_list(ListView):
    model = model_vremia_viezda_class
    paginate_by = 15
    context_object_name = 'polet_ttt'
    template_name = 'vremia/list_vremia.html'


# класс уточнения одной записи в таблице
class vremia_detail(DetailView):
    # подключаем модель к базе данных
    model = model_vremia_viezda_class
    queryset = model_vremia_viezda_class.objects.all()  # атрибут класса для фильтрации
    template_name = 'vremia/detail_vremia.html'

    # poezdka.objects.get.last()  # выбор текущей записи, контекст 'tekushi'


    # будет доступенв шаблоне 'osnovnoe/detail_poezdka.html'
    def guery_set(self):
        return self.request.GET.get('pk')

    # передает в шаблон объект posts которому моежт присвоен результат
    # фильтра любой таблицы (как доуточнение)
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        #context['postss'] = poezdka.objects.all()
        return context


# класс для редактирования записи в аблице
class vremia_update(UpdateView):
    model = model_vremia_viezda_class
    form_class = form_vremia_viezda_class
    template_name = 'vremia/update_vremia.html'

    def get_success_url(self):
        return reverse('list_vremia_url')


# класс удаления записи, осущетсвляеться через polet_list.html
class vremia_delete(DeleteView):
    model = model_vremia_viezda_class
    form_class = form_vremia_viezda_class
    template_name = 'vremia/delete_vremia.html'
    success_message = 'изменены'

    def get_success_url(self):
        return reverse('list_vremia_url')
