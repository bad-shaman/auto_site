from django.db.models.signals import post_save, post_delete, pre_delete, pre_save
from django.dispatch import receiver
from app.models.model_poezdka import ModelPoputno, ModelZagruzka, MarshrutModel, PoezdkaModel

from app.models.model_poezdka import ModelResursTOB

# РАБОЧИЙ ПРИМЕР
# функция обработчик сигнала(приемник)
# def post_save_fun(sender, instance, **kwargs):
#     # only update instance
#     # instance.kol_gruza_zagruzeno
#     print("CИГНАЛ", instance.kol_gruza_zagruzeno)
# # sender=ModelZagruzka - отправитель сигнала
#
# # далее соединяем отравителя сигнала и обработчик
# post_save.connect(post_save_fun, sender=ModelZagruzka)
#КОНЕЦ ПРИМЕРА

@receiver(post_save, sender=ModelZagruzka)

# при создании загрузки все данные ссумируються и записываються
# в таблицу ModelPoputno, уже после записи данных.
def post_save_fun(sender, instance,created, **kwargs):
    # если запись создаеться то выполняется условие
    if created:
        # введеные(записанные, данные поля) храняться в переменной /instanc/
        dd=MarshrutModel.objects.get(id=instance.marshrut_id) # айди текущей точки маршрута
        nn=dd.pezdka_id #айлди главной записи

        jorg=ModelPoputno.objects.filter(pezdka_id=nn) # кверисет текущего списка перевезенных ТОБ
        for sort in jorg:
            if sort.poputno == instance.organ_bezopasnosti:
                sort.kol_gruza_zagruzeno+= instance.kol_gruza_zagruzeno
                sort.kol_passazirov_zagruzeno+= instance.kol_passazirov_zagruzeno
                sort.save()

        # for sort in jorg:
        #     # проходим по списку и если название ТОБ из /ModelPoputno/соответствует
        #     # названию ТОБ введенного то введенное значение приплюсовываем к имеющемуся
        #     if sort.poputno==instance.organ_bezopasnosti:
        #         # try:
                #
                #     sort.kol_passazirov_zagruzeno+=instance.kol_passazirov_zagruzeno
                #     sort.kol_gruza_zagruzeno+=instance.kol_gruza_zagruzeno
                # except:
                #     sort.kol_passazirov_zagruzeno = instance.kol_passazirov_zagruzeno
                #     sort.kol_gruza_zagruzeno = instance.kol_gruza_zagruzeno
                #
                # sort.save()# ВАжно записывет значение в БД


@receiver(pre_save,sender=ModelZagruzka)
def pre_save1(sender,instance,**kwargs):
    # if not instance.id:
    #     pass
    # else:
    # print(instance, "!!!!! изменений")
    try:        #
            # print(instance, "внесение изменений",instance.id, ModelZagruzka.objects.get(id=instance.id))
            guz_imenenie=instance.kol_gruza_zagruzeno-ModelZagruzka.objects.get(id=instance.id).kol_gruza_zagruzeno
            passagi_izmenenie=instance.kol_passazirov_zagruzeno-ModelZagruzka.objects.get(id=instance.id).kol_passazirov_zagruzeno
            # print(guz_imenenie,"приращение",passagi_izmenenie)
            # print("Изменение")
            dd = MarshrutModel.objects.get(id=instance.marshrut_id)  # айди текущей точки маршрута
            nn = dd.pezdka_id  # айлди главной записи
            jorg = ModelPoputno.objects.filter(pezdka_id=nn)
            for sort in jorg:
                if sort.poputno == instance.organ_bezopasnosti:
                    sort.kol_gruza_zagruzeno+=guz_imenenie
                    sort.kol_passazirov_zagruzeno+=passagi_izmenenie
                    sort.save()
    except:
        pass

# сигнал добавления сведений в таблицу ресурса информации о налете и топливе при создании зписи
@receiver(post_save, sender=PoezdkaModel)

def post_save_fun2(sender, instance, created, **kwargs):
        # если запись создаеться то выполняется условие
    if created:
        dd = ModelResursTOB.objects.filter(zakazshik=instance.zakazshik_gl)  # айди текущей точки маршрута
        sd=dd.get(zadaza_shastnaia=instance.zadaza_shastnaia)
        sd.resurs_izrashodovan += instance.obshi_nalet
        sd.izrashodovan_toplivo += instance.toplivo
        sd.save()

# сигнал при изменении значений поле ресурса и топлива главной записи вносит
# изменение в таблицу установочных даннных по ресурсу ModelResursTO
@receiver(pre_save, sender=PoezdkaModel)
# функция вызывается перед записью
def pre_save_resurs(sender, instance, **kwargs):
    # instanc - это запись которая введена но еще не сохранена
    # print(instance, "!!!!! изменений")
    try:  #
        # при изменении записи запись айди незаписанной перемееной  /instance/ равняется
        # айди записанной, поеэтоу находим изменение (или приращение) данных
        # ресурса и топлива
        resurs_imenenie = instance.obshi_nalet - PoezdkaModel.objects.get(
                    id=instance.id).obshi_nalet
        toplivo_izmenenie = instance.toplivo - PoezdkaModel.objects.get(
                    id=instance.id).toplivo
        # находи данные по ресурсу заказчика в данном случае будет кверисет потому
        # что в базе для одного заказчика
        dd = ModelResursTOB.objects.filter(zakazshik=instance.zakazshik_gl)  # айди текущей точки маршрута
        sd = dd.get(zadaza_shastnaia=instance.zadaza_shastnaia)
        sd.resurs_izrashodovan +=resurs_imenenie
        sd.izrashodovan_toplivo +=toplivo_izmenenie
                # print(guz_imenenie,"приращение",passagi_izmenenie)
                # print("Изменение")
        sd.save()
    except:
        pass

