#                      ortaynan basdiyag gorek basmiza ne gelir (2 denesi mektebde etmisik)

# il = int(input("il daxil edin: "))

# if (il%400==0) or (il%4==0 and il%100!=0):
#     print(f"{il} uzun ildir")
# else:
#     print(f"{il} qisa ildir")

#_________________________________________________________________

# ballar = input("5 fənn üzrə balları daxil edin: ")

# bals = ballar.split(",")
# balsint = [int(ball) for ball in bals]

# ortalama = sum(balsint)/len(balsint)

# if ortalama >= 90:
#     print(f"ortalama: {ortalama}  fərqlənmə")
# elif ortalama >=80:
#     print(f"ortalama: {ortalama}  yaxşı")
# elif ortalama >= 70:
#     print(f"ortalama: {ortalama}  normal")
# elif ortalama >= 60:
#     print(f"ortalama: {ortalama}  zəif")
# else:
#     print(f"ortalama: {ortalama}  kəsilmisiniz")
#     print("dərsinizi təkrar edin")
#____________________________________________________________________

# mesafe = float(input("Məsafə (km): "))
# vaxt = input("Vaxt (gündüz/gecə): ")


# if mesafe <= 3:
#     qiymet = 2
# else:
#     qiymet = 2 + (mesafe - 3) * 0.8
# if vaxt == "gecə":
#     qiymet *= 1.5

# if qiymet < 2:
#     print("plss piyada ged")

# print(f"Qiymət: {qiymet} AZN")
#__________________________________________________________________________________________

# x= float(input("x = 1ci ədəd: "))
# y= float(input("y = 2ci ədəd: "))
# s= 0

# if x>y :
#     s=abs(x - y)
#     print("sol teref daha agirdir,")
# elif y>x:
#     s=abs(y - x)
#     print("sag teref daha agirdir,")
# else:
#     print("ededler beraberdir")

# print(f"aradaki fərq: {s:.2f}")
#___________________________________________________________________

# x= int(input("ayliq istehlakinizi yazin "))
# y=0
# s=0
# f= 0

# if x>= 100:
#     y= x-100
#     f=100
#     s= f*0.06
#     print(f"hesab: 0-100 ->{s}")
# else:
#     s= x*0.06
#     print(f"hesab {s :.2f}")
# if y < 300:
#     f = y*0.10
#     print(f"101-300 -> {f}")
# print(f"total:{f+s} AZN")

#__________________________________________________________________

# for i in range (1,11):
#     print(i)

#__________________________________________________________________

# n= int(input("n ededini daxil et"))
# total=0
# for i in range(0,n+1):
#     if i != n+1:
#         total +=i
# print(total)

#__________________________________________________________________

# cut = int(input("cut eded daxil edin: "))

# for i in range(1,cut+1):
#     if i % 2 == 0:
#         print(i)
    
#__________________________________________________________________


#4
#__________________________________________________________________
# n1=int(input("n1 ededini daxiledin"))

# for i in range(n1):
#     print(n1* "*")
# # beynim error verdi amma hell etdim
#__________________________________________________________________
# x= int(input("x\'i daxil edin: "))
# y= int(input("y\'i daxil edin: "))


# if x>0 and y>0:
#     print("1ci rubdedir")
# elif x>0 and y<0:
#     print("4cu rub")
# elif x<0 and y>0:
#     print("2ci rubdedir")
# elif x<0 and y<0:
#     print("3cu rubdedir")





# _________________________________________________________________



#                                        sıxıldım bir reyis çetinlere baxaq 


# yas = int(input ("yaşınızı daxil edin: "))

# gelir = int(input("aylıq gəlirinizi daxil edin: "))

# kredit_tarixi = input("kredit tarixçənizi daxil edin (yaxşı/pis): ").lower()

# cari_borc = int(input("cari borcunuzu daxil edin: "))

# dustur = gelir * 0.4

