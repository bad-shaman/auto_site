import datetime
from django.db import models
from django.shortcuts import reverse  # модуль реверс , по условному имени возвращает url адрес


from ustanovki.data.id_funkzia import gen_id
from ustanovki.data.organ_nomer import spisok_av_podraz


# cписок всех авиационых подразделений и их общих характеристик
class Av_Podrazdelenie_Model(models.Model):
    av_podrazd = models.CharField(max_length=160,
                                  verbose_name="Ав. подразделение",
                                  choices=spisok_av_podraz,unique=True)
    nalizie_AT = models.BooleanField(verbose_name='Статус наличия АТ')
    nalizie_agob = models.BooleanField(verbose_name="Наличие АГОБ")
    mezregion = models.BooleanField(verbose_name="Выполнение межрегиона")
    id_nomer = models.IntegerField(verbose_name="Уникальный номер",unique=True)
    zaplanirovan_nalet = models.DurationField(verbose_name="Запланированный ресурc по плану распред."
                                                           "в мин")
    resurs_izrashodovan = models.DurationField(verbose_name="израсходован ресурс по плану распред."
                                                            "ресурc в мин",
                                               null=True, blank=True)

    zaplanirovano_toplivo = models.FloatField(verbose_name="Запланированный топливо по плану распред."
                                                           "в тоннах", default=12)
    razchod_topliva = models.IntegerField(verbose_name="Расход текущий топлива по плану распред."
                                                       "в кг",
                                          null=True, blank=True)

    # inerval_vremeni=models.DateTimeField(input_formats=['%I:%M %p'])

    # выполняем дополнительное дейссвтие перед сохранением так же можно и
    # перед удалением /def delete(self, using=None, keep_parents=False):/

    def save(self, *args, **kwargs):  # ALL the signature

        if not self.id:
            self.id = gen_id(self.id_nomer, Av_Podrazdelenie_Model)
        super().save(*args, **kwargs)
        # print((self.zaplanirovan_nalet-self.resurs_izrashodovan),"*******************")
    # БЛОК ФУНКЦИЙ для формирования текущего адреса добавляя
    # к именованому обработчику ('detail_avia_url') из url файла
    # значение текущего айди
    def get_detail_avia_url(self):
        return reverse('detail_avia_url', kwargs={'pk': self.id})

    # функкция для отображения удаления в шаблоне 'polet_list.html' для этой модели
    def get_delete_avia_url(self):
        return reverse('delete_avia_url', kwargs={'pk': self.id})

    def get_update_avia_url(self):
        return reverse('update_avia_url', kwargs={'pk': self.id})

    # КОНЕЦ БЛОКА

    def __str__(self):
        return 'Ав. подразделение - {0}, Айди - {1}'.format(self.av_podrazd, self.id_nomer)

    class Meta:
        # параметр для изменения параметров  базы
        # данных
        # managed = True

        db_table = 'Cвдения об авиа'
        # отображение в названиe внутри в таблице админки
        verbose_name = 'Статус авиа'
        # отображение названия таблицы админки на главной сранице
        verbose_name_plural = 'СВЕДЕНИЯ о ав. подр.'

        # определяет по каким полям будет осуществляться сортировка
        ordering = ['id']
        unique_together = ('av_podrazd','id_nomer',)

        # unique_together=()
