# sinif tapsiriqlari 1 
# person = {
# "name": "Ali",
# "age": 18,
# "city": "Bakı",
# "job": "enginner"
# }

# for i in person.keys():
#     print(f"{i}: {person[i]}")


# sinif tapsiriqlar 2
# person = {
# "name": "Aysel",
# "age": 19
# }
# person["city"] = "Baku"
# person["email"]= "flankesov.flankes@gmail.com"
# print(person)


# sinif tapsiriq 3
# product = {
# "name": "Kitab",
# "price": 12.5,
# "count": 3
# }

# product["price"]=15
# product["count"]=5
# for i in product:
#     print(i,",",product[i])


# sinif tapsiriqlar 4
# student = {
# "name": "Murad",
# "score": 85
# }
# print(student.get("city","seher qeyd olunmayib"))


# sinif tapsiriqlar 5
# book = {
# "title": "Python əsasları",
# "author": "Naməlum",
# "pages": 250
# }
# for i,j in book.items():
#     print(i,":",j)


# sinif tapsiriqlar 6
# contacts = {
# "Ali": "0501112233",
# "Aysel": "0552223344",
# "Murad": "0703334455"
# }
# value=input("nomresini istediyniz sexsin adini yazin: ").capitalize()
# print(value)

# print(contacts.get(value,"Kontakt tapılmadı."))


#sinif tapsiriqlar 7
# products = {
# "alma": 1.5,
# "banan": 2.0,
# "süd": 2.3,
# "çörək": 0.8
# }
# value=input("mehsulun adini daxil edin: ")
# print(products.get(value,"mehsul dictde yoxdur."))


#sinif tapsiriqlari 8
# scores = {
# "Ali": 85,
# "Aysel": 92,
# "Murad": 78,
# "Nigar": 90
# }
# total=0
# for i in scores.values():
#     total+=i
# print(f"ortalama: {total/len(scores)}")


# ev tapsiriqlari 1

# sexsi_elumatlar={
#     "ad":0,
#     "soyad":"",
#     "yas":"",
#     "seher":"",
#     "email":""
#     }
# sexsi_elumatlar["ad"]=input("ad daxil edin:")
# sexsi_elumatlar["soyad"]=input("soyad daxil edin:")
# sexsi_elumatlar["yas"]=int(input("yas daxil edin:"))
# sexsi_elumatlar["seher"]=input("seher daxil edin:")
# sexsi_elumatlar["email"]=input("email daxil edin:")
# for i in sexsi_elumatlar.keys():
#     print(f"{i}: {sexsi_elumatlar[i]}")


# ev tapsirqi 2
contacts={}
# for i in range(3):
#     melumat=input("sexsin adini ve nomresini bosluq ile daxil edin /numune:(ziya 1122334455)/: ").split()
#     ad,nom=melumat[0],melumat[1]
#     contacts["ad"]= nom
# print(contacts)


# ev tapsiriqi 3
# contacts={}
# while True:
#     print("1. kontakt elave et")
#     print("2. kontakt gostermek ucun")
#     print("3. kontakt axtarmaq ucun")
#     print("4. kontakt silmek ucun")
#     print("5. cixmaq ucun ")
#     inputt=int(input("nomreni daxil edin: ").strip())
#     if inputt==5:
#         break
#     else:
#         if inputt==1:
#             elave_et_ad=input("kontaktin adini daxil edin:").lower()
#             elave_et_nomre=input("kontaktin nomresini daxil edin:")
#             contacts[elave_et_ad]=elave_et_nomre
#         elif inputt==2:
#             print(f"\n{contacts.items()}\n")
#         elif inputt==3:
#             axtaris=input("axtardigniz sexsinadini daxil edin: ").lower()
#             print(contacts.get(axtaris,"bu sexsin nomresi kontaklarda yoxdur"))
#         elif inputt==4:
#             silmek=input("silmek istediyniz sexsin adini daxil edin:").lower()
#             if silmek in contacts:
#                 contacts.pop(silmek)
#                 print("kontakt silindi")
#             else: 
#                 print("bu sexs kontaklarinizda tapilmadi")
                
            