# if yas >= 18 and gelir > 500 and kredit_tarixi == "yaxşı" and cari_borc < dustur:
#     print("Kredit almağa layiqsiniz")
# if yas < 18:
#     print("Kredit almağa layiq deyilsiniz: Yaşınız kifayət qədər deyil")
# if gelir < 500:
#     print("Kredit almağa layiq deyilsiniz: Gəliriniz kifayət qədər deyil")
# if kredit_tarixi == "pis":
#     print("Kredit almağa layiq deyilsiniz: Kredit tarixçəniz yaxşı deyil")
# if cari_borc >= dustur:
#     print("Kredit almağa layiq deyilsiniz: Cari borcunuz kifayət qədər deyil")

# asan idi zaaaaaaaaaaaa
#____________________________________________________________________


# me = (input ("öz döyüşçünüzün statlarını ardıcıllıla HP,ATK,DEF olaraq daxil edin: "))
# villian = (input ("düşməninizin statlarını ardıcıllıla HP,ATK,DEF olaraq daxil edin: "))

# me_stats = me.split(" ")
# villian_stats = villian.split(" ")
# me_stats_int = [int(i) for i in me_stats]
# villian_stats_int = [int(vi) for vi in villian_stats]

# damage_me = me_stats_int[1] - villian_stats_int[2] 

# damage_vi = villian_stats_int[1] - me_stats_int[2]

# raund = 0

# r=villian_stats_int[0] // damage_me
# rv = villian_stats_int[0] - damage_me
# rs=me_stats_int[0] // damage_vi
# rsv=me_stats_int[0] - damage_vi


# if me_stats_int[1] >= villian_stats_int[1]:
#     if r != 0:
#         raund=raund + r + 1
#         print(f"""1ci raunda vilian HP: {rv} vurulan zərər: {damage_vi}...
#  {raund} raund sonra düşməniniz məğlub olacaq""")

# else:
#     if rs != 0:
#         raund=raund + rs + 1
#         print(f""" 1ci raunda hero HP: {rsv} vurulan zərər: {damage_me}...
#  {raund} raund sonra öz döyüşçünüz məğlub olacaq""")
    
# #____________________________________________________________________________


















#                            yenim movzu

"""
#1
n= int(input("N ededini daxil edin: "))
for i in range(1,n+1):
    print(i)

"""


#2
# for i in range (0,21,2):
    
#     print(i,end =" ")



'''
#3
n = int(input("N ededini daxil edin: "))
print(n*'*')
'''

'''
#4
n = int(input("N ededini daxil edin "))
toplam=0 
for i in range(1,n+1): 
    toplam+=i
print(toplam)
'''

'''
#5
n = int(input("N ededini daxil edin "))

for i in range(n,0,-1):
    print(i, end=" ")
    if i == 1:
        print("start")
''' 
'''
#6
n = input("soz daxil edin ")
for hərf in n: 
    print(hərf)
'''
'''
#7
n = int(input("N ededini daxil edin "))
for i in range(1,11):
     print(f'{n} x {i} = {n*i}')
'''
'''
#8
n = list(map(int,input("N ededini daxil edin: ").split(",")))
print(n)
print(type(n[0]))
max=n[0]
for i in n:
    if i>= max:
        max = i
print(max)
'''

'''
#9
n = int(input("N ededini daxil edin "))
print(n)
s=0

for i in str(abs(n)):
    s+=int(i)
print(s)
'''

'''
#10
n = list(map(int,input("N ededini daxil edin: ").split(",")))
print(n)
b=[]
for i in n:
    b.append(i**2)
print(b)
'''
'''
#11

n=30

for i in range(1,n):
    if i%2!=0 and i%3!=0:
        print(i)

'''


# n = 30
# l = []

# for i in range(2, n+ 1):
#     for j in range(2, i):
#         if i % j == 0:
#             break
#     else:
#         l.append(i)

# print(l)



# n=5
# liste=[]
# liste.append(1)
# liste.append(1)

# for i in range(n):
#     sum=liste[-1]+ liste[-2]
#     liste.append(sum)
# print(liste)
# # tek yazdim hec yere baxmadim valllah 


