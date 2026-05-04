# bu pdf suallari daha maraglidi bua gore ai-i baglayiram amma yenede elediymiz movzulardir

#tapsiriq 1
# yas=int(input("yasinizi daxil edin: "))
# netice= "giris ugurludur " if yas>=18 else "giris ugursuzdur"
# print(netice)
#tek setrli if-e oyresmek ucun bele yaziram 


#tapsiriq 2
#biraz daha cetin olsun deye 0 olanda bu eded 0dir yazsin edecem 
# num=int(input("eded daxil edin: "))
# netice= "eded 0-dir" if num==0 else("eded cutdur" if num%2==0 else "eded tekdir")
# print(netice)

#tapsiriq 3
# #yene tek setir if ile etmek isteyirem 
# num=int(input("eded daxil edin: "))
# netice="eded " if num==0 else("ededi musbet" if num>0 else "ededi menfi")
# print(f"{num} {netice}dir")
#istedim 0 qesey gorunsun ede bilmedim =(

# #tapsiriq 4
# ballar = int(input("balları daxil edin: "))
# if ballar>100 or ballar<0:
#     print("yalnis bal daxil edildi")
# else:
#     if 49>=ballar>=0:
#         print(f"{ballar} bal ile kesilmisiniz")
#     elif 69>= ballar >= 50:
#         print(f"{ballar} bal kafidir")
#     elif 89>= ballar >=70:
#         print(f"{ballar} bal yaxsi neticedir")
#     elif 100>= ballar>=90:
#         print(f"{ballar} bal eladir")

#bu tapsiriqlar cox asandir
#tapsiriq 5
# pssw=input("password daxil edin: ")
#a="1234"
# if  pssw ==a:
#     print("ugurlu emeliyyat")

#burdan yuxarida olanlar sinifde etmeli olduglarimiz idi amma etmediyymiz ucun men etdim


#ev tapsiriq 1
# ad=input("istifadecinin adini daxil edin: ")
# pssw=input("password daxil edin: ")
# if ad =="admin" and pssw =="1234":
#     print("ugurlu emeliyyat")
# else:
#     if ad !="admin" and pssw !="1234":
#         print("verilen melumatlarin her ikiside sehfdir")
#     elif ad !="admin":
#         print("istifadeci adi yalnisdir")
#     else:
#         print("password sehfdi")

#ev tapsiriq 2
# price=float(input("mehsulun qiymetini daxil edin: "))
# end_a=20
# end_b=5
# current_end=0
# if price>= 100:
#     tot=(price*end_a)//100
#     current_end=end_a
#     print(f"esas qiymet: {price} \nendirim faizi: {current_end} \nendirim meblegi: {tot}% \nyekun qiymet: {price-tot}")
# else:
#     if price==0:
#         print("free mehsul ola bilmez")
#     else:
#         tot=(price*end_b)//100
#         current_end=end_b

#         print(f"esas qiymet: {price} \nendirim faizi: {current_end} \nendirim meblegi: {tot}% \nyekun qiymet: {price-tot}")

#ev tapsiriq 4 
#bu tapsiriqi match/case ile etmisik amma indi if ile yazacam 
# day=int(input("heftenin gununu yazin: "))
# if day<=0 or day>7:
#     print("yalnis gun nomresi daxil edildi")
# else:
#     if day==1:
#         print("bazar ertesi")
#     elif day==2:
#         print("cersenbe axsami")
#     elif day==3:
#         print("cersenbe")
#     elif day==4:
#         print("cume axsami")
#     elif day==5:
#         print("cume")
#     elif day==6:
#         print("senbe")
#     elif day==7:
#         print("bazar")

#ev tapsiriq 5
# weight=float(input("numune: 78 numuneye esasen cekinizi daxil edin: "))
# height=float(input("numune: 1.78 numuneye esasen boyunuzu daxil edin: "))
# bmi=weight / (height ** 2)
# yazi=""
# if bmi >=30:
#     yazi="piylenme"
# elif bmi>=25:
#     yazi="artiq ceki"
# elif bmi>=18.5:
#     yazi="normal ceki"
# elif bmi<=18.5:
#     yazi="ceki azligi"

# print(f"ceki: {weight}\nboy: {height}\nbmi: {bmi:.2f}\n{yazi}")
#:.2f kecmisik rounda ehtiyac neto

#ev tapsiriqi 6
# #in ile yazacam 
# eded=int(input("eded daxil edin: "))
# qis=[12,1,2]
# yaz=[3,4,5]
# yay=[6,7,8]
# payiz=[9,10,11]
# if eded>12 or eded<0:
#     print("eded duzgun daxil edilmeyib")
# else:
#     if eded in qis:
#         print("qis fesilidir")
#     elif eded in yaz:
#         print("yaz fesilidir")
#     elif eded in yay:
#         print("yay fesilidir")
#     elif eded in payiz:
#         print("payiz fesilidir")







