#
# from django.urls import reverse_lazy, reverse
# from django.views.generic import CreateView, DeleteView, DetailView
# from app.models.model_polet_class import Polet_perevozka_model, Marshrut_model
#
# class ZelosnostDetail(DetailView):
#     ''' Отображение детализации маршрута при нажатии кнопки выводяться записи
#     маршрута привязанные   к текущей записи полета '''
#     model = Polet_perevozka_model# подключаем модель к базе данных
#     #queryset = poezdka.objects.all()  # атрибут класса для фильтрации
#     template_name = 'polet/detail_marshrut.html'
#
#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         nn=self.kwargs['pk'] # текущее значения ади главной таблицы (таблицы )
#        # if
#         context['marshrut'] = Marshrut_model.objects.filter(polet_id=nn)
#
#         return context
#
#     def get_success_url(self): # функция перенаправления на страницу после
#         # успешного изменения по именнованному url
#         return reverse('list_poezdka_url')
#
