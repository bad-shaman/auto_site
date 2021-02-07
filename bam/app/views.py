from django.urls import reverse_lazy
from django.http import HttpResponseRedirect
from django.contrib.auth.mixins import LoginRequiredMixin, \
                                       PermissionRequiredMixin
from django.views.generic.edit import CreateView
from django.views.generic import ListView, DetailView, UpdateView
from .forms import AddCompanyForm,CompanyFormSet
from .models import Company, CompanyImage


class CompanyListView(ListView):
    '''вывод данных о поездке всех'''

    model = Company

    # queryset = polet_obshee.objects.filter(av_podrazd__contains='2 OAO')

    # пагинатор (количество отображаемых записей на странице)
    paginate_by = 20

    # объект "queryset" элемент поиска или фильтра передаеться
    # объекту - context_object_name ' который переименовывается в 'poezdka'
    # и передается в шаблон
    # значение 'poezdka' передается в шаблон poezdka_list.html
    context_object_name = 'polet_ttt'

    template_name = 'list_marshrut.html'  # шаблон куда данные записываются


# класс будет отображать при нажатии кнопки /Дополнительные сведения/ элементы
# из таблицы /model_marshrut_class/ для текущей записи из таблицы poezdka




# Create your views here.
class CompanyCreate(CreateView):
    model = Company
    template_name = 'add_company.html'
    form_class = AddCompanyForm
    #success_url = 'company/'
    success_url = reverse_lazy('company_create')
    def get(self, request, *args, **kwargs):
        self.object = None
        form_class = self.get_form_class()
        form = self.get_form(form_class)

        company_form = CompanyFormSet()
        return self.render_to_response(self.get_context_data(form=form,
                                                             company_form=company_form))

    def post(self, request, *args, **kwargs):

        self.object = None

        form_class = self.get_form_class()

        form = self.get_form(form_class)

        company_form = CompanyFormSet(self.request.POST, self.request.FILES)

        if (form.is_valid() and company_form.is_valid()):

            return self.form_valid(form, company_form)

        else:

            return self.render_to_response(self.get_context_data(form=form, company_form=company_form))

    def form_valid(self, form, company_form):
        form.instance.user = self.request.user
        self.object = form.save()
        company_form.instance = self.object
        company_form.save()
        return HttpResponseRedirect(self.get_success_url())