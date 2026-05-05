#_______________________________________rc ders tapsiriqlar____________________________________________________
#cox asan tapsiriq 1
# number=int(input("ededi daxil edin: "))
# if number>0:
#     print("musbet")
# elif number<0:
#     print("menfi")
# else:
#     print("sifir")

#cox asan tapsiriqlar 2
# number=list(map(int, input("muqaise ucun 2 eded daxil edin: ").split(",")))
# a=number[0]
# b=number[1]
# if len(number) != 2:
#     print("plss 2 eded daxil edin")
# else:
#     if a>b:
#         print(f"{a} > {b}")
#     elif b>a:
#         print(f"{b} > {a}")
#     else:
#         print(f"{a} ile {b} beraberdir ")

#cox asan tapsiriqlar 3
# number=int(input("eded daxil edin: "))
# net= "cut" if number % 2==0 else "tek"
# print(net)

# #cox asan tapsiriqlar 4
# number=int(input("eded daxil edin: "))
# match number:
#     case 1:
#         print("qis fesilidir")
#     case 2:
#         print("yaz fesilidir")
#     case 3:
#         print("yay fesilidir")
#     case 4:
#         print("payiz fesilidir")
#     case " ":
#         print("hec bir eded daxil etmediz")

#cox asan tapsiriqlar 5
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

# yuxaridakilar cooooooooooooox asand idi eliyende ozumden utandim.


#__________________________________________________________asand tapsiriqlar________________________________________________________________________
#asand tapsiriqlar 6
# il=int(input("il daxil edin"))
# if not il % 100==0 and il% 4==0 or il%400 ==0:
#     print(f"{il} iqlim ilidir")
# else:
#     print(f"{il} iqlim ili deyil")
#deeep note elektronikanin temeli logic gatedir ona gore asand geldi.


#asan tapsiriqlar 7
# salary=int(input("maasinizi daxil edin: "))
# staj=int(input("stajinizi daxil edin: "))

# if salary>2000:
#     if staj>3:
#         print("A")
#     elif salary>2000 and staj<=3:
#         print("B")
# else:
#     if salary<=2000 and staj >3:
#         print("C")
#     else:
#         print("D")
# qeribe bir sekilde 20dk getdi
# 
# asan tapsiriqlar 8

# l=[-3,5,0,8,-1,-4]
# netice= [1 if i >0 else (-1 if i<0 else 0) for i in l]
# print(netice)
#bi qeribedi pdfde yuxaridan baxib basa dusdum

# # asand tapsiriqlar 9
# eded1=int(input("eded daxil edin:"))
# eded2=int(input("eded daxil edin:"))
# symbol=input("+,-,/,* isareleriniden birini secerek caculatoru ise salin: ")
# if eded2==0 or eded1 ==0 :
#     if symbol=="/":
#         print("sifira bolme mumkun deyil")
# else:
#     match symbol:
#         case "+":
#             print(f"{eded1} + {eded2} = {eded1+eded2}")
#         case "-":
#             print(f"{eded1} - {eded2} ={eded1-eded2}")
#         case "/" :
#             print(f"{eded1} / {eded2} = {eded1/eded2}")
#         case "*":
#             print(f"{eded1} * {eded2} = {eded1*eded2}")

# # asand tapsiriqlar 10
# maxi=0
# for i in range(3):
#     eded1=int(input("eded daxil edin:"))
#     if eded1>=maxi:
#         maxi=eded1
# print(f"en boyuk eded{maxi}-dir ")
#_______________________________________________________/orta tapsiriqlar/______________________________________________________________________


# # tapsiriq 11
# y  = 0 
# x= 0
# for i in range(5):
#     yon=input("istiqamet daxil edin: ").lower().split()
#     for j in yon:
#         if j == "s":
#             y+=1
#         elif j == "c":
#             y-=1
#         elif j == "sh":
#             x+=1
#         elif j == "q":
#             x-=1
#         elif j=="d":
#             x+=0
#         else:
#             print("yalnis yon daxil etmisiz")
# print("y,x: ",y,x)


# #tapsiriq 12
# parol=input("parol daxil edin")
# uzunlugu=len(parol)
# guc=0
# for i in parol:
#     if uzunlugu>=8:
#         if i in "1234567890":
#             if i in "QWERTYUIOPASDFGHJKLZXCVBNM":
#                 if i in ""
#yuxarda yazdigimi devam etdire bilerdim amma netice duz olmayacaq funksiya lazimdi adi yadimda deyil oyrenib yazacam 

