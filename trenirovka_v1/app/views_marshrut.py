from django.urls import reverse_lazy, reverse
from django.forms.models import inlineformset_factory
from django.views.generic import CreateView, DeleteView
from django.forms import modelformset_factory
from django.shortcuts import redirect
from django.contrib import messages
from django.views.generic import ListView, DetailView, UpdateView

from .model_poezdka import poezdka
from .model_marshrut import model_marshrut_class

from app.form_marshrut import form_marshrut_class
from app.model_marshrut import model_marshrut_class

from app.model_poezdka import poezdka
SpeciallyPriceForm=inlineformset_factory(poezdka,model_marshrut_class, fields='__all__',extra=1, can_delete=True)

class add_marshrut(CreateView):
    """ Добавление данных о маршруте
    """
    model = model_marshrut_class  # модель данных
    form_class = form_marshrut_class # форма
    template_name = "marshrut/add_marshrut.html"  # шаблон от куда данные считываются
    success_url = '.' #   интернет адрес по которому будет выполнено перенаправление

    def get_form_kwargs(self):
        kwargs = super(add_marshrut, self).get_form_kwargs()
        kwargs['request'] = self.request
        return kwargs

    def get_context_data(self, *args, **kwargs):
        ctx = super(add_marshrut, self).get_context_data(*args, **kwargs)
        ctx['special_form'] = SpeciallyPriceForm()
        return ctx

    def get(self, request, *args, **kwargs):
        self.object = None
        if kwargs.get('slug'):
            category = poezdka.objects.all()
            self.initial.update({'category': category})
        return self.render_to_response(self.get_context_data())

    def post(self, request, *args, **kwargs):
        self.object = None
        form = self.get_form()
        special_form = SpeciallyPriceForm(self.request.POST)
        print(special_form)
        if form.is_valid() and special_form.is_valid():
            return self.form_valid(form)
        else:
            return self.form_invalid(form)


class marshrut_list(ListView): # класс вывода элементо бд на страницу
    model = model_marshrut_class # модель
    paginate_by = 15 # пагинатор (сколько записей будет на странице)
    context_object_name = 'polet_ttt' # имя контекста доступное в шаблоне /marshrut/list_marshrut.html/
    template_name = 'marshrut/list_marshrut.html' # расположение шабона в проекте

# класс уточнения одной записи в таблице
class marshrut_detail(DetailView):
    model = model_marshrut_class# подключаем модель к базе данных
    queryset = model_marshrut_class.objects.all()  # атрибут класса для фильтрации
    template_name = 'marshrut/detail_marshrut.html'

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

class marshrut_delete(DeleteView):
    model = model_marshrut_class
    form_class = form_marshrut_class
    template_name = 'marshrut/delete_marshrut.html'
    success_message = 'изменены'

    def get_success_url(self):
        return reverse('list_marshrut_url')
