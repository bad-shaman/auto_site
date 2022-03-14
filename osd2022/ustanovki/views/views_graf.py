# рисование диаграмм
import plotly.graph_objects as go
from django.views.generic import TemplateView
from plotly.offline import plot

from ustanovki.model.model_shtat import Letnai_Podgotovka_model


class Graph(TemplateView):
    template_name = 'av_podrazdelen/list_graf.html'

    def get_context_data(self, **kwargs):
        context = super(Graph, self).get_context_data(**kwargs)

        # получаем данные из бд
        # av=Av_Podrazdelenie_Model.objects.all()
        # av=Letnai_Podgotovka_model.objects.all()
        # # создаем сисок для складирования данных
        # spisok=[[],[],[],]
        # # складируем данные по отдельности
        # for iter_1 in av:
        #     spisok[0].append(iter_1.av_podrazd)
        #     spisok[1].append(iter_1.zaplanirovano_toplivo)
        #     spisok[2].append(iter_1.razchod_topliva)
        #

        # qweri = Av_Podrazdelenie_Model.objects.all()
        # qweri = Letnai_Podgotovka_model.objects.all()
        qweri = Letnai_Podgotovka_model.objects.filter(
            vid_letnoi_podgot='Летная подготовка отряда (Управления, Базы, Центра)')
        labels = []
        values = []

        for tek_av_podrazdelen in qweri:
            step1 = tek_av_podrazdelen.av_podrazd.av_podrazd
            step2 = tek_av_podrazdelen.resurs_toplivo_ostatok
            labels.append(step1)
            values.append(step2)

        labels1 = []
        values1 = []
        qweri1 = Letnai_Podgotovka_model.objects.filter(vid_letnoi_podgot='Сборы специалистов СПДГ')
        for tek_av_podrazdelen in qweri1:
            step1 = tek_av_podrazdelen.av_podrazd.av_podrazd
            step2 = tek_av_podrazdelen.resurs_toplivo_ostatok
            labels1.append(step1)
            values1.append(step2)

        # круговая диаграмма
        fig1 = go.Figure(data=[go.Pie(labels=labels1, values=values1)])

        # линейная диаграмма
        fig = go.Figure([go.Bar(x=labels, y=values)])
        # fig.show()
        # fig2 = go.Figure([go.Bar(x=labels1,y=values1)])
        plt_div = plot(fig, output_type='div')
        # fig1 = plot(fig2, output_type='div')
        fig1 = plot(fig1, output_type='div')
        context['graph'] = plt_div

        context['stop'] = fig1

        return context

        # x = [-2,0,4,6,7]
        # y = [q**2-q+3 for q in x]
        # trace1 = go.Scatter(x=x, y=y, marker={'color': 'red', 'symbol': 104, 'size': "10"},
        #                     mode="lines",  name='1st Trace')
        # data=go.Data([trace1])
        # layout=go.Layout(title="Meine Daten", xaxis={'title':'x1'}, yaxis={'title':'x2'})
        # figure=go.Figure(data=data,layout=layout)
        # div = plot()opy.plot(figure, auto_open=False, output_type='div')
        #
        #

# class Grafik_ListView(ListView):  # Класс вывода информации на экран
#
#     model = Av_Podrazdelenie_Model  # Модель для наследования
#     fields = '__all__'  # поля отображения
#     # success_url = reverse_lazy('create_pol')  # url адрес куда переходим после успешного
#     # выполнения операции
#     template_name = 'av_podrazdelen/list_av_podrazd.html'  #
#     context_object_name = 'form_av_podrazd'
#     # context_object_name  если не указать то контекст по умолчанию
#     # будет object_list
#     queryset = Av_Podrazdelenie_Model.objects.all()
