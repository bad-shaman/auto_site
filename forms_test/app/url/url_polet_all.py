from django.contrib import admin
from django.urls import path, include
import django.conf.global_settings
import django.conf
# подключение вьхюх полета и маршрута
from app.views.views import AddPolet


from app.views.views import PoletDeleteView, PoletListView, PoletUpdateView, PoletDetail,PoletDetail2,PoletListView2

from app.views.views import AddMarshrut, MarshrutList, MarshrutDetail, MarshrutDelete, MarshrutUpdate
# MarshrutDetailVzlet

from app.views.views_vremia import AddVremiaVzleta, VzletaList, VzletDetail, VzletDelete, VzletUpdate

from app.views.views_vremia import AddVremiaPosadki, PosadkaUpdate, PosadkaDelete, PosadkaDetail

from app.views.views_zagruzka import AddZagruzka, ZagruzkaUpdate, ZagruzkaDelete, ZagruzkaDetail, ZagruzkaList

from app.views.views_zagruzka import AddVigruzka, VigruzkaUpdate, VigruzkakaDelete, VigruzkaList

from app.views.views import MarshrutListZagruzka
from app.views.views import MarshrutDetailPosadka

from app.views.views_zagruzka import ZagruzkaDetail, VigruzkaDetail

from app.views.views_poputno import AddPoputno


# подключение вью взлетаMarshrutDetailZagruzka,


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
    path('detail_marshrut_vslet/<int:pk>/', MarshrutDetail.as_view(), name='detail_marshrut_url'),
    path('update_marshrut/<int:pk>', MarshrutUpdate.as_view(), name='update_marshrut_url'),
    path('delete_marshrut/<int:pk>', MarshrutDelete.as_view(), name='delete_marshrut_url'),

    # path('detail_marshrut_vzlet/<int:pk>/', MarshrutDetailVzlet.as_view(), name='detail_marshrut_vzlet'),
    path('detail_marshrut_posadka/<int:pk>/', MarshrutDetailPosadka.as_view(), name='detail_marshrut_posadka'),

    # Конец блока

    path('list_marshrut_zagruz/', MarshrutListZagruzka.as_view(), name='list_marshrut_zagruzka'),

    path('detail_marshrut_zagruz/<int:pk>/', ZagruzkaDetail.as_view(), name='detail_marshrut_zagruzka'),
    path('detail_marshrut_vigruzka/<int:pk>/', VigruzkaDetail.as_view(), name='detail_marshrut_vigruzka'),

    # ОТРАБОТКА !!!

    path('list_2/', PoletListView2.as_view(), name='list_polet_url_2'),  # вывести запись
    path('detail_polet_2/<int:pk>/', PoletDetail2.as_view(), name='detail_polet_2'),  # именнованные


    path('detail_marshrut_zagruz_2/<int:pk>/', AddZagruzka.as_view(), name='detail_marshrut_zagruzka1'),
    path('detail_marshrut_vigruzka_2/<int:pk>/', AddVigruzka.as_view(), name='detail_marshrut_vigruzka1'),

    path('add_poputno/', AddPoputno.as_view(), name='add_poputno'),



    # def get_absolute_url_vzlet(self):
    #     return reverse('detail_marshrut_vzlet', kwargs={'pk': self.id})
    #
    #
    # def get_absolute_url_posadka(self):
    #     return reverse('detail_marshrut_posadka', kwargs={'pk': self.id})

    # 'detail_marshrut_zagruz/12110/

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
# if globals().DEBUG:
#      import debug_toolbar
#      urlpatterns=[
#          path('__debug__/', include(debug_toolbar.urls)),
#
#      ]+urlpatterns