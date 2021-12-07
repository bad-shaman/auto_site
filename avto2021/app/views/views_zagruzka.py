from django.contrib import messages
from django import forms

# модуль создания набора форм
from django.forms import modelformset_factory
from django.shortcuts import redirect
from django.urls import reverse
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView

from app.forms.form_zagruzka import FormZagruzka,FormZagruzka1, BaseZagruzkaFormSet, BaseVigruzkaFormSet, \
    FormVigruzka, FormVigruzka1
from app.id_funkzia import inizial_zagruzka, id_polet_zagruzka, id_polet_tekushi
from app.models.model_poezdka import MarshrutModel, PoezdkaModel, ModelPoputno
from app.models.model_poezdka import ModelVigruzka, ModelZagruzka


class AddZagruzka(CreateView):
    '''Модуль для добавления загрузки в точках посадки '''

    model = ModelZagruzka  # модель данных
    form_class = FormZagruzka  # форма на основе класса
    template_name = "zagruzka/add_zagruzka.html"  # шаблон от куда данные считываются
    # success_url = reverse_lazy('add_vremia_vzlet_url')  # интернет адрес по которому будет выполнено перенаправление
    formset = None  # начальное значение формы, не определено
    obj_marshrut = None
    form_set1 = None
    # queryset = Marshrut_model.objects.last()
    def get(self, request, *args, **kwargs):  # передаем в функцию
        # экземпляра класса реквест (данные содержащиеся в запросе)
        # и неопределнное количестов именнованных позиционных параметров
        #  метод гет для начального отображения окна (пустого)
        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        marshrut, kov_tob = inizial_zagruzka(nn, MarshrutModel, PoezdkaModel, ModelPoputno, ModelZagruzka)  # передаем функции
        # """cоздаем экземпляр /modelformset_factory/ передаем в качестве параметров
        # модель базы данных, extra - сколько раз повторить элемент формы,/can_delete=True/ - элемент
        # для отображения в форме пункта /удалить/, exclude - какие поля исключить"""
        # kol_tob=Polet_perevozka_model.objects.get(id_poezka)
        # dd=kol_tob.kol_poputo_organov
        # print(dd,"^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^")
        # для создания набоа форм в качестве параметра береться молель бд /ModelZagruzka/,
        # количество повторений окна /extra=/, элемент для удаления окна /can_delete=True/,
        # общие параметра основного окна в котором располагаеться набор форм /formset=/ , само
        # окно которое требуться повторить несколько раз
        # если параметр   /form=/ не указан
        # то окно создаеться атоматически и необходимо указывать параметр filds или exclude  и widgets

        #ТОЕСТЬ / form_set1/ ЭТО КЛАСС СОЗДАННЫЙ НА ОСНОВЕ ДРУГИХ!!!!
        form_set1 = modelformset_factory(ModelZagruzka, extra=kov_tob,
                                         can_delete=True, formset=BaseZagruzkaFormSet, form=FormZagruzka,)  # formset=BaseZagruzkaFormSet


