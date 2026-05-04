# def bolunen_x_y_limit(x,y,limit=1000):
#     toplam = 0
#     liste=[]
#     for i in range(1, limit+1):
#         if i % x == 0 or i % y == 0:
#             liste.append(i)
#             toplam += i

#     return toplam,liste


# toplam,liste = bolunen_x_y_limit(3,5)
# print(toplam)



#_____________________________________________________________________________________________


#___________________________________________________________________________________________
# liste=[]
# liste_tek=[]
# for i in range(1,221000+1):
#     s= i**2
#     liste.append(s)

# for j in liste:
#     if j % 2 !=0:
#         liste_tek.append(j)
# print(sum(liste_tek))
#______________________________________________________________________________________________
# sum=0
# for i in range(1,1000):
#     if i%3==0 or i%5==0:
#         sum+=i

# print(sum)




# arr = list(map(int, input("reqemleri yaz: ").split(",")))

# liste = []

# while arr:  # arr boşalana qədər davam et
#     s = min(arr)     # ən kiçiyi tap
#     liste.append(s)  # listeyə əlavə et
#     arr.remove(s)    # arr-dən sil

# print(liste)


# n=10
# for i in range(n):
#     print(' '*(n) + (' '*(n-i) + '*'*i))


# n=[5,6,8,1,3]

# for i in n:
#     print(f"{i} {i*'*'}")


# cumle= list(map(str, input("cumle daxil edin  ").split()))
# print(cumle)
# big=len(cumle[0])
# soz=cumle[0]


# for i in cumle:
#     toplam=0
#     for j in i:
#         toplam+=1
#     if toplam >big:
#         big=toplam
#         soz=i
        
# print(big,soz)


# liste=[]
# liste.append(1)
# liste.append(1)
# liste2=[]

# for i in range(1,4000000):
#     a=liste[-1]+ liste[-2]
#     liste.append(a)
# for j in liste:
#     if j%2==0:
#         liste2.append(j)
        
# print(sum(liste2))
# print(liste)

liste=[1,1]
liste2=[]

for i in range(1,4000000):
    a=liste[-1]+ liste[-2]
    liste.append(a)
print(liste)
#     if  a%2==0:
#         liste2.append(a)
#     else:
#         continue
# print(a)

# print(sum(liste2))



