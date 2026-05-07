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
# tests
#_________________________________________________________________________________________
# tapsiriq 1
# def salam():
#     print("hello world")
# salam()
# salam()
# salam()


# tapsiriq 2
# def ad(ad):
#     print(f"salam {ad}")
# ad("ziya")
# ad("asim")
# ad("malik")


# tapsiriq 3
# def cem (x,b):
#     return x+b

# sum=cem(9,6)
# print(sum)


# tapsiriq 4
# def abc(x):
#     deger=True
#     x=str(x)
#     s=x.strip("-")
#     print(s)
# #aiden sorusdum ki removenin str ucun olan varianti varmi deye strip dedi orda aydinlandimm

# abc(-84)


# # tapsiriq 5
# def sahe (x,y):
#     return x*y
# saheci=sahe(3,2)
# print(saheci)

# tapsiriq 6
# def cut(x):
#     return x % 2==0
# y=cut(5)
# print(y) 
#hec yere baxmadim yoxladim alindi sjsjsjsjjsjssj

# # tapsiriq 7
# def farangeyt(x):
#     f=x*9/5+32
#     print(f"C: {x} == F: {f}")

# farangeyt(0)
# farangeyt(37)
# farangeyt(100)
# farangeyt(-40)

# tapsiriq 8
# def leni(x):
#     return len(x)

# y=leni("salamlar")
# print(y)

# tapsiriq 9
# def salamla(ad,lang="az"):
#     if lang=="az":
#         print("salam",ad)
#     elif lang=="en":
#         print("hello",ad)
#     elif lang=="ru":
#         print("privet",ad)
#     else:
#         print("parametrlerden biri yalnisdir")


# salamla("ziya","ru")


# tapsiriq 10
# def max_eded(liste):
#     boyuk=0
#     for i in liste:
#         if i>boyuk:
#             boyuk=i

#     return boyuk
# siyahi=list(range(1,10))
# s=max_eded(siyahi)
# print(s)


# orta tapsiriq 1
# def factorial(x):
    
#     if x ==0:
#         return 1
#     return x*factorial(x-1) 

# for i in range(8):
#     s=factorial(i)
#     print(f"{i}-nin factoriali = {s}")


# orta tapsiriq 2   
# s=input("sozu daxiledin: ").lower()
# ters=s[::-1]
# if s==ters:
#     print("bu palindromdur")
# else:
#     print("bu palindrom deyil")
#yuxardaki sadece sozler ucun isleyir
#asagidaki kod hamsi ucun isleyir hec yere baxmadim 

#bir bunu aiden tapdim ornek:      / A man a plan a canal Panama /
# s=input("sozu daxiledin: ").lower()
# duz=[]
# ters=[]
# for i in s:
#     if i ==" ":
#         continue
#     else:
#         duz.append(i)
# print(duz)
# ters= duz[::-1]
# print(ters)
# if ters ==duz:
#     print("bu soz palindromdur ")
# else:
#     print("bu palindrom deyil")

# def palindrom(x):
#     duz=[]
#     ters=[]
#     for i in x:
#         if i ==" ":
#             continue
#         else:
#             duz.append(i)
#     print(duz)
#     ters= duz[::-1]
#     print(ters)
#     if ters ==duz:
#         print("bu soz palindromdur ")
#     else:
#         print("bu palindrom deyil")

# palindrom("ada")


# orta tapsiriq 3
#gptden deger girmeyende niye error verir sorusdum dedi tupledi men tapa bilmedigim ucun hellini yazmadim
# def ortalama(*x):
#     if x==0:
#         return 0
#     return sum(x)/len(x)

# s=ortalama(1,2,46,123,123,21)
# print(s)

# # orta tapsiriq 4
# def fibo(x):
#     a,b=0,1
#     for _ in range(x):
#         a,b=b,a+b
#         print(a, end=" ")

# fibo(8)


# orta tapsiriq 5

# def tek_eded(x):
#     if x % 2 !=0:

#         return x 
# def boyuk(x):
#     return x>10

# def apply_filter(x,y):
#     for i in y:
#         if tek_eded(i) and boyuk(i):
#             print(i)
        

# ededler=list(range(1,20))
# apply_filter(boyuk,ededler)
    # valllllllllllllllllllaha ozum yazdimm tek tek deneme yanimaynan 

