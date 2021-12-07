from datetime import datetime

from django.contrib.auth import get_user_model
from django.test import TestCase


from ustanovki.model.model_av_podrazdelen import Av_Podrazdelenie_Model
from ustanovki.views.views_av_podrazd import Add_Av_Podrazdelen

# создаем объект юзер
User = get_user_model()

# класс тестирования модели ав_подразделение

class Av_PodrazdTest(TestCase):
    # функция установки значений
    @classmethod
    def setUp(cls):
        Av_Podrazdelenie_Model.objects.create(
            av_podrazd='11_ОАО',
            nalizie_AT=True,
            nalizie_agob=True,
            mezregion=True,
            id_nomer=66,
            zaplanirovan_nalet=datetime.today(),
            resurs_izrashodovan=datetime.today(),
            zaplanirovano_toplivo=1500,
            razchod_topliva=1000)


    # def test_av_podrazd(self):
    #     av_podrazd=Av_Podrazdelenie_Model.objects.get(id=12)
    #     fild=av_podrazd._meta.get_field('av_podrazd').verbose_name
    #     self.assertEqual(fild,'av_podrazd')

        # av_podrazd