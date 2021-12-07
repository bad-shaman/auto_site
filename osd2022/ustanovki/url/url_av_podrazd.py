from django.urls import path

from ustanovki.views.views_av_podrazd import Av_Podrazd_ListView, Add_Av_Podrazdelen
from ustanovki.views.views_av_podrazd import Av_Podrazdelen_UpdateView, Av_Podrazdelen_DeleteView

from ustanovki.views.views_graf import Graph

from ustanovki.views.views_pandas import Panda_Data
urlpatterns = [


    # НАЧАЛО ГЛАВНОГО БЛОКА ВВОДА ДАННЫХ /ПОЕЗДКА/
    # элементами /редактирования данных, изменения данных, дополнительных сведений/
    path('list/', Av_Podrazd_ListView.as_view(), name='list_av_podrazd_url'),  # вывести запись
    path('add_av_podrazd/', Add_Av_Podrazdelen.as_view(), name='add_av_podrazd_url'),# добавить запись
    path('update_av_podrazd/<int:pk>/', Av_Podrazdelen_UpdateView.as_view(), name='update_avia_url'),  # изменить
    path('delete_poezdka/<int:pk>', Av_Podrazdelen_DeleteView.as_view(), name='delete_avia_url'),  # удалить, по именнованному
    # path('detail_av_podrazd/<int:pk>/', PoletDetail.as_view(), name='detail_avia_url'),  # уточнить

    # # КОНЕЦ БЛОКА

    path('graf/', Graph.as_view(), name='list_graf'),

    path('pandas/', Panda_Data.as_view(), name='pandas')
]