from django.db.models.signals import post_save, pre_save,post_delete
from django.dispatch import receiver
from app.models.model_poezdka import ModelPoputno, ModelZagruzka, MarshrutModel


@receiver(post_save, sender=ModelZagruzka)
def add_data_zagruzka(sender, instance, created, **kwargs):
    if created:

        dd = MarshrutModel.objects.get(id=instance.marshrut_id)  # айди текущей тоски маршрута
        nn = dd.pezdka_id  # айлди главной записи
        jorg = ModelPoputno.objects.filter(pezdka_id=nn)
        for sort in jorg:
            if sort.poputno == instance.organ_bezopasnosti:
                try:
                    sort.kol_passazirov_zagruzeno += instance.kol_passazirov_zagruzeno
                    sort.kol_gruza_zagruzeno += instance.kol_gruza_zagruzeno
                    print("ПРОВЕРКА",ModelPoputno.objects.get(id=instance.id).kol_gruza_zagruzeno)
                except:
                    sort.kol_passazirov_zagruzeno = instance.kol_passazirov_zagruzeno
                    sort.kol_gruza_zagruzeno = instance.kol_gruza_zagruzeno

                sort.save()
@receiver(post_delete, sender=MarshrutModel)
def delete_data_zagruzka_organi(sender, instance, created, **kwargs):

    dd = MarshrutModel.objects.get(id=instance.marshrut_id)  # айди текущей тоски маршрута
    nn = dd.pezdka_id  # айлди главной записи
    jorg = ModelPoputno.objects.filter(pezdka_id=nn)
    for sort in jorg:
        if sort.poputno == instance.organ_bezopasnosti:
            try:
                sort.kol_passazirov_zagruzeno = 0
                sort.kol_gruza_zagruzeno = 0

            except:
                sort.kol_passazirov_zagruzeno = 0
                sort.kol_gruza_zagruzeno = 0
            sort.save()

# @receiver(pre_save, sender=ModelZagruzka)
# def update_zagruzka(sender, instance,  **kwargs):
#     dd = MarshrutModel.objects.get(id=instance.marshrut_id)
#     nn = dd.pezdka_id  # айлди главной записи                     print("проверка апдейта")
#     jorg = ModelPoputno.objects.filter(pezdka_id=nn)  # dd=MarshrutM
#     print(jorg)
#     for sort in jorg:
#         if sort.kol_passazirov_zagruzeno!=0:
#             print(instance.id,"список тоб",sort)
#             if sort.poputno == instance.organ_bezopasnosti:
#
#
#                zagruzka_do_zapisi=ModelZagruzka.objects.get(id=instance.id)
#                izmenenie_zagruzki=instance.kol_passazirov_zagruzeno-zagruzka_do_zapisi.kol_passazirov_zagruzeno
#                sort.kol_passazirov_zagruzeno+=izmenenie_zagruzki
#                # sort.kol_passazirov_zagruzeno=
#                print("@@@@@@@@", izmenenie_zagruzki)
#                sort.save()

    # nn=dd.pezdka
# pass_id #айлди главной записи
# jorg=ModelPo
# passputno.objects.filter(pezdka_id=nn)
# for sort in
# passjorg:
#     if sort.
#     passpoputno==instance.organ_bezopasnosti:

#         print(instance.kol_passazirov_zagruzeno, "изменено")