# n= int(input("N ededini daxil edin: "))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         s=i*j
#         print(s, end=" ")
#     print()






# n= int(input("N ededini daxil edin: "))

# for i in range(1,n+1):
#     sum=0
#     s = list(map(int, str(i)))
    
#     for j in s:
#         sum += j**len(s)
#     if sum == i:
#         print(i)


# n= list(map(int,input("n ededini daxil edin: ").split(" ")))
# h= int(input("hedef reqemi yazin: "))

# for sol in(n[::1]):
#     if h==sol:
#         s=sol
#         break

# for sag in (n[::-1]):
#     if h == sag:
#         p=sag
#         break

# if sag> sol:
#     print(f"{n}soldadir")
# if sol>sag:
#     print(f"{n} sagdadir")
# if sol == sag :
#     print(f"{h}ededi tam oratadadir")

#______________________________________________________________________________
#zip1,2,4
adlar=["Ziya","Eli","Hesen","Mehemmed"]
soyadlar=["Resulov","Mamedov","Hesenov","Memmedov"]
ballar=[60,70,80,90]
# print(list(zip(adlar,ballar)))
# print(tuple(zip(adlar,soyadlar,ballar)))
# print(dict(zip(adlar,ballar)))
#zip3
# point1=[55,98,83,213,23,54]
# point2=[65,75,12,435,23,66]
# for i,j in zip(point1,point2):
#     if i>j:
#         print(f"{i} > {j}")
#     elif j>i:
#         print(f"{j} > {i}")
#     elif i==j:
#         print(f"{j} == {i}")
#5
# point1=[55,98,83,213,23,54]
# point2=[65,75,12,435,23,66]
# for i,j in zip(point1,point2):
#     if i>60 and j>60:
#         print(f"{i} ve {j}")
#     elif j>60:
#         print(f"sadece {j}")
#     elif i>60:
#         print(f"sadece{i}")
#_________________________________________________________________________________________________

# 1
# point1=[55,98,83,213,23,54]
# netice= list(map(lambda x: x**2, point1))
# print(netice)

#2
# i= input("eded daxil edin: ").split()
# s= list(map(int, i))
# print(s)

#3
# point1=[55,98,83,213,23,54]
# sum=list(map(lambda x: x+5, point1))
# print(sum)
#3 for ile
# input= list(map(int, input("eded daxil edin: ").split()))
# for i in input:
#     print(f"{i+5}")

#4
adlar=["Ziya","Eli","Hesen","Mehemmed"]
sum=list(map(len,adlar))
print(sum)

#5
# point1=[-55,-98,-83,213,23,54]
# sum=list(map(abs,point1))
# print(sum)
#_______________________________________________________________________________________
#1
# adlar=["Ziya","Eli","Hesen","Mehemmed"]
# print(list(enumerate(adlar)))

#2
# adlar=["Ziya","Eli","Hesen","Mehemmed"]
# hedef=input("hedefi secin Ziya,Eli,Hesen,Mehemmed:")
# for i,j in enumerate(adlar):
#     s=j.lower()
#     if s==hedef:
#         print(i)

#3
# adlar=["Ziya","Eli","Hesen","Mehemmed"]
# for i,j in enumerate(adlar, start=1):
#     print(i,j)

#4
# adlar=["Ziya","Eli","Hesen","Mehemmed"]
# for i,j in enumerate(adlar, start=1):
#     if i%2==0:
#         print(i,j)
#5
# adlar=["Ziya","Eli","Hesen","Mehemmed"]
# print(dict(enumerate(adlar)))
#________________________________________________________________________________________
#1
# sum=lambda a,b: a+b
# print(sum(3,5))
#2
# point1=[55,98,83,213,23,54]
# netice= list(map(lambda x: x**2, point1))
# print(netice)
#3
# point1=[55,98,-83,-213,23,-54]
# print(list(filter(lambda x: x>0, point1)))
#4
# adlar=["Ziya","Eli","Hesen","Mehemmed"]
# s= list(map(lambda x: len(x), adlar))
# print(s)

