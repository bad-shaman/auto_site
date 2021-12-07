# рисование диаграмм
import plotly
from plotly.offline import plot
import plotly.graph_objects as go
import pandas


from django.views.generic import  TemplateView
from ustanovki.model.model_av_podrazdelen import Av_Podrazdelenie_Model

class Graph(TemplateView):
    template_name = 'av_podrazdelen/list_graf.html'
    def get_context_data(self, **kwargs):
        context = super(Graph, self).get_context_data(**kwargs)

        # получаем данные из бд
        av=Av_Podrazdelenie_Model.objects.all()
        # создаем сисок для складирования данных
        spisok=[[],[],[],]
        # складируем данные по отдельности
        for iter_1 in av:
            spisok[0].append(iter_1.av_podrazd)
            spisok[1].append(iter_1.zaplanirovano_toplivo)
            spisok[2].append(iter_1.razchod_topliva)


        qweri = Av_Podrazdelenie_Model.objects.all()
        labels = []
        values = []

        for tek_av_podrazdelen in qweri:
            step1 = tek_av_podrazdelen.av_podrazd
            step2 = tek_av_podrazdelen.razchod_topliva
            labels.append(step1)
            values.append(step2)

        labels1 = ['Вертолеты','Самолеты','БАС']
        values1 = [450, 2500, 1053]

        # круговая диаграмма
        # fig1 = go.Figure(data=[go.Pie(labels=labels1, values=values1)])

        # линейная диаграмма
        fig = go.Figure([go.Bar(x=labels,y=values)])
        # fig.show()
        plt_div = plot(fig, output_type='div')
        fig1 = plot(fig, output_type='div')

        context['graph'] = plt_div
        context['stop']=fig1
        print(context)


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