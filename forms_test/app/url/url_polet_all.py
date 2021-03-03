from django.contrib import admin
from django.urls import path, include

# подключение вьхюх полета и маршрута
from app.views.views import AddPolet, PoletListView

from app.views.views import PoletDeleteView, PoletListView, PoletUpdateView, PoletDetail
from app.views.views import AddMarshrut, MarshrutList, MarshrutDetail, MarshrutDelete, MarshrutUpdate
from app.views.views_vremia import AddVremiaVzleta, VzletaList, VzletDetail, VzletDelete, VzletUpdate

from app.views.views_vremia import AddVremiaPosadki, PosadkaUpdate, PosadkaDelete

from app.views.views_zagruzka import AddZagruzka, ZagruzkaUpdate, ZagruzkaDelete, ZagruzkaDetail, ZagruzkaList

from app.views.views_zagruzka import AddVigruzka, VigruzkaUpdate,VigruzkakaDelete, VigruzkaDetail, VigruzkaList

# подключение вью взлета


urlpatterns = [

    # Начало блока url для работы с таблицей /Polet_perevozka_mode/

    path('', AddPolet.as_view(), name='add_polet'),  # добавить запись
    path('list/', PoletListView.as_view(), name='list_poezdka_url'),  # вывести запись
    path('delete_polet/<int:pk>', PoletDeleteView.as_view(), name='delete_polet'),  # удалить, именнованные
    # тоже имя и в модели бд параметры связанные по бд /'delete_polet'/ из бд
    path('update_polet/<int:pk>/', PoletUpdateView.as_view(), name='update_polet'),  # изменитьименнованные
    # тоже имя и в модели бд
    path('detail_polet/<int:pk>/', PoletDetail.as_view(), name='detail_polet'),  # именнованные
    # тоже имя и в модели бд
    # конец блока

    # Начало блока для работы с таблицей маршрутов
    path('add/', AddMarshrut.as_view(), name='add_marshrut'),
    path('list_marshrut/', MarshrutList.as_view(), name='list_marshrut_url'),
    path('detail_marshrut/<int:pk>/', MarshrutDetail.as_view(), name='detail_marshrut_url'),
    path('update_marshrut/<int:pk>', MarshrutUpdate.as_view(), name='update_marshrut_url'),
    path('delete_marshrut/<int:pk>', MarshrutDelete.as_view(), name='delete_marshrut_url'),
    # Конец блока

    # Начало блока для работы с временем взлета
    path('vremia_vzlet/', AddVremiaVzleta.as_view(), name='add_vzlet_url'),
    path('vremia_vzlet_list/', VzletaList.as_view(), name='list_vzlet_url'),
    path('detail_vzlet/<int:pk>/', VzletDetail.as_view(), name='detail_vremia_vzleta'),
    path('update_vzlet/<int:pk>', VzletUpdate.as_view(), name='update_vremia_vzleta'),
    path('delete_vzlet/<int:pk>', VzletDelete.as_view(), name='delete_vremia_vzleta'),

    # Начало блока для работы с временем посадки
    path('vremia_posadki/', AddVremiaPosadki.as_view(), name='add_posadka_url'),
    path('update_posadki/<int:pk>', PosadkaUpdate.as_view(), name='update_vremia_posadki'),
    path('delete_posadki/<int:pk>', PosadkaDelete.as_view(), name='delete_vremia_posadki'),

    # Начало блока для работы с загрузкой в точках посадки
    path('zagruzka/', AddZagruzka.as_view(), name='add_zagruzka_url'),
    path('update_zagruzka/<int:pk>', ZagruzkaUpdate.as_view(), name='update_zagruzka'),
    path('delete_zagruzka/<int:pk>', ZagruzkaDelete.as_view(), name='delete_zagruzka'),

    # Начало блока для работы с загрузкой в точках посадки
    path('vigruzka/', AddVigruzka.as_view(), name='add_vigruzka_url'),
    path('update_vigruzka/<int:pk>', VigruzkaUpdate.as_view(), name='update_vigruzka'),
    path('delete_vigruzka/<int:pk>', VigruzkakaDelete.as_view(), name='delete_vigruzka'),

]
