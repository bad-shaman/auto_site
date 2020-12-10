from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, DeleteView

from django.views.generic import ListView, DetailView, UpdateView
from django.forms import formset_factory, modelform_factory

from app.form_marshrut import form_marshrut_class
from app.model_marshrut import model_marshrut_class
from app.model_poezdka import poezdka


# класс для добавленния данных в таблицу
class add_marshrut(CreateView):
    """ Добавление данных о маршруте
    """
    model = model_marshrut_class  # модель данных
    form_class = form_marshrut_class

    template_name = "marshrut/add_marshrut.html"  # шаблон от куда данные считываются
    success_url = '.'

    # form_class = formset_factory(form_marshrut_class, extra=5)

    # функция для создания контекста для добавление в форму текщих пунктов маршрута
    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        # определяем последнюю запись в  базе /poezdka/
        ddd = poezdka.objects.last()

        context['formset'] = formset_factory(form_marshrut_class, extra=3)
        # context['bam']=modelform_factory
        try:
            context['polet_data'] = model_marshrut_class.objects.filter(viezd_id=ddd.id)
        except:
            context['polet_data'] = ''
        return context


# класс для вывода данных по фильтру или сортировке
class marshrut_list(ListView):
    model = model_marshrut_class
    paginate_by = 15
    context_object_name = 'polet_ttt'
    template_name = 'marshrut/list_marshrut.html'

    #УБРАТЬ!!!!!!!!!!!!!!!!!!!
    #form_class = formset_factory(form_marshrut_class, extra=5)
    #def get_context_data(self, **kwargs):
    #    context = super(marshrut_list, self).get_context_data(**kwargs)
    #    context['list_context'] = poezdka.objects.all()
    #    return context



# класс уточнения одной записи в таблице
class marshrut_detail(DetailView):
    # подключаем модель к базе данных
    model = model_marshrut_class
    queryset = model_marshrut_class.objects.all()  # атрибут класса для фильтрации
    template_name = 'marshrut/detail_marshrut.html'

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
