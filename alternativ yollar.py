# a =30
# b = 20
# max = print(a) if a > b else print(b)  (if üçün mence mütişdi tek setirlik suallardırsa)
#__________________________________________________________________________________________
 
cmd = "start"

match cmd:
    case "start":
        print("basladi")
    case "stop":
        print("dayandi")
    case "pause":
        print("pause")
    case _:
        print("bilinmir")
#elifler ucun alternativ daha qisa 
#____________________________________________________________________________________________________

