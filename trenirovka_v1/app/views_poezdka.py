from django.views.generic import CreateView, DeleteView
from django.views.generic import ListView, DetailView, UpdateView
from django.urls import reverse_lazy, reverse
from app.model_poezdka import poezdka
from app.model_marshrut import model_marshrut_class
from app.form_poezdka import form_poezdka_class


class add_poezdka(CreateView):
    """ Добавление данных о поездке
    """

    model = poezdka  # модель данных

    form_class = form_poezdka_class  # бланк формы используемой для ввода данных

    template_name = "osnovnoe/add_poezdka.html"  # шаблон куда данные записываются

    # в случае успешного добавления
    # функция reverse_lazy  создает
    # путь по значению 'add_poezdka_url' из параметров "url_poezdka.html"

    # в случае успешного добавления (реверс обратное преобразование)
    success_url = reverse_lazy(
        'add_marshrut_url')  # интернет адрес (именованный) по которому будет выполнено перенаправление после выполнения


class poezdka_list(ListView):
    '''вывод данных о поездке всех'''

    model = poezdka

    # queryset = polet_obshee.objects.filter(av_podrazd__contains='2 OAO')

    # пагинатор (количество отображаемых записей на странице)
    paginate_by = 20

    # объект "queryset" элемент поиска или фильтра передаеться
    # объекту - context_object_name ' который переименовывается в 'poezdka'
    # и передается в шаблон
    # значение 'poezdka' передается в шаблон poezdka_list.html
    context_object_name = 'poezdka'

    template_name = 'osnovnoe/poezdka_list.html'  # шаблон куда данные записываются

class poezdka_detail(DetailView):
    model = poezdka# подключаем модель к базе данных
    #queryset = poezdka.objects.all()  # атрибут класса для фильтрации
    print("ddd")
    template_name = 'marshrut/list_marshrut.html'

    # будет доступенв шаблоне 'osnovnoe/detail_poezdka.html'
    #def guery_set(self):
    #    print('***',self.request.GET.get('pk') )
    #    return self.request.GET.get('pk')

    # передает в шаблон объект posts которому моежт присвоен результат
    # фильтра любой таблицы (как доуточнение)
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)



        nn=self.kwargs['pk'] # текущее значения ади главной таблицы (таблицы )
        context['polet_ttt'] = model_marshrut_class.objects.filter(viezd_id=nn)

        print(nn, "текущее знапчение ади поездки")
        return context




class poezdka_update(UpdateView):
    '''класс изменения выбранной записи в таблице'''

    model = poezdka # подключаем модель к базе данных

    form_class = form_poezdka_class # бланк формы используемой для ввода данных

    template_name = 'osnovnoe/update_poezdka.html'# шаблон куда данные записываются

    # осуществляеться переход по ИМЕННОВАННОМУ идентификтору URL
    # сопоставленного пути в  'url_poezdka.html'  (реверс , 'list_poezdka_url'
    # первращается в полный путь)
    def get_success_url(self):
        return reverse('list_poezdka_url')


# класс удаления записи, осущетсвляеться через polet_list.html
class poezdka_delete(DeleteView):
    '''класс удаления выбранной записи в таблице атрибуты и функции аналогичны /class poezdka_update(UpdateView)/ '''
    model = poezdka
    form_class = form_poezdka_class
    template_name = 'osnovnoe/delete_poezdka.html'

    success_message = 'изменены' # cообщение возникающее после выполнения

    def get_success_url(self):
        return reverse('list_poezdka_url')
