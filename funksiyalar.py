# def profil(ad, yaş, şəhər):
#     print(f"{ad} | {yaş} yaş | {şəhər}")
# profil("ziya",45,"baku")


# def universal(*args, **kwargs):
#     print("args:", args)
#     print("kwargs:", kwargs)
#     print(type(kwargs))
#     print(type(args))
# universal(1, 2, 3, ad="Python", version=3)

# def faiz_hesabla(əsas, faiz, il):
    
#     """
#     Sadə faiz hesablar.
 
#     Parametrlər:
#         əsas  (float): İlkin məbləğ (AZN)
#         faiz  (float): İllik faiz dərəcəsi (%)
#         il    (int)  : Müddət (il)
 
#     Qaytarır:
#         float: Hesablanmış faiz məbləği
#     """
#     return əsas * faiz / 100 * il
 
# # Docstringe müraciət:
# print(faiz_hesabla.__doc__)
# print(faiz_hesabla(1000, 12, 3))   # 360.0


# def cem_rekursiv(n):
#     if n == 0: return 0
#     return n + cem_rekursiv(n - 1)

# ededler=list(range(20))
# cytler = list(map(lambda x: x**2, ededler))
# print(cytler)

# tapsiriq 4
def abc(x):
    deger=True
    x=str(x)
    s=x.strip("-")
    print(s)
#aiden sorusdum ki removenin str ucun olan varianti varmi deye strip dedi orda aydinlandimm

abc(-84)