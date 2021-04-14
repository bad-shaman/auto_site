from django.contrib import messages
from django.forms import modelformset_factory
from django.shortcuts import redirect
from django.views.generic import CreateView, DeleteView, DetailView
from django.views.generic import ListView, UpdateView

from app.forms.form_poputno import FormPoputnoclass, BasePoputnFormSet
from app.id_funkzia import kol_polet_tob

from app.models.model_polet_class import Polet_perevozka_model, PoputnoOrgani, Marshrut_model


def add_install(zl):  # функция создает список  с начальными значениями
    # поля /polet/ оно равно последнему элементу в таблице /Polet_perevozka_model/
    initiall = []
    for number in range(zl):
        dfff = {'polet': Polet_perevozka_model.objects.last()}
        initiall.append(dfff)
    return initiall


# # ВНИМАНИЕ last() не точный вариант нужно устанавливаь по ади
# def install_marshrut(zl):
#     # поля /polet/ оно равно последнему элементу в таблице /Marshrut_model/
#     initiall = []
#     for number in range(zl):
#         dfff = {'marshrut': Marshrut_model.objects.last()}
#         initiall.append(dfff)
#     return initiall
#

class AddPoputno(CreateView):
    model = PoputnoOrgani  # модель данных
    form_class = FormPoputnoclass  # форма на основе класса
    # form_class = BasePoputnFormSet
    template_name = "nastroiki/add_poputno.html"  # шаблон от куда данные считываются
    # success_url = reverse_lazy('add_vremia_vzlet_url')  # интернет адрес по которому будет выполнено перенаправление
    formset = None  # начальное значение формы, не определено
    obj_marshrut = None
    form_set1 = None

    ''' метод гет для начального отображения окна (пустого)'''
    def get(self, request, *args, **kwargs):  # передаем в функцию

        initiall_polet, kov_tob = kol_polet_tob(
            Polet_perevozka_model,
            Marshrut_model)  # соответственно передаем значения из функции переменным /

        # экземпляра класса реквест (данные содержащиеся в запросе)
        # и неопределнное количестов именнованных позиционных параметров
        # last = Polet_perevozka_model.objects.all().order_by('id').last()  # последнее значение записи в БД  /poezdka/
        # kol_tob = last.kol_poputo_organov
        """cоздаем экземпляр /modelformset_factory/ передаем в качестве параметров 
        модель базы данных, extra - сколько раз повторить элемент формы,/can_delete=True/ - элемент
        для отображения в форме пункта /удалить/, exclude - какие поля исключить"""
        form_set1 = modelformset_factory(PoputnoOrgani, extra=kov_tob,
                                         can_delete=True,fields="__all__")
        # self.formset = form_set1(initial=init, queryset=Marshrut_model.objects.none())
        # initiall = []
        # init={'polet':last}
        #
        # initiall.append(init)
        print(initiall_polet, kov_tob,"***************")
        init=initiall_polet
        self.formset = form_set1(initial=init,queryset=PoputnoOrgani.objects.none())
        # self.formset = form_set1(queryset=Model_vremia_vzleta_class.objects.none())  # если не нужно выводить
        # значения из базы ----- ВЫВЕСТИ ПУСТУЮ ФОРМУ
        return super(AddPoputno, self).get(request, *args, **kwargs)

    """метод post для передачи заполненной формы"""

    def post(self, request, *args, **kwargs):
        # initial = [{'marshrut': "iiiii"}]

        # cоздаем экземпляр класса повторяющейся формы
        form_set = modelformset_factory(PoputnoOrgani,
                                        can_delete=True,fields="__all__")


        self.formset = form_set(request.POST)  # текущему экземпляру формы передаем пришедшие
        # данные POST запроса (в виде словаря)
        if self.formset.is_valid():  # если метод формы is_valid принимает значение True





            self.formset.save()
            messages.api.add_message(request, messages.SUCCESS, "List of categories successfully changed")
            return redirect("add_marshrut")  # перенаправляем после успеха на нужный url
            # по имени указанному в файле url
        else:  # если валидация не прошла выводи ошибку и с ранее введенными параметрами
            # снова отображаем форму
            messages.api.add_message(request, messages.SUCCESS, "Ошибка!")
            return super(AddPoputno, self).get(request, *args, **kwargs)

            # cоздается контекст 'formset' который передаеться форме

    # в шаблон передаем контекст и работаем с ним
    def get_context_data(self, **kwargs):
        context = super(AddPoputno, self).get_context_data(**kwargs)
        context['form'] = self.formset  # контекст формы
        last = Polet_perevozka_model.objects.last()
        context['polet'] = last  # контекст крайне записи полета
        context["marshrut"] = PoputnoOrgani.objects.filter(polet_id=last.id)

        return context


# class MarshrutList(ListView):  # класс вывода элементо бд на страницу
#     model = Marshrut_model  # модель таблицы данных о маршруте
#     paginate_by = 15  # пагинатор (сколько записей будет на странице)
#     context_object_name = 'form'  # имя контекста доступное в шаблоне /marshrut/list_marshrut.html/
#     template_name = 'marshrut/marshrut_list.html'  # расположение шабона в проекте


    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     nn=self.kwargs['pk'] # текущее значения ади главной таблицы (таблицы )
    #     context['marshrut'] = Marshrut_model.objects.filter(polet_id=nn)
    #     # ddd=ModelVremiaVzleta.objects.filter(marshrut_id=nn)
    #     #
    #     # context['vzlet11']=ddd
    #
    #     return context


# детализация марщрута вывод данных о времени
# class MarshrutDetail(DetailView):  # класс уточнения одной записи в таблице
#     model = Marshrut_model  # подключаем модель к базе данных
#     queryset = Marshrut_model.objects.all()  # атрибут класса для фильтрации
#     template_name = 'marshrut/detail_marshrut.html'
#
#     def guery_set(self):
#         return self.request.GET.get('pk')
#
#     """ функция для создания контекста 'vzlet' и передачи его в шаблон отображения
#     осуществляеться выборка значени маршрута для текуще записи"""
#
#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)  # обращение к свойствам родителя
#         nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
#         context['vzlet1'] = ModelVremiaVzleta.objects.filter(marshrut_id=nn)  # все точки маршрута
#
#         return context
#
#     def get_success_url(self):  # функция перенаправления на страницу после
#         # успешного изменения по именнованному url
#         return reverse('list_poezdka_url')


#
# class MarshrutUpdate(UpdateView):  # класс для редактирования записи в аблице
#     model = Marshrut_model
#     form_class = FormMarshrut  # класс формы необходимы для передачи в шаблон
#     template_name = 'marshrut/update_marshrut.html'
#
#     def get_success_url(self):  # функция перенаправления на страницу после
#         nn = self.kwargs['pk']  # текущее значение id (Маршрута)
#         id_tekushi = id_polet_tekushi(nn, Marshrut_model)  # передаем в функцию
#
#         return reverse('detail_polet', args=[id_tekushi])
#
#
#
# class MarshrutDelete(DeleteView):  # класс удаления записи, осущетсвляеться через polet_viezdlist.html
#     model = Marshrut_model
#     form_class = FormMarshrut
#     template_name = 'marshrut/delete_marshrut.html'
#     success_message = 'изменены'
#
#     def get_success_url(self):
#         return reverse('list_marshrut_url')
