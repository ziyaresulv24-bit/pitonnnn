#ai qapalidi asand olasa acacam ve acanda qeyd edecem
#sinifde etmediymiz ucun edirem yenede 


#tapsiriq 1
# for i in range(1,20):
#     print(i)


#tapsiriq 2
# for i in range(0,52,2):
#     print(i)
#alternativ
# for i in range(1,51):
#     if i%2==0:
#         print(i)


#tapsiriq 3
# tot=0
# for i in range(1,100,2):
#     tot+=i
# print(tot)


#tapsiriq 4
# number=int(input("eded daxil edin"))

# for i in range(1,11):
#     print(f"{number} * {i} = {number*i}")


# #tapsiriq 5
# passwd="1234"
# while True:
#     input1=input("sifreni daxil edin: ")
#     if passwd == input1:
#         print("giris ugurludur")
#         break
#     else:
#         print("parol yalnisdir yeniden cehd edin")


#tapasiriq 6

# eded_sayi= int(input("daxil edeceyniz ededlerin sayini qeyd edin: "))
# tot=0
# for i in range(eded_sayi):
#     eded=int(input("ededi daxil edin "))
#     tot+=eded
# print(f"ededlerin cemi: {tot}")


# #tapsiriq 7
# soz=input("sozu daxil edin: ").lower()
# sum=0
# for i in soz:
#     if i in "aeəıioöuü":
#         sum+=1
# print(sum)


#tapsiriq 8
# for i in range(1,6):
#     print(i*"*")


# #ev tapsirqi 1
# for i in range(10,0,-1):
#     print(i)
#     if i==1:
#         print("basladi!")


#ev tapsiriqi 2

# eded=int(input("muusbet ve tam eded daxil edin: "))
# tot=1
# if eded<=0:
#     print("0 ve ya 0-dan kicikdir.")
# else:
#     for i in range(eded):
#         tot*=i+1
# print(tot)
#qeribe bir sekilde cox vaxtim getdi 


# #ev tapsiriqi 3
# sayi=int(input("nece eded daxil edeceynizi qeyd edin:"))
# tot=0
# for i in range(sayi):
#     eded=int(input("eded daxil edin: "))
#     tot+=eded
#     print(tot)

# print(f"ortaqiymet: {tot//sayi}")


#ev tapsirigi 4
# liste=[]

# for i in range(5):
#     ededler=int(input("ededleri daxil edin: "))
#     liste.append(ededler)
# print(f"en kicik eded: {min(liste)}")
# print(f"en boyuk eded: {max(liste)}")


#ev tapsirigi 5
# cumle=list(input("cumle daxil edin: ").lower())
# simvol_sayi=0
# sait_sayi=0
# bosluq_sayi=0

# for i in cumle:
#     simvol_sayi+=1
#     if i in "aıoueəiöü":
#         sait_sayi+=1
#     elif i in " ":
#         bosluq_sayi+=1
# print(f"cumledeki simvollarin sayi: {simvol_sayi}")
# print(f"cumledeki saitlerin sayi: {sait_sayi}")
# print(f"cumledeki bosluqlarin sayi: {bosluq_sayi}")


# #ev tapsirigi 6
# psswd="1234"
# for i in range(3):
#     pasword=input("passwordu daxil edin: ")
#     if pasword ==psswd:
#         print("ugurlu emeliyyat")
#         break
#     elif i==2:
#         print("hesabiniz bloklandi")


#ev tapsirigi 7

# for i in range(1,101):
#     if i %3==0 and i%5==0:
#         print(i)   


# ev tapsirigi 8
# while True:
#     print("1. Salam ver\n2. Kvadrat hesabla\n3. Çıxış")
#     istifadeci=int(input("eded daxil edin: "))
#     if istifadeci==1:
#         print("salam")
#     elif  istifadeci==2:
#         eded=int(input("eded daxil edin: "))
#         print(f"{eded} ** 2 = {eded**2}")
#     elif  istifadeci==3:
#         break
#     elif not 1 or 2 or 3:
#         print("girdigniz eded yalnisdiz")
#bilirem else ilede ede bilerdim


# elave cetin tapsiriq
# eded=int(input("eded daxiledin: "))
# value=True
# for i in range(2,eded):

#     if eded % i == 0:
#         value=False
#         break
#     elif eded % i != 0:
#         value=True

# if value ==True:
#     print("bu eded sadedir")
# else:
#     print("bu eded sade eded deyil")