
from django.urls import path



from app.views_poezdka import add_poezdka, poezdka_detail, poezdka_list, poezdka_update,poezdka_delete
from  app.views_marshrut import add_marshrut, marshrut_detail, marshrut_list, marshrut_update, marshrut_delete
from app.views_vrimia import add_vremia, vremia_detail, vremia_list, vremia_update, vremia_delete


# http://127.0.0.1:8000/
# сопоставляем функции представления каждому url адресу и присваеваем уникальное имя
urlpatterns = [
        # раздел для главного окна /поездка/
        path('', add_poezdka.as_view(), name='add_poezdka_url'), # подключанм url ы приложения тоесть в нашем
        path('detail_poezdka/<int:pk>/', poezdka_detail.as_view(), name='detail_poezdka_url'),
        path('list_poezdka/', poezdka_list.as_view(), name='list_poezdka_url'),
        path('update_poezdka/<int:pk>', poezdka_update.as_view(), name='update_poezdka_url'),
        path('delete_poezdka/<int:pk>', poezdka_delete.as_view(), name='delete_poezdka_url'),

        # раздел седений о маршруте
        path('marshrut/', add_marshrut.as_view(), name='add_marshrut_url'),
        path('detail_marshrut/<int:pk>/', marshrut_detail.as_view(), name='detail_marshrut_url'),
        path('list_marshrut/', marshrut_list.as_view(), name='list_marshrut_url'),
        path('update_marshrut/<int:pk>', marshrut_update.as_view(), name='update_marshrut_url'),
        path('delete_marshrut/<int:pk>', marshrut_delete.as_view(), name='delete_marshrut_url'),

        # раздел седений о времени

        path('vremia/', add_vremia.as_view(), name='add_vremia_url'),
        path('detail_vremia/<int:pk>/', vremia_detail.as_view(), name='detail_vremia_url'),
        path('list_vremia/', vremia_list.as_view(), name='list_vremia_url'),
        path('update_vremia/<int:pk>', vremia_update.as_view(), name='update_vremia_url'),
        path('delete_vremia/<int:pk>', vremia_delete.as_view(), name='delete_vremia_url'),


    # случае при старте запускается функция  представления 'polet_1' из файла "views_polet"



]

