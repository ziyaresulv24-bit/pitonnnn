#ai qapalidi asand olasa acacam ve acanda qeyd edecem
#sinifde etmediymiz ucun edirem yenede 

# #tapsiriq 1
# 
# cities=["sumqayit","seki","baki","gence","lenkaran"]
# print(cities)
# print(cities[0])
# print(cities[-1])
# print(len(cities))

#tapsiriq 2
# 
# for i in range(5):
#     name = input("Ad daxil edin: ")
# names = []
# for i in range(5):
#     names.append(name)
# print(names)


#tapsiriq 3

# numbers = [5, 10, 15, 20, 25]
# tot=0
# for i in numbers:
#     tot+=i
# s=sum(numbers)
# print(f"{tot} = {s}")


#tapsiriq 4

# numbers = [12, 7, 9, 20, 33, 40, 51]

# for i in numbers:
#     if i%2==0:
#         print(i)
#     else:
#         continue        


#tapsiriq 5
#daha cetin yol ile

# fruits = ["alma", "armud", "banan", "portağal"]
# hedef=input("meyvenin adini daxil edin: ")
# value=True
# for i in fruits:
#     if hedef ==i:
#         value=True
#         break
#     else:
#         value=False
# if value==True:
#     print("bu meyve siyahida var")
# else:
#     print("bu meyve siyahida yoxdu")


#tapsiriq 6
#burda forsuz edirem

# tasks = ["oxumaq", "yazmaq", "təkrar etmək", "idman"]
# hedef=input("silmek istediyniz tapsiriqi daxil edin: ").lower()
# if hedef in tasks:
#     tasks.remove(hedef)
#     print(f"new list: {tasks}")
# else:
#     print("bu tapsiriq siyahida neto")


#tapsiriq 7

# s=[]
# for i in range(5):
#     t=int(input("eded daxil edin: "))
#     s.append(t)
# print(s)
# print(f"bu siyahida en kicik eded {min(s)}-dir")
# print(f"bu siyahida en boyuk element {max(s)}-dir")
    

#tapsiriq 8

# s=[]
# for i in range(5):
#     t=int(input("eded daxil edin: "))
#     s.append(t)

# maxi= sorted(s)
# min= sorted(s, reverse= True)
# print(f"artan sira ile: {maxi}")
# print(f"azalan sira ile {min}")

#___________________________________________________________________________________________________________

# ev tapsiriqi 1
# num=[]
# value=int(input("daxil etmek istediyniz adlarin sayini qeyd edin:"))
# for _ in range(value):
#     names=input("adlari tek-tek daxil edin: ").capitalize()
#     num.append(names)
# print("daxil edilen adlar: ")
# for i in range(len(num)):
#     print(f"{i+1}.{num[i]}")


# ev tapsiriqi 2

# numbers=[]
# say=int(input("nece eded daxil edeceynizin sayini qeyd edin: "))
# if say==0 or say<0 :
#     print("Say duzgun deyil")
# else:
#     for _ in range(say):
#         ededler=int(input("ededleri tek-tek daxil edin: "))
#         numbers.append(ededler)
    
#     print(f"\n\n\n\nbutun qiymetler: {numbers} \nqiymetlerin cemi: {sum(numbers)} \norta qiymet: {(sum(numbers))//len(numbers)} \nen yuksek qiymet:{max(numbers)} \nen kicik qiymet: {min(numbers)}")
#biraz kirli gorunurdu ona gore bosluglar qoydum


# ev tapsiriqi 3

# colors = ["red", "blue", "red", "green", "blue", "red","purple"]
# for i in colors:
#     s= colors.count(i)
#     if s>1:
#         t=colors.index(i)
#         print(f"{i} sayi: {s}")
#     elif s==1: 
#         just=[]
#         just.append(i)
#     else:
#         continue

# print(f"siyahida sadece 1 eded olan rengler: {i}")

#bele daha mentiqlidi


