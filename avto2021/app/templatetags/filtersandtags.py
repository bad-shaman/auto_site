from django import template
from app.models.model_poezdka import ModelResursTOB
register = template.Library()

#
# @register.simple_tag(name='text_data', takes_context=True)
# def lst(sep, *args):
#     return ' %s (итого % s )' % (sep.join(args), len(args))

@register.inclusion_tag('utils.html')
def utils(*args):
        ss1=ModelResursTOB.objects.filter(zakazshik="РЖД")
        sss=ss1.get(zadaza_shastnaia='План_распределения')
        d=sss.zaplanirovano_toplivo

        dd=sss.izrashodovan_toplivo
        ddd = d - dd
        # dd1=int(ddd.izrashodovan_toplivo)
        print(dd,'***',ddd)
        dd1=int(dd)
        return {'items':ddd,'nalet':dd1}

# @register.inclusion_tag('utils.html')
# def utils(*args):
#         ss1=ModelResursTOB.objects.all()
#         sss=ss1.filter(zadaza_shastnaia='План_распределения')
#         iterash=[]
#         for plan in sss:
#                 vv={'items': plan.izrashodovan_toplivo, 'nalet': plan.zaplanirovano_toplivo}
#                 iterash.append(vv)
#         # print(dir(iterash))
#         nn=iter(iterash)
#         # print(dir(nn),"итератор")
#         # print(iterash)
#         # print(next(nn),"итератор!!!")
#         # print(next(nn))
#         sos=next(nn)
#         print(sos)
#         # sos=iterash
#         # print(sos)
#         return sos
        # for sss in iterash:
        #         print(sss)
        #         print("--------")
        #         dd=iter(sss)
        #         yield dd
        # for dd in iterash:
        #         yield
        # it=iter(iterash)
        # print(dir(iterash))
        # # print(next(iterash),"^^")
        #
        # return
        # iter_plan=iter(iterash)
        # print("BBBB",iter_plan.)
        # print("FF",iterash)
        # return iterash


# def utils(*args):
#     ss1=ModelResursTOB.objects.filter(zakazshik="РЖД")
#     sss=ss1.get(zadaza_shastnaia='План_распределения')
#
#     ddd=sss.zaplanirovano_toplivo
#     dd1=ddd.izrashodovan_toplivo
#     ddd='200'
#     dd1='100'
#     print(ddd,"***",dd1)
#     return {'it
# @register.inclusion_tag('utils1.html')
# def nalet(*args):
#     sss=PoezdkaModel.objects.get(id=121)
#     # ddd=sss.toplivo
#     dd1=sss.id
#     print("_____________________",dd1)
#     return {'nalet':dd1}