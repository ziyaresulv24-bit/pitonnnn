# boy_i = float(input("boyunuzu daxil edin: "))

# ceki_i = float(input("çəkini daxil edin: "))


# bmi = ceki_i / boy_i ** 2
# bmir= round(bmi,2)
# print(bmi)

# if bmir < 18.5:
#     print(f"BMI: {bmir} Kateqorya: Normaldan aşağı")
# elif bmir < 24.9:
#     print(f"BMI: {bmir} Kateqorya: Normal")
# elif bmir < 29.9:
#     print(f"BMI: {bmir} Kateqorya: Normaldan yuxarı")
# else:
#     print("Siz tombulsuz")
#_______________________________________________________________




# a = int(input("a terefini qeyd edin: "))
# b= int(input("b terefini qeyd edin: "))
# c= int(input("c terefini qeyd edin: "))


# if not a+b>c and a+c>b and b+c>a:
#     print("bu ucbucag deyil")
# else:
#     print()

# if a == b or a == c or b==c :
#     print("ucbucaq beraber yanlidir")
# elif a == b == c:
#     print("beraber tereflidir")
# elif a != b != c:
#     print("muxtelif tereflidir")

#___________________________________

#____________________________________________
# for i in ededler:
#     if i > max_eded:
#         max_eded = i
# print(max_eded)




# a =input("5 eded daxil edin: ").split()
# maks= int(a[0])
# for i in a:
#     if int(i)> maks:
#         maks=int(i)
    
# print(maks)
#___________________________________


# a = list(map(int(input("eded daxil et   "))))
# cem=0
# print(type(a))
# int(a[0])
# print(type(a[0]))
# print(type(a[0]))
# for i in a:
#     int(i)
#     print(type(i))

# cem = 0
# eded = int(input("Bir eded daxil edin:"))
# for i in str(abs(eded)):
#     cem +=int(s)

# print(cem)

# a  = int(input("Bir sey daxil edin:"))
# for s in str(a):
#     print(s)


# f=(input("asdajdhas ").split())
# print(f)

# n=list(map(int,input("eded daxil edin: ").split()))
# inte=n[0]
# if inte>100 or inte<0:
#     print("gosterilen araligda deyil")
# else:
#     for i in range(1,inte+1):
#         s=(i-1)*4
#         print(s*" ",i)



# n= int(input("eded daxil edin: "))

# for i in range(1,11):
#     print(f"{n} x {i}={n*i}")

# n=[5,10,24,-2,-60,-24]
# s=0
# for i in n:
#     if i<=0:
#         continue
#     else:
#         s+=i
# print(s)


# l=[4,8,9,10,15,29,35]
# s=int(input("hedefi secin: "))
# t=s in l
# if t== False:
#     print("eded tapilmadi")


# # n=[5,10,24,-2,-60,-24]
# n= list(map(int,input("ededleri daxil edin: ").split()))
# s=[]
# for i in n:
#     if i>0:
#         s.append(i)
#     else:
#         continue

# print(len(s))













# f=input("istiqamet daxil edin: ")
# s=input("istiqamet daxil edin: ")
# se=input("istiqamet daxil edin: ")
# fo=input("istiqamet daxil edin: ")
# fi=input("istiqamet daxil edin: ")
# x,y=0,0
# # s=x+1
# # c=x-1
# # sh=y+1
# # q=y-1

# match f:
#     case "s" :
#         x+=1
#     case "c":
#         x-=1
#     case "sh":
#         y+=1
#     case "q":
#         y-=1
# match s:
#     case "s" :
#         x+=1
#     case "c":
#         x-=1
#     case "sh":
#         y+=1
#     case "q":
#         y-=1
# match se:
#     case "s" :
#         x+=1
#     case "c":
#         x-=1
#     case "sh":
#         y+=1
#     case "q":
#         y-=1
# match fo:
#     case "s" :
#         x+=1
#     case "c":
#         x-=1
#     case "sh":
#         y+=1
#     case "q":
#         y-=1
# match fi:
#     case "s" :
#         x+=1
#     case "c":
#         x-=1
#     case "sh":
#         y+=1
#     case "q":
#         y-=1


# matris=[
#     [1,2,3],
#     [4,5,6],
#     [7,8,9],
# ]
# uzunlug=(len(matris))
# for i in matris:
#     print(sum(i))

#     # for j in i:
#     #     print(j)


# deyer=False
# print("sa")
# while True:
#     istif=input("salam sozunu yaz aee: ")
#     if istif == "salam":
#         print("sa")
#         deyer=True
#     else:
#         deyer=False
#     if deyer == True:
#         print("bitdi")
#         break




# import random
# s=[1,0]
# bir=0
# sifir=0
# for i in range(10):
#     t=random.choice(s)
#     if t==0:
#         sifir+=1
#     elif t==1:
#         bir+=1

# print(f"birlerin dusme sayi: {bir}\nsifirlarin dusme sayi: {sifir}")


# siyahi=["alma","armud","nar"]
# say=len(siyahi)
# i=0
# while say>i:
#     print(siyahi[i])
#     i+=1

adlar=[]
say=int(input("nece adam adi daxil edeceynizin sayini daxil edn:"))
for i in range(say):
    ad=input("adlari tek tek daxil edin: ")
    # ad=ad.capitalize()
    s=ad.sort()
    
    adlar.append(s)
for j in enumerate(adlar,start=1):
    print(j)

