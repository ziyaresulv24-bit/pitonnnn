# tapsiriq a
# eded1=int(input("eded daxile edin: "))
# eded2=int(input("eded daxile edin: "))
# print(f"{eded1} + {eded2} = {eded1+eded2}")
# print(f"{eded1} x {eded2} = {eded1*eded2}")
# if eded1>eded2:
#     print(f"{eded1} > {eded2}")
# elif eded2>eded1:
#     print(f"{eded2} > {eded1}")
# elif eded1==eded2:
#     print(f"{eded1} == {eded2}")


# tapsiriq b
'''
proqramin adi: pi r2

proqramin meqsedi: proqram dairenin sahesini hesablamaq ucun hazirlanib

muellif: Ziya Rəsulov
'''

# # istifadeciden melumat almaq ucun 
# eded1=int(input("dairenin radiusunu daxile edin: "))

# #pi reqeminin yuvarlaqlasdirilmis hali
# pi=3.14

# #dustura esasen dairenin sahesi = pi*r**2 bu dustura esasen istifadeciye cvbi gostermek ucun
# print(f"dairenin sahesi: {pi*eded1**2}")

# # tapsiriq c
# eded1=input("eded daxil edin: ")
# print(eded1)
# print(type(eded1))

# eded1=float(eded1)
# print(type(eded1))
# print(eded1)
# if eded1 ==0:
#     print("0a bolme mumkun deyil")
# else:    
#     eded1=eded1/10
#     print(eded1)
#     print(type(eded1))

# eded1=int(eded1)
# print(type(eded1))
# print(eded1)


# tapsiriq d 
# ad="Ziya"
# sinif=11
# ballar=90,96,93
# sum(ballar)
# print(f"ad: {ad} \nsinif: {sinif} \nortalama: {sum(ballar)//len(ballar)}")


# # tapsiriq e 
# il=int(input("il daxil edin: "))

# if il%4==0 and il%100 !=0 or il%400==0:
#     print("bu uzun ildir")
# else:
#     print("bu il uzun deyil")

# # tapsiriq f 
# eded1=int(input("eded daxile edin: "))
# eded2=int(input("eded daxile edin: "))
# eded3=int(input("eded daxile edin: "))
# if eded1<0 or eded2<0 or eded3<0:
#     print("ededlerden biri menfi ededdir")
# if not eded1!=0:
#     print("birinci eded 0dir")
# if eded1 == eded2 and eded2 == eded3 and eded1==3:
#     print("ededlerden 3ude eynidir")
# else:
#     print("ededlerden eyni deyil")


#tapsiriq g
# for i in range(1,50):
#     if i %3==0 and i%5==0:
#         print(i)
# while True:
#     istifadeci=int(input("eded daxil edin: "))
#     if istifadeci<0:
#         print("xeta")
#     elif istifadeci>0:
#         next
#     elif istifadeci==0:
#         break

# tapsiriq h 
# import random
# randomus=[]
# for i in range(5):
#     randomus.append(random.randint(1,11))
# print(randomus)
# print(min(randomus))
# print(max(randomus))
# print(sum(randomus))
# random.shuffle(randomus)
# print(randomus)


# # tapsiriq i 
# qiymet=float(input("umimi qiymeti daxil edin: "))
# edv_faiz=float(input("edv faizini daxil edin: "))
# endrim=int(input("endrimi daxil edin: "))
# endrim=qiymet*endrim/100
# faiz=edv_faiz*qiymet/100
# print(f"edv ile birge son qiymet: {qiymet-faiz}")
# print(f"endrimli ve edv daxil qiymet: {qiymet-faiz-endrim}")
# print(f"toplam endrim: {endrim}")
# print(f"edv meblegi: {faiz}")
#umud edirem duz basa dusmusem 


#tapsiriq j
# bos=[]
# for i in range(5):
#     a=int(input("eded daxil edin: "))
#     bos.append(a)
# print(sum(bos))
# print(sum(bos)/len(bos))
# print(max(bos))
# print(min(bos))
# bos.reverse()
# print(bos)


# tapsiriq k
# next 


# # tapsiriq l 
# def kicik (x,y):
#     bos=[]
#     bos.append(x)
#     bos.append(y)
#     return min(bos)
# print(kicik(1,5))

# def endrimci(x):
#     if x<100:
#         return "endirim yoxdur "
#     else:
#         if x>=200:
#             c=x*20/100
#             return "endrimli qiymet: ",x-c 
#         elif x>=100:
#             c=x*20/100
#             return "endrimli qiymet: ", x-c
        
# print(endrimci(250))

# tapsiriq m 
# ededler=[]
# for i in range(6):
#     daxil_edilen_eded=int(input("ededi daxil edin: "))
#     ededler.append(daxil_edilen_eded)

# hedef=int(input("axtardigniz ededi daxil edin: "))
# j=0
# while True:  
#     if  ededler[j]==hedef and hedef in ededler:
#         print(f"axtardigniz ededin indexi: {j}-dir")
#         break

#     elif ededler[j]!=hedef:
        
#         if j==len(ededler)-1:
#             print("axtardigniz eded tapilmadi")
#             break
#         j+=1
#     else:
#         print("axtardigniz eded tapilmadi")

    
# tapsiriq n 
# l=list(range(1,101))
# lb=[]
# print(sum(l))
# for i in l:
#     if i % 7 ==0:
#         lb.append(i)
# print(lb)
# deyer=list(map(int,input("numune: 10,20 baslangic ve son ededi numuneye esasen yazzin:").split(",")))
# bas,son=deyer[0],deyer[1]
# lc=[]
# if bas%2 !=0:
#     s=bas+1
#     for j in range(s,son,2):
#         lc.append(j)
# else: 
#     for j in range(bas,son,2):
#         lc.append(j)
# lc.reverse()
# print(lc)
    

# tapsirig o 
liste = [
    [90,100,80],
    [100,100,90],
    [90,10,10],
    [100,100,100]
]
en_yuksek=[]
for i in liste:
    s=sum(i)/len(i)
    t=round(s,2)
    en_yuksek.append(s)
maxi=max(en_yuksek)
indexe=en_yuksek.index(maxi)
print("en yuksek ortalamaya sahib telebe:",indexe+1,"-ci dir")

# tapsiriqlar p 
# tapsiriqlar q 
