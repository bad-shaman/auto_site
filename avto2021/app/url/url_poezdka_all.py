
from django.urls import path
from app.views.views import AddPoezdka, PoezdkaDeleteView, PoezdkaListView, PoezdkaUpdateView

from app.views.views_avteshnik import AddAvTechnika, AvTehnikUpdateView, \
    AvTehnikListView, AvTehnikDeleteView

from app.views.views_avteshnik import AddKVS, KVSUpdateView, KVSListView, KVSDeleteView
from app.views.views_avteshnik import AddResurs,ResurskUpdateView,ResursListView, ResursDeleteView

from app.views.views_tob_perevezeno import AddPoputno
from app.views.views import AddMarshrut, MarshrutDetailPosadka, MarshrutDetailVzlet

from app.views.views_vremia import AddVremiaVzleta,  VzletUpdate, VzletDelete
from app.views.views_vremia import AddVremiaPosadki,PosadkaUpdate, PosadkaDelete


from app.views.views import PoletDetail
from app.views.views import MarshrutUpdate

#обрабоччик вывода окна ввода дополнительных сведений о поездке
from app.views.views import PoletListAdd,PoletDetail2

from app.views.views_zagruzka import  AddZagruzka, ZagruzkaUpdate, ZagruzkaDelete,MarshrutDetailZagruzka
from app.views.views_zagruzka import AddVigruzka, VigruzkaUpdate, VigruzkaDelete, MarshrutDetailVigruzka

# отображение стартовой страницы
from  app.views.views_start import start

from app.views.views_avteshnik import ResursListViewSvodniPlan

urlpatterns = [


    # НАЧАЛО ГЛАВНОГО БЛОКА ВВОДА ДАННЫХ /ПОЕЗДКА/
    # элементами /редактирования данных, изменения данных, дополнительных сведений/
    path('', start, name='star'),
    path('list/', PoezdkaListView.as_view(), name='list_poezdka_url'),  # вывести запись
    # переход на страницу ввода данных
    path('add_poezdka_glavnoe/', AddPoezdka.as_view(), name='add_poezdka_url'),  # добавить запись
    # переход на страницу с списком введенных данных главной страницы и
    #переход на страницу для удаления данных
    path('delete_poezdka/<int:pk>', PoezdkaDeleteView.as_view(), name='delete_poezdka_url'),  # удалить, по именнованному
    # переход на страницу редактирования
    path('update_poezdka/<int:pk>/', PoezdkaUpdateView.as_view(), name='update_poezdka_url'),  # изменить
    path('detail_poezdka/<int:pk>/', PoletDetail.as_view(), name='detail_poezdka_url'),  # уточнить
    # КОНЕЦ БЛОКА

    # БЛОК ДЛЯ РАБОТЫ С АВ. ТЕХНИКОВ
    # элементами /редактирования данных, изменения данных, дополнительных сведений/
    path('list_av_teshika/', AvTehnikListView.as_view(), name='list_av_teshik_url'),  # вывести запись
    path('add_av_teshika/', AddAvTechnika.as_view(), name='add_av_teshika_url_url'),  # добавить запись
    path('delete_av_teshika/<int:pk>', AvTehnikDeleteView.as_view(), name='delete_av_teshik_url'),
    # удалить, по именнованному
    # переход на страницу редактирования
    path('update_av_teshika/<int:pk>/', AvTehnikUpdateView.as_view(), name='update_avtechnik_url'),  # изменить
    #КОНЕЦ БЛОКА

    # БЛОК ДЛЯ РАБОТЫ С ДАННЫМИ ВОДИТЕЛЕЙ
    # элементами /редактирования данных, изменения данных, дополнительных сведений/
    path('list_kvs/',KVSListView.as_view(), name='list_kvs_url'),  # вывести запись
    # переход на страницу для удаления данных
    path('add_kvs/', AddKVS.as_view(), name='add_kvs_url'),  # добавить запись
    path('delete_kvs/<int:pk>', KVSDeleteView.as_view(), name='delete_kvs_url'),
    # удалить, по именнованному
    # переход на страницу редактирования
    path('update_kvs/<int:pk>/', KVSUpdateView.as_view(), name='update_kvs_url'),  # изменить
    # переход на страницу уточнений (изменений)данных где есть элементы
    # КОНЕЦ БЛОКА

    # БЛОК ВВОДО СПИСКА ТОБ ПЕРЕВЕЗЕННЫХ
    path('add_poputno/', AddPoputno.as_view(), name='add_perevezeno_tob'),
    # КОНЕЦ БЛОКА СПИСКА ТОБ

    # НАЧАЛО БЛОКА !!МАРШРУТ!!
    # переход на страницу ввода данных
    path('add/', AddMarshrut.as_view(), name='add_marshrut_url'),
    path('update_marshrut/<int:pk>', MarshrutUpdate.as_view(), name='update_marshrut_url'),
    # переход на страницу редактирования времени взлета
    # переход на страницу редактирования времени взлета
    path('detail_marshrut_vslet/<int:pk>/', MarshrutDetailVzlet.as_view(), name='detail_marshrut_vzlet_url'),
    # переход на страницу редактирования времени посадки
    path('detail_marshrut_posadka/<int:pk>/', MarshrutDetailPosadka.as_view(), name='detail_marshrut_posadka_url'),
    # переход на страницу редактирования времени загрузки
    path('detail_marshrut_zagruz/<int:pk>/', MarshrutDetailZagruzka.as_view(), name='detail_marshrut_vigruzka_url'),
    # переход на страницу редактирования времени выгрузки
    path('detail_marshrut_vigruzka/<int:pk>/', MarshrutDetailVigruzka.as_view(), name='detail_marshrut_zagruzka_url'),

    # НАЧАЛО БЛОКА !! ВРЕМЯ - ВЗЛЕТ!!
    # переход на страницу ввода данных
    path('vremia_vzlet/', AddVremiaVzleta.as_view(), name='add_vzlet_url'),
    # переход на страницу для изменений данных
    path('update_vzlet/<int:pk>', VzletUpdate.as_view(), name='update_vremia_vzleta_url'),
    # переход на страницу для удаления данных
    path('delete_vzlet/<int:pk>', VzletDelete.as_view(), name='delete_vremia_vzleta_url'),
    # КОНЕЦ !!БЛОКА ВЗЛЕТ!!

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

    # БЛОК ДЛЯ РАБОТЫ С АВ. РЕСУРСОМ
    # элементами /редактирования данных, изменения данных, дополнительных сведений/
    path('list_resurs/', ResursListView.as_view(), name='list_resurs_url'),  # вывести запись
    path('add_resurs/', AddResurs.as_view(), name='add_resurs_url'),  # добавить запись
    path('delete_resurs/<int:pk>', ResursDeleteView.as_view(), name='delete_resurs_url'),
    # удалить, по именнованному
    # переход на страницу редактирования
    path('update_resurs/<int:pk>/', ResurskUpdateView.as_view(), name='update_resurs_url'),  # изменить
    # КОНЕЦ БЛОКА

# БЛОК ДЛЯ ВЫВОДА ГРАФИКОВ
    path('list_grafik/', ResursListViewSvodniPlan.as_view(), name='list_gragik_url'),  # вывести запись
# КОНЕЦ БЛОКА
]