# widgets={"organ_bezopasnosti":forms.TextInput(attrs={'cols': 60, 'rows': 10})}
        """ создаем экземпляр формы привязанный к текущему экземпляру объекта создания записи 
        и передаем параметры  /initial/ начальные параметры полей в виде словаря, queryset=Model_vremia_vzleta_class.objects.none() -
        означает что форма будет пуст будут присутствовать ЕСЛИ НУЖНЫ КОНКРЕТНЫЕ ЗНАЧЕНИЯ ВСТАВЛЯЕМ ПАРАМЕТРЫ ВЫБОРКИ """
        self.formset = form_set1(initial=marshrut, queryset=ModelZagruzka.objects.none())

        # self.formset = form_set1(queryset=Model_vremia_vzleta_class.objects.none())  # если не нужно выводить
        # значения из баая, ранеевведенные данные незы ----- ВЫВЕСТИ ПУСТУЮ ФОРМУ
        return super(AddZagruzka, self).get(request, *args, **kwargs)

    """метод post для передачи заполненной формы"""

    def post(self, request, *args, **kwargs):

        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi = id_polet_tekushi(nn, MarshrutModel)  # передаем функци
        # cоздаем экземпляр класса повторяющейся формы

        form_set = modelformset_factory(ModelZagruzka,
                                        can_delete=True, can_order=True, exclude=("zagruzka_is_save",))
        self.formset = form_set(request.POST)  # текущему экземпляру формы передаем пришедшие
        # данные POST запроса (в виде словаря)
        if self.formset.is_valid():  # если метод формы is_valid принимает значение True
            # тоесть форма валидна то записываем форму
            self.formset.save()
            # вывод сообщения в случае успешного добавления
            messages.add_message(request, messages.SUCCESS, "Информация добавлена")

            # переход на страницу детализации по значению id главной записи
            # return redirect('add_marshrut_zagruzka_url', pk=nn)
            return redirect('detail_polet_add_url', pk=id_tekushi)
        else:  # если валидация не прошла выводи ошибку и с ранее введенными параметрами
            # снова отображаем форму
            messages.api.add_message(request, messages.SUCCESS, "Ошибка какаято!")
            # return redirect('add_marshrut_zagruzka_url', pk=nn)
            return super(AddZagruzka, self).get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        ''' Функция для фрмирования контекста'''

        # cоздается контекст 'formset' который передаеться форме
        # в шаблон передаем контекст и работаем с ним
        context = super(AddZagruzka, self).get_context_data(**kwargs)
        context['form'] = self.formset  # контекст формы

        # БЛОК для получения текущей записи таблицы полет
        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        tozka = MarshrutModel.objects.get(id=nn)  # текущее значение записи маршрута
        znazenie = tozka.pezdka_id  # получаем ади текущей записи таблицы полет
        context["polet_tekush"] = PoezdkaModel.objects.get(id=znazenie)
        # КОНЕЦ БЛОКА

        # БЛОК МАРШРУТА
        zet = MarshrutModel.objects.filter(pezdka_id =znazenie)
        context["marshrut"] = zet
        # КОНЕЦ БЛОКА МАРШРУТА

        dd1 = self.model.objects.filter(marshrut_id=nn)
        context['passasir'] = dd1
        print(dd1, "Контекст")
        return context

# вьюха детализации окна (Детализация загрузки) выводит элементы редактирования в окне и
# сведения что загрузили в текущей точки
class MarshrutDetailZagruzka(DetailView):


    # подключаем модель к базе данных
    model = MarshrutModel
    queryset = MarshrutModel.objects.all()  # атрибут класса для фильтрации (выбрать все элементы)
    template_name = 'zagruzka/detail_zagruzka.html'

    def guery_set(self):
        return self.request.GET.get('pk')

    # передает в шаблон объект posts которому моежт присвоен результат
    # фильтра любой таблицы (как доуточнение)

    """ функция для создания контекста 'vzlet' и передачи его в шаблон отображения 
    осуществляеться выборка значени загрузки для текущей записи маршрута"""
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)  # обращение к свойствам родителя
        nn = self.kwargs['pk']  # текущее значения ади текущей точки маршрута
        context['vzlet1'] = ModelZagruzka.objects.filter(marshrut_id=nn)  # кверисет  всех органов
        # безоасности с элеменами загрузки для текщей точки маршрута

        # вызов статик метода для получения сведений по загрузке уже введенных для текущей
        # айди маршрута
        spisok_zaguz = MarshrutDetailZagruzka.spisok_zagruzka(nn)
        # передаем полученный /spisok_zaguz/ словарь в контекст
        context['marshrut'] = spisok_zaguz

        return context

    def get_success_url(self):  # функция перенаправления на страницу после
        # успешного изменения по именнованному url
        return reverse('list_poezdka_url')

    @staticmethod
    def spisok_zagruzka(nn):
    #функция созания списка загрузки для текущей точки маршрута

        zagruz = ModelZagruzka.objects.filter(marshrut_id=nn) # по айди текущей точки маршрута
    # создаем кверисет списка всех элеметов загрузки

        try: # если нет иключений то входи в блок выполнения
            spisok = {}# cловарь для передачи полученного результата загрузки в контекст
            spisok_temp = {} # рабочий словарь
            spisok2 = [] #текущий массив
            i = 1
            for it in zagruz: # цикл по кверисет всего набора загрузки для текущей записи

                # БЛОК для добавления элементов загрузки в список
                spisok2.append("орган")  # ,,("Загружено груза "),(it.kol_gruza_zagruzeno)
                spisok2.append(it.organ_bezopasnosti.organ_bezopasnosti)
                spisok2.append("Загружено груза ")
                spisok2.append(it.kol_gruza_zagruzeno)
                spisok2.append("Загружено пасажиров")
                spisok2.append(it.kol_passazirov_zagruzeno)
                #Конен блока

                #БЛОК  добавления текущего массива в словарь
                spisok_temp = {
                    i: ["орган", it.organ_bezopasnosti.organ_bezopasnosti, "Загружено груза ", it.kol_gruza_zagruzeno,
                        "Загружено пасажиров", it.kol_passazirov_zagruzeno]}
                i += 1
                # КОНЕЦ БЛОКА
                spisok.update(spisok_temp) # объединяем словари так так при итерации в словаре /spisok_temp/
                # элемент /i/ затираеться новым значение а не добавляеться
        except:# если ошибка выводи сообщение
            spisok = ["Данные отсутствую"]
        return spisok


