
# tapsiriq 1
# piece=['motor', 'sensor', 'kamera']

# piece.append("batareya")
# piece.append("antena")
# piece.sort()
# print(piece)
# print(piece.index("sensor"))

# tapsiriq 2
# ededs=[]
# tekind=[]
# for i in range(1,21):
#     ededs.append(i)

# print(ededs[:5])
# print(ededs[15::])
# for j in ededs:
#     if j%2!=0:
#         tekind.append(j)
# print(tekind)


# tapsiriq 3
# liste=[22.5, 18.0, 25.3, 19.8, 30.1, 15.7, 28.4]
# print(f"min temp: {min(liste)}")
# print(f"max temp: {max(liste)}")
# ortalama=sum(liste) / len(liste)
# for i in liste:
#     if i > ortalama:
#         print(i)


# tapsiriq 4
# scores= [85, 42, 91, 67, 55, 91, 78, 42, 91]

# new_scores=[]
# print(scores.count(91))
# for i in scores:
#     if i not in new_scores:
#         new_scores.append(i)


# new_scores.sort()
# print(new_scores)
# print(f"3 cu yer: {new_scores[2:3:]}")
# print(f"sonuncu yer: {new_scores[:-2:-1]}")



# tapsiriq 5
# robot_A = ['sensor', 'motor', 'batareya']
# robot_B = ['kamera', 'servo', 'sensor']
# robot_A.extend(robot_B)
# print(robot_A.count("sensor"))


# tapsiriq 6

# lss=[]
# for i in range(5):
#     s=int(input("deyerleri daxil edin: "))
#     lss.append(s)
    
# lss.reverse()
# for j in lss:
#     print(f"index: {lss.index(j)} deyer: {j}")
# print(lss)


# tapsiriq 7
# sozler=['Python', 'robot', 'kod', 'sinif', 'alqoritm', 'dəyişkən']
# new=[]
# sozler.sort(key=len)
# print(sozler)
# for i in sozler:
#     if len(i)>5:
#         new.append(i)
# print(new)


# tapsiriq 8
# siyahi=[3,7,1,8,4,9,2,6,5]
# kicik=sorted(siyahi)
# boyuk=sorted(siyahi)

# kicik.sort()
# print(kicik)
# boyuk.sort(reverse=True)
# print(boyuk)
# print(f"orginal siyahi: {siyahi}")
# ozum bu formada ayri ayri boyuk kicik etdim 


# tapsiriq 9
# siyahi=[55, 80, 45, 92, 60, 38, 75, 88]
# back=siyahi.pop()
# print(back)
# for i in siyahi:
#     if i < 60:
#         siyahi.remove(i)
# print(siyahi)


# # tapsiriq 10
# siyahi=[10, 30, 50] 
# print(siyahi)
# siyahi.insert(1,20)
# print(siyahi)
# siyahi.insert(3,40)
# print(siyahi)
# siyahi.insert(0,0)
# print(siyahi)
# siyahi.insert(len(siyahi),60)
# # burda beynim error verdi -1 yaziram olmur sjdjsdjsh
# print(siyahi)

# tapsiriq 11
# matris=[
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
