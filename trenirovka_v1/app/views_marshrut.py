from django.urls import reverse_lazy, reverse

from django.views.generic import CreateView, DeleteView
from django.forms import modelformset_factory
from django.shortcuts import redirect
from django.contrib import messages
from django.views.generic import ListView, DetailView, UpdateView


from app.form_marshrut import form_marshrut_class
from app.model_marshrut import model_marshrut_class

from app.model_poezdka import poezdka

from app.ap_traans import ap_tans


class add_marshrut(CreateView):
    """ Добавление данных о маршруте
    """
    model = model_marshrut_class  # модель данных
    form_class = form_marshrut_class

    template_name = "marshrut/add_marshrut.html"  # шаблон от куда данные считываются
    success_url = '.'
    formset = None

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
        obj_marshrut=model_marshrut_class.objects.filter(viezd__id=id_poezka)
        #ob11=model_marshrut_class.objects.get(pk=id_poezka)
        #print(id_poezka,"ID крайнее значение базы     ", zl_str,"количество маршрута  ")

        #if obj_marshrut.count()==0:
        #    print('ещё нет значения маршрута')
        #else:
        #    print('есть значени!!!! маршрут!!!', obj_marshrut)

        form_set = modelformset_factory(model_marshrut_class, form=form_marshrut_class, extra=zl)
        #form_set(isinstance=ob11)

        #!!!!!!!!!!! Важно
        self.formset = form_set(queryset=model_marshrut_class.objects.filter(viezd__id=id_poezka))
        return super(add_marshrut, self).get(request, *args, **kwargs)

    # cоздается контекст 'formset' который передаеться форме
    def get_context_data(self, **kwargs):
        ss=poezdka.objects.all().order_by('id').last()
        id_poezka = ss.id
        context = super(add_marshrut, self).get_context_data(**kwargs)
        context['formset'] = self.formset
        context['formt']=id_poezka
        return context

    def post(self, request, *args, **kwargs):


        form_set = modelformset_factory(model_marshrut_class, form=form_marshrut_class, extra=0)
        self.formset = form_set(request.POST)
        if self.formset.is_valid():
            self.formset.save()
            messages.api.add_message(request, messages.SUCCESS, "List of categories successfully changed")
            return redirect("add_vremia_url")
        else:
            messages.api.add_message(request, messages.SUCCESS, "Something is wrong!!!")
            return super(add_marshrut, self).get(request, *args, **kwargs)


# класс для вывода данных по фильтру или сортировке
class marshrut_list(ListView):
    model = model_marshrut_class
    paginate_by = 15
    context_object_name = 'polet_ttt'
    template_name = 'marshrut/list_marshrut.html'


# класс уточнения одной записи в таблице
class marshrut_detail(DetailView):
    # подключаем модель к базе данных
    model = model_marshrut_class
    queryset = model_marshrut_class.objects.all()  # атрибут класса для фильтрации
    template_name = 'marshrut/detail_marshrut.html'

    # poezdka.objects.get.last()  # выбор текущей записи, контекст 'tekushi'


    # будет доступенв шаблоне 'osnovnoe/detail_poezdka.html'
    def guery_set(self):
        return self.request.GET.get('pk')

    # передает в шаблон объект posts которому моежт присвоен результат
    # фильтра любой таблицы (как доуточнение)
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['postss'] = poezdka.objects.all()
        return context


# класс для редактирования записи в аблице
class marshrut_update(UpdateView):
    model = model_marshrut_class
    form_class = form_marshrut_class
    template_name = 'marshrut/update_marshrut.html'

    def get_success_url(self):
        return reverse('list_marshrut_url')


# класс удаления записи, осущетсвляеться через polet_list.html
class marshrut_delete(DeleteView):
    model = model_marshrut_class
    form_class = form_marshrut_class
    template_name = 'marshrut/delete_marshrut.html'
    success_message = 'изменены'

    def get_success_url(self):
        return reverse('list_marshrut_url')