# tapsiriq 13
# gunduz=0.80
# gece=1.20
# qiymey=0
# yol=int(input("numune: 12/ numuneye esasen gedilen yolu daxil edin: "))
# zaman=input("gece yoxsa gunduz oldugunu qeyd edin: ").lower()
# yuk=input("numune: he/yox, numuneye esasen yukun olub olmadigni qeyd edin: ").lower()

# if zaman=="gunduz" :
#     qiymet = yol*gunduz
# elif zaman=="gece":
#     qiymet=yol*gece
# if yuk=="he":
#     qiymet*=1.30
# if yol<2:
#     qiymet=5
# print(qiymet)



# tapsiriq 14(umud edirem suali duz basa dusmusem)
# total=0
# for i in range(1):
#     qiymet1=int(input("1ci fennin ballarini daxil edin: "))
#     #yalnis yoldayiz amma buraya kadar geldik 
#     qiymet2=int(input("2-ci fennin ballarini daxil edin: "))
#     qiymet3=int(input("3-cu fenninballarini daxil edin: "))
#     qiymet4=int(input("4-cu fennin ballarini daxil edin: "))
#     qiymet5=int(input("5-ci fennin ballarini daxil edin: "))
#     total+=qiymet1+qiymet2+qiymet3+qiymet4+qiymet5
#     ortalama=total/5
        

# if ortalama>=60:
#     if qiymet1>40 and qiymet2>40 and qiymet3>40 and qiymet4>40 and qiymet5>40:
#         print(f"imtahan merhelesine ugurlla qebul olduz")
#     else:
#         print("imtahandan fenlerden 1inin balinin 40dan az olmasi sebebi ile kesildiniz")
# else:
#     print("ortalamaniz asagi oldugu ucun kesildiniz")





# # tapsiriq 15
# red=int(input("R renginin deyerini girin: "))
# green=int(input("G renginin deyerini girin: "))
# blue=int(input("B renginin deyerini daxil edin: "))

# total=red+green+blue
# if  red<=255 and  blue<=255 and  green<=255:
#     match red,green,blue:
#         case (red,green, blue)if red > green and red > blue:
#             print("qirmizi reng daha basqindir")
#         case (red,green,blue) if green > red and green > blue:
#             print("yasil reng daha basqindir")
#         case (red,green,blue) if blue > green and blue > red:
#             print("mavi reng daha basqindir")
    
#     if red==255 and green==255 and blue==255:
#         print("bu reng qaradir")
#     elif red==0 and green ==0 and blue==0:
#         print("bu reng ag rengdir")

#     if total <= 382:
#         print("bu reng acigrengdir")
#     else:
#         print("bu reng qapali rengdir")
# else:
#     print("rengler 0-255 arasinda olmalidir, girdiginiz deger duzgun deyil")
#deep note
#gpt den komek aldim kodu asagidaki kimi yazirdim tuple oldugun deyirdi izah etdi.
# case blue if blue > green and blue > red:
    # print("mavi reng daha basqindir")
#________________________________________________________________________________________________


# # tapsiriq 16
# quvve=int(input("quvvenizi 0-100 araliginda qeyd edin: "))
# suret=int(input("suretinizi 0-100 araliginda qeyd edin: "))
# sehr=int(input("sehrinizi 0-100 araliginda qeyd edin: "))

# if quvve==suret and quvve==sehr and suret==sehr:
#     print(f"sen kahinsin fuat abi, bunlar ise senin statlardir:\n quvve: {quvve}\nsuret: {suret}\nsehr: {sehr}")
# else:
#     if quvve>suret>sehr:
#         print(f"sen dovuscusen, bunlar ise senin statlardir:\n quvve: {quvve}\nsuret: {suret}\nsehr: {sehr}")
#     elif suret>sehr>quvve  :
#         print(f"sen citamisin oglem,bunlar ise senin statlardir:\n quvve: {quvve}\nsuret: {suret}\nsehr: {sehr}")
#     elif sehr>suret>quvve:
#         print(f"sen buyucusen, bunlar ise senin statlardir:\n quvve: {quvve}\nsuret: {suret}\nsehr: {sehr}")
# #yuxarida ki sualin sertlerini qarsilayir amma tek problem odur ki 2si eyni 1i ferqli olanda ne olaacg onu qeyd etmeymi sualda istemiyib


