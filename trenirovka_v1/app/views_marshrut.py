from django.urls import reverse_lazy, reverse

from django.views.generic import CreateView, DeleteView
from django.forms import modelformset_factory
from django.shortcuts import redirect
from django.contrib import messages
from django.views.generic import ListView, DetailView, UpdateView


from app.form_marshrut import form_marshrut_class
from app.model_marshrut import model_marshrut_class
from app.model_vremia import model_vremia_viezda_class
from app.model_poezdka import poezdka
from app.ap_traans import ap_tans


def kol_polet(obj_model_tekush):  # в качестве входных данных ипользуеться модель базы данных
    obj_model = obj_model_tekush  # cоздаем класс базы на основе  класса /poezdka/
    last = obj_model.objects.all().order_by('id').last()  # последнее значение записи в БД  /poezdka/
    zl = last.kol_uzastov_marshruta  # ДОСтаЕМ ЗНАЧЕНИЕ количество элементов (участков) маршрута  ИЗ "last"
    # которое являеться последней записью в базе данных
    id_poezka = last.id  # получаем id последней записи в базе данных
    return id_poezka, zl  # выходные данные количество поездок и id последней записи базы данных

class add_marshrut(CreateView):
    """ Добавление данных о маршруте
    """
    model = model_marshrut_class  # модель данных
    form_class = form_marshrut_class # форма
    template_name = "marshrut/add_marshrut.html"  # шаблон от куда данные считываются
    success_url = '.' #   интернет адрес по которому будет выполнено перенаправление
    formset = None      # начальное значение формы, не определено

    '''Модуль для получения количества элементов маршрута (взлет/посдка) '''
    def get(self, request, *args, **kwargs):# РАЗДЕЛ ДЛЯ ДОБВАЛЕНИЯ В ОДНОМ ОКНЕ НЕСКОЛЬКИХ ЗАПИСЕЙ
        id_poezka, zl = kol_polet(poezdka) # соответственно передаем значения из функции переменным /id_poezka, zl/
        form_set = modelformset_factory(model_marshrut_class, form=form_marshrut_class, extra=zl+1)# создаем объект /form_set/
        # на основе класса модели , формы /form/, и количества дублирований (повторений в форме) /extra=/
        print(id_poezka, 'последняя запись в бд поездка')
        self.formset = form_set(queryset=model_marshrut_class.objects.filter(viezd__id=id_poezka)) #текущей
        # внутренней переменной /self.formset/ добавляем фильтр к модели бд что бы отображались в окне были только
        # записи маршрута id которых равны последней запсис бд поездка (ЧТОБЫ ОТОБРАЖАЛИСЬ ПОЛЕДНИИ ЭВВЕДЕННЫЕ ЭЛЕМЕНТЫ)
        return super(add_marshrut, self).get(request, *args, **kwargs)

    # cоздается контекст 'formset' который передаеться в форме
    def get_context_data(self, **kwargs):
        context = super(add_marshrut, self).get_context_data(**kwargs)
        context['formset'] = self.formset # контексту /'formset'/ присваиваем текущее значение формы, /self/ указывает на текущее
        return context

    '''С ЭТОГО МОМЕНТА НЕ ПОНЯТНО НИХИРА!!!!!!!!!!'''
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
    """ Д о жтого момента!!!!!!"""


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

# класс удаления записи, осущетсвляеться через polet_list.html
class marshrut_delete(DeleteView):
    model = model_marshrut_class
    form_class = form_marshrut_class
    template_name = 'marshrut/delete_marshrut.html'
    success_message = 'изменены'

    def get_success_url(self):
        return reverse('list_marshrut_url')
