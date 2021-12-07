# from datetime import datetime
#
# from django.contrib.auth import get_user_model
# from django.test import TestCase,Client, RequestFactory
#
# from ustanovki.model.model_av_podrazdelen import Av_Podrazdelenie_Model
# from ustanovki.views.views_av_podrazd import Add_Av_Podrazdelen
#
# # создаем объект юзер
# User = get_user_model()
#
# # класс тестирования модели ав_подразделение
#
# class Av_PodrazdTest(TestCase):
#     # функция установки значений
#     def setUp(self):
#         self.user = User.objects.create(username="TestName", password="passTest")
#         self.av_podrazd = Av_Podrazdelenie_Model.objects.create(
#             av_podrazd='11_ОАО',
#             nalizie_AT=True,
#             nalizie_agob=True,
#             mezregion=True,
#             id_nomer=66,
#             zaplanirovan_nalet=datetime.today(),
#             resurs_izrashodovan=datetime.today(),
#             zaplanirovano_toplivo=1500,
#             razchod_topliva=1000)
#
#     # функция для тестирования добавления элементов по указаноому урлу
#     def test_add_av_podrazd(self):
#         factory=RequestFactory()
#         request=factory.get('')
#         request.user=self.user
#         response=Add_Av_Podrazdelen.as_view()(request,av_podrazd='11_ОАО',
#             nalizie_AT=True,
#             nalizie_agob=True,
#             mezregion=True,
#             id_nomer=66,
#             zaplanirovan_nalet=datetime.today(),
#             resurs_izrashodovan=datetime.today(),
#             zaplanirovano_toplivo=1500,
#             razchod_topliva=1000)
#         self.assertEqual(response.status_code,302)
#         self.assertEqual(response.url,'/add_av_podrazd/')
#         # # создаем объект клиент
#         # client=Client()
#         # # адрес запроса
#         # response=client.get('/add_av_podrazd/')
        # # проверка запроса на статус кода 200, тоесть подключение к серверу
        # self.assertEqual(response.status_code,200)

    # def test_add_av_Podrazd(self):
    #     # self.av_podrazd.av_podrazd.add()
    #     self.assertIn(self.av_podrazd,)



# # from django.core.urlresolvers import reverse

#
# class HomeTests(TestCase):
#     def test_home_view_status_code(self):
#         url = reverse('home')
#         response = self.client.get(url)
#         self.assertEquals(response.status_code, 200)
# import plotly.plotly as py


# import plotly.graph_objs as go
# from plotly.offline import download_plotlyjs, init_notebook_mode, plot, iplot
# init_notebook_mode(connected=True)
# import pandas as pd
# map_data = dict(type='choropleth', locations=['MI', 'CO', 'FL', 'IN'],
#                 locationmode='USA-states', colorscale='Portland',
#                 text=['Michigan', 'Colorado', 'Florida', 'Indiana'],
#                 z=[1.0,2.0,3.0,4.0], colorbar=dict(title="USA States") )
# map_layout = dict(geo = {'scope':'usa'})
# map_actual = go.Figure(data=[map_data], layout=map_layout)
#
# iplot(map_actual)
