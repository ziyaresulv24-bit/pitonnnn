# l=[1, 2,]
# s=[55, 66, 17]
# l.append(3) ## listin sonuna elave edir 
# # print(l)
# l.insert(3,4) ## listin istediyimiz yerine elave edir birinci yazdigimiz indexe ikinci yazdigimiz degeri elave edir
# # print(l)
# # l.remove(3) ## listin icinden istediyimiz elementin ismini yazaraq sile bili riz 
# # print(l)
# # silinen = l.pop(1) ## listin icinden istediyimiz indexdeki degeri siler
# # print(silinen) ## silinen degeri gormek istersek bunu yazabiliriz
# # print(l)
# l.extend(s) ## listin sonuna istediyimiz listi elave eder
# # print(l)
# l.reverse() ## listi ters cevirir
# print(l)
# l.sort() ## listi kicikden boyuye dogru siralayir ya da herfleri alfabetik siraya gore siralayir
# print(l)
# l.sort(reverse=True) ## listi boyukden kicige dogru siralayir ya da herfleri alfabetik siraya gore ters siralayir amma
# ##orjinal listeyi degistirir                    
# print(l)
# l2 = sorted(l) ## listi kicikden boyuye dogru siralayir ya da herfleri alfabetik siraya gore siralayir ama orjinal
# ## listeyi degistirmez yeni bir liste olusturur
# print(l2)

# append,insert,remove,pop,extend,reverse,sort,sorted gibi listelerle ilgili fonksiyonlar var
#____________________________________________________________________________________________________________________________








# ren=["kirmizi", "sarı", "mavi", ]
# r=[1, 2, 3, 4, 5]
# r2= sum(r) ## listin icindeki degerlerin toplamini verir
# print(min(r)) ## listin en kucuk degerini verir
# print(max(r)) ## listin en buyuk degerini verir
# print(len(r)) ## listin icindeki eleman sayisini verir
# print(r2) ## listin icindeki degerlerin toplamini verir
# print(sum(r)) ## listin icindeki degerlerin toplamini verir daha kisa yazmak istersek bunu yazabiliriz
# reng = " " .join(ren)
# print(reng) ## listin icindeki degerleri birlestirerek tek bir string yapar
# reng2= reng.split(" ") ## tek bir stringi tekrar listeye cevirir
# print(reng2) ## tek bir stringi tekrar listeye cevirir
# print(list(enumerate(ren))) ## listin icindeki elemanlari indexleriyle birlikte verir
#sum,min,max,len,split,join, enumerate gibi fonksiyonlar listelerle ilgili kullanabilecegimiz fonksiyonlardir
#____________________________________________________________________________________________________________________________   



# s=("salam", "naber", "iyi misin") ## tuple olusturduk
# print(type(s))
# a= " " .join(s) ## tuple icindeki degerleri birlestirerek tek bir string yapar
# print(a)


# tuplelar listelerden farkli olarak degistirilemezler yani tuple olusturduktan sonra icindeki degerleri degistiremezsin
#________________________________________________________________________________________________________________________ 





# random_set = {"sari", "mavi", "kirmizi","turuncu"} ## set olusturduk
# random_set2 = set(["sarı", "mavi", "kirmizi","turuncu", "yeşil"]) ## set olusturmak icin bu sekilde de yapabiliriz
# print(type(random_set))
# random_set.add("sarı") ## setin icine yeni bir eleman ekler
# print(random_set)
# for i in random_set: ## setin icindeki elemanlari tek tek yazdirir
#     print(i)
# # setler listelerden ve tuplelardan farkli olarak siralamaya gore degil rastgele siraya gore elemanlari tutarlar yani setin icindeki elemanlar her zaman ayni sirada durmazlar  
# print(len(random_set)) ## setin icindeki eleman sayisini verir
# random_set.discard("lale") ## setin icinden istediginiz elemani siler ama eger o eleman setin icinde yoksa hata vermez
# print(random_set)
# print(random_set.intersection(random_set2)) ## iki setin kesisimini verir yani her iki sette de bulunan elemanlari verir
# print(random_set.union(random_set2)) ## iki setin birlesimini verir yani her iki sette de bulunan elemanlari verir
# print(random_set.difference(random_set2)) ## iki setin farkini verir yani birinci sette olup ikinci sette olmayan elemanlari verir
# print(random_set2.difference(random_set)) ## iki setin farkini verir yani ikinci sette olup birinci sette olmayan elemanlari verir
# random_set.remove("mavi") ## setin icinden istediginiz elemani siler
# print(random_set)
# random_set.clear() ## setin icindeki tum elemanlari siler
# print(random_set)
# s = set() ## bos bir set olusturduk bu formada olmasa dick olur
# print(type(s))
# print(s)



# x=0 

# for i in range(1, 1000):
#     if i / 3 == 3 or i / 5 == 5:
#         x += i
#     else:
#         continue
# print(x)

# print(sum(range(1, 1000, 3)))

# s.add("salam")
# print(s)


