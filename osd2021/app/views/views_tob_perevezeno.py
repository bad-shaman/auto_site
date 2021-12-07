from django.contrib import messages
from django.forms import modelformset_factory
from django.shortcuts import redirect
from django.views.generic import CreateView

from django.core.exceptions import ValidationError

from app.forms.form_perevezeno import FormPerevezeno
from app.id_funkzia import kol_polet_tob
from app.models.model_polet import PoletModel, ModelPoputnoOrgani, MarshrutModel
from app.forms.form_perevezeno import BasePerevezenoFormSet

# !!!!!!!!!!!!!!!!!
def add_install(zl):  # функция создает список  с начальными значениями
    # поля /polet/ оно равно последнему элементу в таблице /Polet_perevozka_model/
    initiall = []
    for number in range(zl):
        dfff = {'polet': PoletModel.objects.last()}
        initiall.append(dfff)
    return initiall


# Класс для добавления списка перевозимых органов
class AddPoputno(CreateView):


    model = ModelPoputnoOrgani  # модель данных
    form_class = FormPerevezeno  # форма на основе класса
    # form_class = BasePoputnFormSet
    template_name = "perevezeno/add_perevezeno.html"  # шаблон от куда данные считываются
    # success_url = reverse_lazy('add_vremia_vzlet_url')  # интернет адрес по которому будет выполнено перенаправление
    formset = None  # начальное значение формы, не определено
    obj_marshrut = None
    form_set1 = None

    def get(self, request, *args, **kwargs):  # передаем в функцию
        # соответственно передаем значения в функцию переменные /
        # экземпляра класса реквест (данные содержащиеся в запросе)
        # и неопределнное количестов именнованных позиционных параметров
        ''' метод гет для начального отображения окна (пустого)'''


        # вызов функциии для определения начальных значений формы (списка органов) и значения
        # количества органов из таблицы /полет/
        initiall_polet, kov_tob = kol_polet_tob(
            PoletModel,
            MarshrutModel)


        #cоздаем экземпляр /modelformset_factory/ передаем в качестве параметров
        # модель базы данных, extra - сколько раз повторить элемент формы,/can_delete=True/ - элемент
        # для отображения в форме пункта /удалить/, exclude - какие поля исключить
        form_set1 = modelformset_factory(ModelPoputnoOrgani, extra=kov_tob,fields="__all__", formset=BasePerevezenoFormSet, form=FormPerevezeno)

        init = initiall_polet # cписок органов безопасности передающиеся для начальных значений
        # в форму
        self.formset = form_set1(initial=init, queryset=ModelPoputnoOrgani.objects.none())
        # self.formset = form_set1(queryset=Model_vremia_vzleta_class.objects.none())  # если не нужно выводить
        # значения из базы ----- ВЫВЕСТИ ПУСТУЮ ФОРМУ
        return super(AddPoputno, self).get(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):

        """метод post для передачи заполненной формы"""
        # cоздаем экземпляр класса повторяющейся формы
        form_set = modelformset_factory(ModelPoputnoOrgani,fields="__all__", formset=BasePerevezenoFormSet, form=FormPerevezeno)

        self.formset = form_set(request.POST)  # текущему экземпляру формы передаем пришедшие
        # данные POST запроса (в виде словаря)
        organ = self.formset.cleaned_data  # список с данными из формы после валидации

        kol_povtora, povtor=AddPoputno.povtori_tob(organ) # вызываем функцию статикметод и получаем
        #из нее количество повторов списка тоб и какие повторы

        if kol_povtora>0: #если повторы есть то входим в условие и повторяем
            # форму снова
            messages.api.add_message(request, messages.SUCCESS, "Ошибка поля ввода")
            messages.info(request, "поля повторяются")

            return super(AddPoputno, self).get(request, *args, **kwargs)
        if self.formset.is_valid():  # если метод формы is_valid принимает значение True
            organ=self.formset.cleaned_data # список с данными из формы после валидации
            # print(organ,"метод клин")
            self.formset.save()
            messages.info(request,  "Добалена информация")
            # messages.api.add_message(request, messages.SUCCESS, "Добалена информация")
            return redirect("add_marshrut_url")  # перенаправляем после успеха на нужный url
            # по имени указанному в файле url
        else:  # если валидация не прошла выводи ошибку и с ранее введенными параметрами
            # снова отображаем форму
            # messages.api.add_message(request, messages.SUCCESS, "Ошибка!")
            return super(AddPoputno, self).get(request, *args, **kwargs)

    # cоздается контекст 'formset' который передаеться форме
    # в шаблон передаем контекст и работаем с ним
    def get_context_data(self, **kwargs):
        context = super(AddPoputno, self).get_context_data(**kwargs)
        context['form'] = self.formset  # контекст формы
        last = PoletModel.objects.last()
        context['polet'] = last  # контекст крайне записи полета
        context["marshrut"] = ModelPoputnoOrgani.objects.filter(polet_id=last.id)

        return context
    # метод для поиска совпадений в списке ТОБ
    @staticmethod
    def povtori_tob(organ):
        spis = []
        for nn in organ:  # проходим по списку cleaned_data и добавляем
            # в новый список только элмент словаря по ключу 'organ_bezopasnosti'
            spis.append(nn['organ_bezopasnosti'])
        sos = spis  # создаем список из которого будем удалять данные

        i = 0  # нулевой элемент списка
        povtor = []
        for tut in range(len(spis)):  # цикл по количеству елементов в списке (по длине)
            # cписок будет постоянно уменьшаться так как при каждой итерации
            # будет удаляться 0-й элемент
            temp = sos[i]  # считываем нулевой элемент списка всех введенных органов
            # безопасности
            sos.remove(sos[i])  # удаляем нулевой элемент из рабочего списка чтобы
            # он не сранивался сам с собой
            if sos.count(temp):  # если в списке имееться элмент temp после удаления его
                # с 0-вой позиции то входим в условие и добавляем значение в
                # список как повторяющейся элемент
                povtor.append(temp)

        kol_povtora = len(povtor)  # определяем количество дополнительных повторений

        return kol_povtora,povtor