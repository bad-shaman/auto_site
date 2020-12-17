from django.urls import reverse_lazy, reverse
from django.http import HttpResponseRedirect
from django.views.generic import CreateView, DeleteView
from django.forms import ModelForm, modelformset_factory
from django.shortcuts import redirect
from django.contrib import messages
from django.views.generic import ListView, DetailView, UpdateView
from django.forms import formset_factory, modelform_factory

from app.form_marshrut import form_marshrut_class
from app.model_marshrut import model_marshrut_class
from app.views_poezdka import poezdka_detail
from app.model_poezdka import poezdka
from app.model_poezdka import poezdka, kov_marsh


class add_marshrut(CreateView):
    """ Добавление данных о маршруте
    """
    model = model_marshrut_class  # модель данных
    form_class = form_marshrut_class

    template_name = "marshrut/add_marshrut.html"  # шаблон от куда данные считываются
    success_url = '.'
    formset = None

    def get(self, request, *args, **kwargs):
        self.formset = form_set()
        return super(add_marshrut, self).get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(add_marshrut, self).get_context_data(**kwargs)
        context['formset'] = self.formset
        return context

    def post(self, request, *args, **kwargs):
        self.formset = form_set(request.POST)
        if self.formset.is_valid():
            self.formset.save()
            messages.api.add_message(request, messages.SUCCESS, "List of categories successfully changed")
            return redirect("add_marshrut_url")
        else:
            messages.api.add_message(request, messages.SUCCESS, "Something is wrong!!!")
            return super(add_marshrut, self).get(request, *args, **kwargs)

    def id_context_data(self, **kwargs):
        context = super(poezdka).get_context_data(**kwargs)
        context['tekushi'] = poezdka.objects.filter(id=self.kwargs['pk'])  # выбор текущей записи, контекст 'tekushi'
        # будет доступенв шаблоне 'osnovnoe/detail_poezdka.html'
        zapis_tekush = poezdka.objects.get(id=self.kwargs['pk'])

        id_tek = zapis_tekush.kol_matsh()
        print('****', id_tek)
        return id_tek

    def get_queryset(self):
        return model_marshrut_class.objects.get(self.pk_url_kwarg)


dff = add_marshrut.id_context_data
print(dff, '+++')
ert = poezdka.objects.last()
d11 = ert.kol_uzastov_marshruta
print('@@@@', d11)
# kov_marsh = None
if kov_marsh == None:
    form_set = modelformset_factory(model_marshrut_class, form=form_marshrut_class, extra=1)
else:
    form_set = modelformset_factory(model_marshrut_class, form=form_marshrut_class, extra=3)

'''
    def get_context_data(self, **kwargs):
        context = super(add_marshrut, self).get_context_data(**kwargs)
        context['formset'] = form_set(queryset=model_marshrut_class.objects.none())
        #context['day_form'] = DayForm()
        return context

    def post(self, request, *args, **kwargs):
        formset = form_set(request.POST)
        #day_form = DayForm(data=request.POST)
        if formset.is_valid():
            return self.form_valid(formset)

    def form_valid(self, formset):
        #day = day_form.cleaned_data['day']
        instances = formset.save(commit=False)
        for instance in instances:
            #instance.day = day
            instance.save()
        return HttpResponseRedirect('"marshrut/add_marshrut.html')

'''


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
