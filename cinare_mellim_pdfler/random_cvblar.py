import random 
# tapsiriqlar 1

# a=random.randint(1,6)
# b=random.randint(1,6)
# print(a,b)
# if a==b:
#     print("dublet")

# tapsiriq 2
# for i in range(5):
#     x=random.randint(1,10)
#     y=random.randint(1,10)
#     print(f"robotun movqeyi = {x,y}",end = " ")

# tapsiriq 3
# rengler=['qırmızı', 'mavi', 'yaşıl', 'sarı', 'narıncı', 'bənövşəyi']
# for i in range(5):
#     print(f"Roblota verilen reng[{random.choice(rengler)}]")

# # tapsiriq 4
# ededler=[]
# for i in range(6):
#     s=random.randrange(2,102,2)
#     ededler.append(s)
# print(ededler)
# print(sum(ededler))

# # tapsiriq 5
# ededler=list(range(1,11))
# print(ededler)
# random.shuffle(ededler)
# print(ededler)
# print(ededler[:3])

# tapsiriq 6

# eded=random.randint(1,50)
# print(eded)
# for i in range(5):
#     value=int(input("texmin etdiyniz ededi daxil edin: "))
#     if value==eded:
#         print(f"tebrikler eded {eded} idi")
#     elif i==4:
#         print("meglub oldunuz, eded: ",eded,"idi")
#     else:
#         if value> eded:
#             print("daha asagi")
#         elif value<eded:
#             print("daha yuxari")


# tapsiriq 7

# istiqamet = ['İrəli','Geri','Sol','Sağ']
# emeliyyat =['Götür','Qoy','Skan et','Gözlə']
# for i in range(3):
#     print(f"robotun misyasi: {random.choice(istiqamet)}\naddimlarin sayi: {random.randint(1,11)}\netmeli oldugu emeliyyat: {random.choice(emeliyyat)}",end="\n\n")


# tapsiriq 8
# ededler=list(range(1,30))
# x=random.sample(ededler,5)
# print(x)
# #casib (6,ededler) yazirdim pdfe baxdim
# daxil_edilen_ededler=list(map(int, input("5dene sansli ededlerinizi ',' ile daxil edin: ").split(",")))
# count=0

# if len(daxil_edilen_ededler)!=5:
#     print("sehf ededleri daxil etmisiniz")
# else:
#     for i in daxil_edilen_ededler:
#         if i in x:
#             count+=1
#     print(count)
#     match count:
#         case j if j<=2:
#             print("no luck, try again")
#         case j if j<4:
#             print("small win")
#         case j if j==5:
#             print("jackpot")

#maragli idi

# tapsiriq 9

# dicte= {"1":0,"2":0,"3":0,"4":0,"5":0,"6":0}
# for i in range(1000):
#     zer=random.randint(1,6)
#     if zer==1:
#         dicte["1"]+=1
#     elif zer==2:
#         dicte["2"]+=1
#     elif zer==3:
#         dicte["3"]+=1
#     elif zer==4:
#         dicte["4"]+=1
#     elif zer==5:
#         dicte["5"]+=1
#     elif zer==6:
#         dicte["6"]+=1

# print("1:",{dicte["1"]},"faiz: ",{dicte["1"]/1000*100})
# print("2:",{dicte["2"]},"faiz: ",{dicte["2"]/1000*100})
# print("3:",{dicte["3"]},"faiz: ",{dicte["3"]/1000*100})
# print("4:",{dicte["4"]},"faiz: ",{dicte["4"]/1000*100})
# print("5:",{dicte["5"]},"faiz: ",{dicte["5"]/1000*100})
# print("6:",{dicte["6"]},"faiz: ",{dicte["6"]/1000*100})
#gpte baxmadan basqa cur yaza bilmedim hocammmm
# gptden dicte nece element artirirdig onu sorusdum sadece yadddan cixmisdi


# tapsiriq 10
#3defe arxa arxayadirsa olan qismini yaza bilmedim 

