# класс для редактирования записи в аблице
class ZagruzkaUpdate(UpdateView):
    model = ModelZagruzka
    form_class = FormZagruzka1
    template_name = 'zagruzka/update_zagruzka.html'

    # осуществляеться переход по ИМЕННОВАННОМУ идентификтору URL
    # сопоставленного пути в  url_polet.py (реверс , 'list_polet'
    # первращается в полный путь)
    # def get_success_url(self):
    #     return reverse('list_marshrut_url')
    def get_success_url(self):
        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi = id_polet_zagruzka(nn, ModelZagruzka, MarshrutModel)
        return reverse('detail_poezdka_url', args=[id_tekushi])


class ZagruzkaDelete(DeleteView):
    model = ModelZagruzka
    form_class = FormZagruzka
    template_name = 'zagruzka/delete_zagruzka.html'
    success_message = 'изменены'

    def get_success_url(self):
        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi = id_polet_zagruzka(nn, ModelZagruzka, MarshrutModel)
        return reverse('detail_poezdka_url', args=[id_tekushi])


class AddVigruzka(CreateView):
    model = ModelVigruzka  # модель данных
    form_class = FormVigruzka  # форма на основе класса
    template_name = "zagruzka/add_vigruzka.html"  # шаблон от куда данные считываются
    # success_url = reverse_lazy('add_vremia_vzlet_url')  # интернет адрес по которому будет выполнено перенаправление
    formset = None  # начальное значение формы, не определено
    obj_marshrut = None
    form_set1 = None

    def get(self, request, *args, **kwargs):  # передаем в функцию
        ''' метод гет для начального отображения окна (пустого)'''
        # экземпляра класса реквест (данные содержащиеся в запросе)
        # и неопределнное количестов именнованных позиционных параметров

        nn = self.kwargs['pk']  # текущее значение id (Маршрута)

        marshrut, kov_tob = inizial_zagruzka(nn, MarshrutModel, PoezdkaModel, ModelPoputno,
                                             ModelVigruzka)  # передаем функции
        """cоздаем экземпляр /modelformset_factory/ передаем в качестве параметров
        модель базы данных, extra - сколько раз повторить элемент формы,/can_delete=True/ - элемент
        для отображения в форме пункта /удалить/, exclude - какие поля исключить"""

        form_set1 = modelformset_factory(ModelVigruzka, extra=kov_tob,
                                         can_delete=True, exclude=("vigruzka_is_save",), formset=BaseVigruzkaFormSet, form=FormVigruzka)
        """ создаем экземпляр формы привязанный к текущему экземпляру объекта создания записи 
        и передаем параметры  /initial/ начальные параметры полей в виде словаря, queryset=Model_vremia_vzleta_class.objects.none() -
        означает что форма будет пустая, ранеевведенные данные не будут присутствовать"""
        self.formset = form_set1(initial=marshrut, queryset=ModelVigruzka.objects.none())
        # self.formset = form_set1(queryset=Model_vremia_vzleta_class.objects.none())  # если не нужно выводить
        # значения из базы ----- ВЫВЕСТИ ПУСТУЮ ФОРМУ
        return super(AddVigruzka, self).get(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        """метод post для передачи заполненной формы"""

        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi = id_polet_tekushi(nn, MarshrutModel)  # передаем функци
        # cоздаем экземпляр класса повторяющейся формы
        # cоздаем экземпляр класса повторяющейся формы
        form_set = modelformset_factory(ModelVigruzka,
                                        can_delete=True, exclude=("vigruzka_is_save",), formset=BaseVigruzkaFormSet, form=FormVigruzka )
        self.formset = form_set(request.POST)  # текущему экземпляру формы передаем пришедшие
        # данные POST запроса (в виде словаря)
        if self.formset.is_valid():  # если метод формы is_valid принимает значение True
            # тоесть форма валидна то записываем форму
            self.formset.save()
            messages.api.add_message(request, messages.SUCCESS, "Ошибка")
            return redirect('detail_polet_add_url', pk=id_tekushi)
        else:  # если валидация не прошла выводи ошибку и с ранее введенными параметрами
            # снова отображаем форму
            messages.api.add_message(request, messages.SUCCESS, "Ошибка какаято!")
            return super(AddVigruzka, self).get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        ''' Функция для фрмирования контекста'''

        # cоздается контекст 'formset' который передаеться форме
        # в шаблон передаем контекст и работаем с ним
        context = super(AddVigruzka, self).get_context_data(**kwargs)
        context['form'] = self.formset  # контекст формы

        # БЛОК для получения текущей записи таблицы полет
        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        tozka = MarshrutModel.objects.get(id=nn)  # текущее значение записи маршрута
        znazenie = tozka.pezdka_id  # получаем ади текущей записи таблицы полет
        context["polet_tekush"] = PoezdkaModel.objects.get(id=znazenie)
        # КОНЕЦ БЛОКА

        # БЛОК МАРШРУТА определяем текущую точку загрузки (пункт маршрута)
        zet = MarshrutModel.objects.get(id=nn)
        context["marshrut1"] = zet
        # КОНЕЦ Блока

        # блок контекста
        dd1 = self.model.objects.filter(marshrut_id=nn)
        context['passasir'] = dd1
        print(dd1, "Контекст")
        return context

# класс для редактирования записи в аблице
class VigruzkaUpdate(UpdateView):
    model = ModelVigruzka
    form_class = FormVigruzka1
    template_name = 'zagruzka/update_zagruzka.html'

    # осуществляеться переход по ИМЕННОВАННОМУ идентификтору URL
    # сопоставленного пути в  url_polet.py (реверс , 'list_polet'
    # первращается в полный путь)
    # def get_success_url(self):
    #     return reverse('list_marshrut_url')
    def get_success_url(self):
        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi = id_polet_zagruzka(nn, ModelZagruzka, MarshrutModel)
        return reverse('detail_poezdka_url', args=[id_tekushi])


# класс удаления записи, осущетсвляеться через polet_list.html
class VigruzkaDelete(DeleteView):
    model = ModelVigruzka
    form_class = FormVigruzka
    template_name = 'zagruzka/delete_zagruzka.html'
    success_message = 'изменены'

    def get_success_url(self):
        nn = self.kwargs['pk']  # текущее значение id (Маршрута)
        id_tekushi = id_polet_zagruzka(nn, ModelVigruzka, MarshrutModel)
        return reverse('detail_poezdka_url', args=[id_tekushi])


class MarshrutDetailVigruzka(DetailView):
    # подключаем модель к базе данных
    model = MarshrutModel
    queryset = MarshrutModel.objects.all()  # атрибут класса для фильтрации
    template_name = 'zagruzka/detail_vigruzka.html'

    def guery_set(self):
        return self.request.GET.get('pk')

    # передает в шаблон объект posts которому моежт присвоен результат
    # фильтра любой таблицы (как доуточнение)

    """ функция для создания контекста 'vzlet' и передачи его в шаблон отображения 
    осуществляеться выборка значени маршрута для текуще записи"""

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)  # обращение к свойствам родителя
        nn = self.kwargs['pk']  # текущее значения ади главной таблицы (таблицы )
        context['vzlet1'] = ModelVigruzka.objects.filter(marshrut_id=nn)  # все точки маршрута

        return context

    def get_success_url(self):  # функция перенаправления на страницу после
        # успешного изменения по именнованному url
        return reverse('list_poezdka_url')
