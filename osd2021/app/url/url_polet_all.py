
from django.urls import path
from app.views.views import AddPolet


from app.views.views import PoletDeleteView, PoletListView, PoletUpdateView, PoletDetail,PoletDetail2
from app.views.views import AddMarshrut, MarshrutUpdate ,MarshrutDetailVzlet, MarshrutDetailPosadka

from app.views.views import PoletListAdd
from app.views.views_tob_perevezeno import AddPoputno

from app.views.views_vremia import AddVremiaVzleta,  VzletUpdate, VzletDelete
from app.views.views_vremia import AddVremiaPosadki,PosadkaUpdate, PosadkaDelete

from app.views.views_zagruzka import MarshrutDetailZagruzka, MarshrutDetailVigruzka
from app.views.views_zagruzka import  AddZagruzka, ZagruzkaUpdate, ZagruzkaDelete
from app.views.views_zagruzka import AddVigruzka, VigruzkaUpdate, VigruzkaDelete



urlpatterns = [

    # НАЧАЛО ГЛАВНОГО БЛОКА ВВОДА ДАННЫХ /ПОЛЕТ/
    # переход на страницу ввода данных
    path('', AddPolet.as_view(), name='add_polet_url'),  # добавить запись
    # переход на страницу с списком введенных данных главной страницы и
    #элементами /редактирования данных, изменения данных, дополнительных сведений/
    path('list/', PoletListView.as_view(), name='list_polet_url'),  # вывести запись
    #переход на страницу для удаления данных
    path('delete_polet/<int:pk>', PoletDeleteView.as_view(), name='delete_polet_url'),  # удалить, по именнованному
    # переход на страницу редактирования
    path('update_polet/<int:pk>/', PoletUpdateView.as_view(), name='update_polet_url'),  # изменить
    # переход на страницу уточнений (изменений)данных где есть элементы
    # взлета    -   посадки -   загрузки    - вызгрузки - маршрут
    path('detail_polet/<int:pk>/', PoletDetail.as_view(), name='detail_polet_url'),  # уточнить


    # БЛОК ВВОДО СПИСКА ТОБ ПЕРЕВЕЗЕННЫХ
    path('add_poputno/', AddPoputno.as_view(), name='add_perevezeno_tob'),
    # КОНЕЦ БЛОКА СПИСКА ТОБ


    # НАЧАЛО БЛОКА !!МАРШРУТ!!
    # переход на страницу ввода данных
    path('add/', AddMarshrut.as_view(), name='add_marshrut_url'),
    # переход на страницу редактирования маршрута
    path('update_marshrut/<int:pk>', MarshrutUpdate.as_view(), name='update_marshrut_url'),
    # переход на страницу редактирования времени взлета
    path('detail_marshrut_vslet/<int:pk>/', MarshrutDetailVzlet.as_view(), name='detail_marshrut_vzlet_url'),
    # переход на страницу редактирования времени посадки
    path('detail_marshrut_posadka/<int:pk>/', MarshrutDetailPosadka.as_view(), name='detail_marshrut_posadka_url'),
    # переход на страницу редактирования времени загрузки
    path('detail_marshrut_zagruz/<int:pk>/', MarshrutDetailZagruzka.as_view(), name='detail_marshrut_vigruzka_url'),
    # переход на страницу редактирования времени выгрузки
    path('detail_marshrut_vigruzka/<int:pk>/', MarshrutDetailVigruzka.as_view(), name='detail_marshrut_zagruzka_url'),

    # КОНЕЦ БЛОКА !!МАРШРУТ!!
    # path('detail_marshrut_vigruzka/<int:pk>/', VigruzkaDetail.as_view(), name='detail_marshrut_vigruzka_url'),


    # НАЧАЛО БЛОКА !! ВРЕМЯ - ВЗЛЕТ!!
    # переход на страницу ввода данных
    path('vremia_vzlet/', AddVremiaVzleta.as_view(), name='add_vzlet_url'),
    # переход на страницу для изменений данных
    path('update_vzlet/<int:pk>', VzletUpdate.as_view(), name='update_vremia_vzleta_url'),
    # переход на страницу для удаления данных
    path('delete_vzlet/<int:pk>', VzletDelete.as_view(), name='delete_vremia_vzleta_url'),
    #КОНЕЦ !!БЛОКА ВЗЛЕТ!!


    # НАЧАЛО БЛОКА !!ВРЕМЯ - ПОСАДКА!!
    # переход на страницу ввода данных
    path('vremia_posadki/', AddVremiaPosadki.as_view(), name='add_posadka_url'),
    # переход на страницу для изменений данных
    path('update_posadki/<int:pk>', PosadkaUpdate.as_view(), name='update_vremia_posadki_url'),
    # переход на страницу для удаления данных
    path('delete_posadki/<int:pk>', PosadkaDelete.as_view(), name='delete_vremia_posadki_url'),
    # КОНЕЦ БЛОКА !!ПОСАДКА!!


    # НАЧАЛО БЛОКА ДЛЯ ВВОДА !!ДОПОЛНИТЕЛЬНЫХ ДАННЫХ!!
    # ВЫВОД СТРАНИЦЫ со списком полей для добавления сведение о загрузке/разгрузке
    path('list_2/', PoletListAdd.as_view(), name='detail_polet_add_url'),  # вывести запись
    # #переход на страницу ввода данных по загрузке/разгрузке
    path('detail_polet_2/<int:pk>/', PoletDetail2.as_view(), name='detail_polet_add_url'),  # именнованные
    # КОНЕЦ БЛОКА


    # НАЧАЛО БЛОКА !!ЗАГРУЗКА!!
    # переход на страницу ввода данных по загрузке
    path('add_marshrut_zagruz/<int:pk>/', AddZagruzka.as_view(), name='add_marshrut_zagruzka_url'),
    # переход на страницу для изменений данных по загрузке
    path('update_zagruzka/<int:pk>', ZagruzkaUpdate.as_view(), name='update_zagruzka_url'),
    # переход на страницу для удаления данных по загрузке
    path('delete_zagruzka/<int:pk>', ZagruzkaDelete.as_view(), name='delete_zagruzka_url'),
    # КОНЕЦ БЛОКА !!ЗАГРУЗКА!!

    # НАЧАЛО БЛОКА !!ВЫГРУЗКА!!
    # переход на окно ввода данных по выгрузке
    path('add_marshrut_vigruzka/<int:pk>/', AddVigruzka.as_view(), name='add_marshrut_vigruzka_url'),
    path('update_vigruzka/<int:pk>', VigruzkaUpdate.as_view(), name='update_vigruzka_url'),
    path('delete_vigruzka/<int:pk>', VigruzkaDelete.as_view(), name='delete_vigruzka_url'),

    # Конец Блока!! ВЫГРУЗКА

    # # Начало блока для работы с загрузкой в точках посадки
    # path('vigruzka/', AddVigruzka.as_view(), name='add_vigruzka_url'),
    # # path('detail_marshrut_vigruzka/<int:pk>/', VigruzkaDetail.as_view(), name='update_marshrut_vigruzka_url'),
    #
    #





    # # path('zagruzka/', AddZagruzka.as_view(), name='add_zagruzka_url'),

]