#tapsiriq 17
# istifade= int(input("Aylıq istəhlak (kVt-saat): "))
# nov=input("abuneci novunu daxiledin ev/senaye/ticaret: ").lower()
# total=0
# match nov:
#     case "ev":
#         if istifade<200:
#             total+=(istifade*0.08)
#         else:
#             total+= (istifade-200)*0.12+16
#     case "ticaret":
#         total += istifade*0.15
#     case "senaye":
#         total+=(istifade*0.10)+100
# print(total)
#umud elirem ki riyaziyyat terefin duz basa dusmusem 


# tapsiriq 18
#suallari tam basa dusmurem amma umud edirem duzgun basa dusmusem


# qiymet=int(input("biletin qiymetini daxil edin: "))
# yas=int(input("yasinizi daxil edin:"))
# vaxt=(input("seher/gunduz/axsam/gece, hansi saatda olacaqini secin: "))
# say=int(input("son olaraq biletlerin sayini daxil edin: "))
# endirim1=30
# endirim2=50
# faiz1=qiymet*(endirim1/100)
# faiz2=qiymet*(endirim2/100)
# total=0
# match vaxt:
#     case "seher":
#         if yas>=65 :
#             total+=qiymet-faiz1
#             print(f"esas qiymet: {qiymet} \nendirim: {faiz1} \nbir bilet ucun umumi qiymet{total} \numumi qiymet: {total*say}")
#         elif yas<12:
#             total+=qiymet-faiz2
#             print(f"esas qiymet: {qiymet} \nendirim: {faiz2} \nbir bilet ucun umumi qiymet{total} \numumi qiymet: {total*say}")
#         else:
#             total+=qiymet*say
#             print(f"esas qiymet: {qiymet}\nendirim: 0\nbir bilet ucun qiymet: {qiymet}\numumi qiymet: {total}")
#     case "gunduz":
#         if yas>=65 :
#             total+=qiymet-faiz1
#             print(f"esas qiymet: {qiymet} \nendirim: {faiz1} \nbir bilet ucun umumi qiymet{total} \numumi qiymet: {total*say}")
#         elif yas<12:
#             total+=qiymet-faiz2
#             print(f"esas qiymet: {qiymet} \nendirim: {faiz2} \nbir bilet ucun umumi qiymet{total} \numumi qiymet: {total*say}")
#         else:
#             total+=qiymet*say
#             print(f"esas qiymet: {qiymet}\nendirim: 0\nbir bilet ucun qiymet: {qiymet}\numumi qiymet: {total}")
#     case "axsam":
#         if yas>=65 :
#             total+=qiymet-faiz1
#             print(f"esas qiymet: {qiymet} \nendirim: {faiz1} \nbir bilet ucun umumi qiymet{total} \numumi qiymet: {total*say}")
#         elif yas<12:
#             total+=qiymet-faiz2
#             print(f"esas qiymet: {qiymet} \nendirim: {faiz2} \nbir bilet ucun umumi qiymet{total} \numumi qiymet: {total*say}")
#         else:
#             total+=qiymet*say
#             print(f"esas qiymet: {qiymet}\nendirim: 0\nbir bilet ucun qiymet: {qiymet}\numumi qiymet: {total}")
#     case "gece":
#         if yas>=65 :
#             total+=qiymet-faiz1
#             print(f"esas qiymet: {qiymet} \nendirim: {faiz1} \nbir bilet ucun umumi qiymet{total} \numumi qiymet: {total*say}")
#         elif yas<12:
#             total+=qiymet-faiz2
#             print(f"esas qiymet: {qiymet} \nendirim: {faiz2} \nbir bilet ucun umumi qiymet{total} \numumi qiymet: {total*say}")
#         else:
#             total+=qiymet*say
#             print(f"esas qiymet: {qiymet}\nendirim: 0\nbir bilet ucun qiymet: {qiymet}\numumi qiymet: {total}")

# tapsiriq 19
# bu kodu aie yazdirdim cunki case temasin daha yaxsi ve qisa basa dusmek istyirem yoxsa yuxardaki kod kimi yaza bilerdim
