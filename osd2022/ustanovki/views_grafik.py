# import plotly
# from plotly.offline import plot
# import plotly.graph_objects as go
# from ustanovki.model.model_av_podrazdelen import Av_Podrazdelenie_Model
#
# qweri=Av_Podrazdelenie_Model.objects.all()
# labels=[]
# values=[]
#
# for tek_av_podrazdelen in qweri:
#     step1=tek_av_podrazdelen.av_podrazd
#     step2=tek_av_podrazdelen.razchod_topliva
#     labels.append(step1)
#     values.append(step2)
#
#
#
#
# # labels = ['Вертолеты','Самолеты','БАС']
# # values = [450, 2500, 1053]
#
# fig = go.Figure(data=[go.Pie(labels=labels, values=values)])
# plt_div=plot(fig, output_type='div')
#
# # fig.show()
#
# print(plotly.__version__)

# import plotly.graph_objects as go
#
# labels = ['Вес рксурс','ОАО СН','1_АО','2 ОАО']
# values = [4500, 2500, 1053, 500]
# #
# # pull is given as a fraction of the pie radius
# fig = go.Figure(data=[go.Pie(labels=labels, values=values, pull=[0, 0, 0.2, 0])])
# fig.show()