# ev tapsiriqi 4
# siyahi=[]
# while True:
#     giris=int(input("\n\netmek istediyniz addima uygun olaraq eded secin: \n1 seçilsə, istifadəçidən element al və siyahıya əlavə et.\n2 seçilsə, siyahıdakı elementləri göstər.\n3 seçilsə, istifadəçidən silmək istədiyi elementi al və sil.\n4 seçilsə, siyahını təmizlə\n5 seçilsə, proqram bitsin.\nyuxardakilara esasen eded daxil edin: "))
#     #utanmadim hamsini tek tek copy paste etdim
#     #axot olmadi sozleri duzeltmeye
#     if giris ==1:
#         element=input("siyahiya elave etmek istediyniz elementi qeyd edin: ").lower()
#         siyahi.append(element)
#     elif giris ==2:
#         print(siyahi)
#     elif giris==3:
#         silmek=input(f"siyahi:{siyahi}\nhal hazirda olan siyahidan silmek istediyniz elementin adini daxil edin: ").lower()
#         if silmek in siyahi:
#             siyahi.remove(silmek)
#         else:
#             print("siyahida qeyd olunan element yoxdur")
#         #coxx maragli ve asand koddu
#     elif giris==4:
#         onay=input("siyahininn tamamini silmek istediynisi testiqleyin y/n ile: ").lower()
#         if onay=="y":
#             siyahi.clear()
#             print("artiq siyahi temizdir.")
#         elif onay=="n":
#             print("siyahi olduqu kimi qaldi")
#         else:
#             print("yalnis herf daxil etdiniz")
#     elif giris==5:
#         print("program bittdi")
#         break
#     else:
#         print("yalnis secim etmisiniz")


# ev tapsiriqi 5

# saitler=["a", "e", "ə", "ı", "i", "o", "ö", "u", "ü"]
# soz=input("cumle ve ya soz daxil edin: ").split()
# bos_samitler=[]
# bos_saitler=[]
# for i in soz:
#     if i in saitler:
#         bos_saitler.append(i)
#     else:
#         bos_samitler.append(i)
# print(f"saitler: {bos_saitler}")
# print(f"samitler: {bos_samitler}")
#yuxardaki kodda reqem girilse samit olaraq alqilayacaq duzeltmek ucun yeni elif elave edib or ile etmek olar.


# ev tapsiriqi 6
# liste=[]
# for i in range(5):
#     inp=input("sozleri tek-tek daxil edin: ")
#     liste.append(inp)
# print(liste[::-1])
# liste.reverse()
# print(liste)


#ev tapsiriqi 7

# list1 = [1, 2, 3, 4, 5]
# list2 = [4, 5, 6, 7, 8]

# for i in list1:
#     if i in list2:
#         print(i)
#     else:
#         continue


# ev tapsiriqi 8
# musbet=[]
# menfi=[]
# sifir=[]
# for _ in range (10):
#     daxil_edilen_eded=int(input("ededleri tek tek daxile din: "))
#     s=daxil_edilen_eded
#     if s>0:
#         musbet.append(s)
#     elif s==0:
#         sifir.append(s)
#     else:
#         menfi.append(s)
# print(f"musbet ededler: {musbet}")
# print(f"menfi ededler: {menfi}")
# print(f"sifirlarin sayi: {sifir}")


# ev tapsiriqi 9
# days = ("Bazar ertəsi", "Çərşənbə axşamı", "Çərşənbə", "Cümə axşamı", "Cümə","Şənbə", "Bazar")

# day=int(input("heftenin gununu yazin: "))
# if day<=0 or day>7:
#     print("yalnis gun nomresi daxil edildi")
# else:
#     print(days[day-1])


# ev tapsiriqi 9




# ev tapsiriqi 10
#cavbi yazilib buna gore birde men tekrardan yazmiram 





#elave cetin tapsiriq
#maragliya oxsayir

# same=[]
# not_same=[]
# for i in range(10):
#     number=int(input("eded daxil edin: "))
#     if number not in not_same:
#         not_same.append(number)
#     elif number in not_same:
#         not_same.remove(number)

# print(not_same)