# ev tapsiriqlari 4
# products = {
# "alma": 1.5,
# "banan": 2.0,
# "süd": 2.3,
# "çörək": 0.8
# }
# adi=input("mehsulun adini daxil edin: ")
# if adi in products.keys():
#     say=int(input("mehsulun sayini daxil edin: "))
#     print(f"qiymet: {say*products[adi]}")
# else: 
#     print("siyahida mehsul yoxdur")
 

# ev tapsiriqlari 5
# ballar={}
# qiymet=[]
# say=int(input("telebelerin sayini daxil edin: "))
# for i in range(say):
#     ad=input("telebenin adini daxil edin: ")
#     bal=int(input("telebenin balini daxil edin: "))
#     ballar[ad]=bal
# print(ballar.items())
# print(max(ballar.values()))
# print(min(ballar.values()))
# print(sum(ballar.values())/len(ballar.values()))


# ev tapsiriqlari 6
# scores = {
# "Ali": 85,
# "Aysel": 92,
# "Murad": 78,
# "Nigar": 90
# }
# maxi=max(scores.values())
# for i,j in scores.items():
#     if j == maxi:
#         print(i,j)



# ev tapsiriqlari 7
# neticeler={}
# cumle=input("cumleni daxil edin: ").split(" ")
# for i in cumle:
#     if i not in neticeler:
#         neticeler[i]=0
#     if i in neticeler:
#         neticeler[i]+=1
# for z,c in neticeler.items():
#     print(z,":",c)



# ev tapsiriqi 8
# neticeler={}
# soz=list(input("cumleni daxil edin: "))
# for i in soz:
#     if i in neticeler:
#         neticeler[i]+=1
#     elif i not in neticeler:
#         neticeler[i]=1
# for j,k in neticeler.items():
#     print(j,":",k)



# ev tapsiriqi 9
# students = [
# {"name": "Ali", "age": 17, "score": 85},
# {"name": "Aysel", "age": 16, "score": 92},
# {"name": "Murad", "age": 18, "score": 78}
# ]
# print("adlar:")
# for i in students:
#     print(i["name"])
# print()
# print("ballar:")
# for scores in students:
#     print(scores["score"])
# print()
# toplam=0
# for total in students:
#     toplam+=total["score"]
# print("ortalama: ")
# print(f"{toplam/len(students)}")
# print()
# print("qiymeti 80den yuxari olan telebeler: ")
# for seksen in students:
#     if seksen["score"]>80:
#         print(seksen["name"])




# ev tapsiriq 10
# tapa bilmedim ipucundan baxdim 


# elave cetin tapsiriq
# inventory = {
# "alma": 10,
# "banan": 5,
# "sud": 8
# }
# while True:
#     print()
#     print("1. mehsul elave et")
#     print("2. mehsul sayini artir")
#     print("3. mehsul elave ")
#     print("4. mehsullari goster")
#     print("5. cixis")
#     giris=int(input("seciminizi daxil edin: "))
#     if giris ==1:
#         mehsulun_adi=input("yeni mehsulun adini daxil eidn: ")
#         mehsulun_sayi=int(input("mehsulun sayini daxile edin: "))
#         inventory[mehsulun_adi]=mehsulun_sayi
#     elif giris ==2:
#         mehsulun_adi=input("artirmaq istediyniz mehsulun adini daxil edin: ").lower()
#         mehsulun_sayi=int(input("yeni mehsullarin sayini daxil et: "))
#         if mehsulun_adi in inventory:
#             inventory[mehsulun_adi]+=mehsulun_sayi
#         else:
#             print("siyahiya evvelce mehsulu daxil edin!")
#     elif giris ==3:
#         mehsulun_adi=input("satilan mehsulun adini daxil edin: ")
#         mehsulun_sayi=int(input("satilan mehsullarin sayini daxil "))
#         if mehsulun_adi in inventory:
#             inventory[mehsulun_adi]-=mehsulun_sayi
#         else: 
#             print("ambarda bele mehsul mevcud deyil")
#     elif giris==4:
#         for i,j in inventory.items():
#             print(i,":",j)
#     elif giris==5:
#         break
#     if giris>5 or giris<0:
#         print("bele bir komut yoxdur")
    