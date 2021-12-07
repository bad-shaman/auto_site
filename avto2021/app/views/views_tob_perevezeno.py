
from django.contrib import messages # подключаем модуль вывода сообщений в окне
from django.forms import modelformset_factory# подключаем библиотеку для создание наборов форм
from django.shortcuts import redirect# перенаправление на указанную страницу после выполнения
from django.views.generic import CreateView# класс создания записий из модели и вывода их в шаблоне

from app.forms.form_perevezeno import FormPerevezeno# подключам класс формы для заказчиков
from app.forms.form_perevezeno import BasePerevezenoFormSet# подключам созданный класс для наборов форм

from app.id_funkzia import kol_polet_tob# модуль пользовательских функций для расчета
# различных значений, последнее значение,текущий айди, количество заказчиков и т.д.
from app.models.model_poezdka import PoezdkaModel, ModelPoputno# подключаем модели

# Класс для добавления списка перевозимых органов
class AddPoputno(CreateView):

    model = ModelPoputno  # модель данных
    form_class = FormPerevezeno  # форма на основе класса
    template_name = "perevezeno/add_perevezeno.html"  # шаблон от куда данные считываются
    # success_url = reverse_lazy('add_vremia_vzlet_url')  # интернет адрес по которому будет выполнено перенаправление

    # соответственно передаем значения в функцию переменные /
    # экземпляра класса реквест (данные содержащиеся в запросе)
    # и неопределнное количестов именнованных позиционных параметров
    def get(self, request, *args, **kwargs):  #
        ''' метод гет для начального отображения окна (пустого)'''

        # вызов функциии для определения начальных значений формы (списка ) и значения
        # количества  из таблицы /полет/
        initiall_polet, kov_tob = kol_polet_tob(PoezdkaModel)
        #cоздаем класс на основе /modelformset_factory/ передаем в качестве параметров
        # модель базы данных, extra - сколько раз повторить элемент формы,/can_delete=True/ - элемент
        # для отображения в форме пункта /удалить/, exclude - какие поля исключить,
        # передаем в качестве параметров класс формы/FormPerevezeno/ и класс набора
        # форм /BasePerevezenoFormSet/
        form_set1 = modelformset_factory(ModelPoputno, extra=kov_tob,
                                         formset=BasePerevezenoFormSet, form=FormPerevezeno,)
        init = initiall_polet # cписок органов безопасности передающиеся для начальных значений
        # в форму
        self.formset=form_set1(initial=init)# конструктор экземпляра класса
        return super(AddPoputno, self).get(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        """метод post для передачи заполненной формы"""
        # cоздаем экземпляр класса повторяющейся формы
        form_set = modelformset_factory(ModelPoputno, formset=BasePerevezenoFormSet,
                                        form=FormPerevezeno,)
        self.formset = form_set(request.POST)  # текущему экземпляру формы передаем
        # данные пришедшие из ответа (request.POST) браузера
        organ = self.formset.cleaned_data  # список с данными из формы после валидации он
        # равен списку в котором содержиться все данные из  набора форм
        kol_povtora, povtor = AddPoputno.povtori_tob(organ)  # вызываем функцию статикметод и получаем
        # из нее количество повторов списка тоб и какие повторы
        if kol_povtora > 0:  # если повторы есть то входим в условие и повторяем
            # форму снова
            messages.api.add_message(request, messages.SUCCESS, "Ошибка поля ввода")# вывод в окне сообщения
            messages.info(request, "поля повторяются")# вывод в окне сообщения
            # возварат на повтор формы с введенными ранее данными
            return super(AddPoputno, self).get(request, *args, **kwargs)
        if self.formset.is_valid():  # если метод формы is_valid принимает значение True
            # тоесть форма прошла валидацию
            self.formset.save()# записываем значения набора форм в базу данны
            messages.info(request,  "Добалена информация")# вывод в окне сообщения
            return redirect("add_marshrut_url")  # перенаправляем после успеха на нужный url
            # по имени /"add_marshrut_url"/указанному в файле url
        else:  # если валидация не прошла выводи ошибку и с ранее введенными параметрами
            # снова отображаем форму
            # messages.api.add_message(request, messages.SUCCESS, "Ошибка!")
            return super(AddPoputno, self).get(request, *args, **kwargs)
    # cоздается контекст 'formset' который передаеться форме
    # в шаблон передаем контекст и работаем с ним

    def get_context_data(self, **kwargs):
        """метод  для передачи данных в шабон"""
        context = super(AddPoputno, self).get_context_data(**kwargs)
        context['form'] = self.formset  # контекст формы будет достубен
        # в шаблоне по имени /'form'/
        return context

    # метод для определения повторений в окне ввода
    @staticmethod
    def povtori_tob(organ):

        spis = []# создаем пустой список
        for nn in organ:  # проходим по списку cleaned_data/organ/ и добавляем
            # в новый список только элменты  словаря  'poputno'
            spis.append(nn['poputno'])
        sos = spis  # создаем список в  котором только значения словаря 'poputno'
        i = 0  # нулевой элемент списка
        povtor = []
        for tut in range(len(spis)):  # цикл по количеству елементов в списке (по длине)
            # cписок будет постоянно уменьшаться так как при каждой итерации
            # будет удаляться 0-й элемент
            temp = sos[i]  # считываем нулевой элемент списка всех введенных органов
            # безопасности
            sos.remove(sos[i])  # удаляем нулевой элемент из рабочего списка чтобы
            # он не сранивался сам с собой
            if sos.count(temp):  # если в списке после удаления 0 -го элемента
                # имееться элмент temp то входим в условие и добавляем значение в
                # список как повторяющейся элемент
                povtor.append(temp)
        kol_povtora = len(povtor)  # определяем количество дополнительных повторений
        return kol_povtora,povtor
