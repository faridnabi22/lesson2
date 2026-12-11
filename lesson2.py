# val = input(" ")
# print(val)

# num = input("Enter number:")
# print(num)
# print("Type of number:", type(num))


# yas = int(input("Yaşını yaz: "))
# print(yas + 5)


# firstN= float (input( " adini yaz "))
# print(type( firstN))

# s = "  Salam Sunya  "

# s=s.strip()
# s=s.lower()
# s=s.upper()
# s=s.replace("S" , "G" )

# print(s)


# a = "a,b,c"
# a= a.split("-")
# a=a.startswith(a)
# a=a.count(a)

# print(a)

# a = [3, 1, 2]
# a.append(5)
# print(a)


# v=[ 1, 2, 4, 4,]
# v= v.append(5)
# print(v)

# n = [3, 1, 2]
# n.append(5)    
# n.insert(0, 9) 

# print(n)


# sa = input("Salam: ")
# print(sa)

# # ad= "Farid"
# soy= "Nabi"

# # print(f"Salam xos geldin {ad}  {soy}")

# print(soy.center(22, "3"))



#  _____________ HOMEWORKS____________________





# 1. kart = “5382-1739-9201-9017” bank kartı məlumatını daşıyan 
# variablein ilk 8 nömrəsini ulduzlanmış şəkildə print edin.


# kart = "5382-1739-9201-9017"
# print("*"*9+kart[9:])


# 2. 15 ədədinin 4-ə bölünməsindən çıxan qalığın kubunu tapın

# print((15%4)**3)


# 3. 256.91872 ədədinin nöqtədən sonrakı və əvvəlki 2-ci ədədə qədər yuvarlaqlaşdırın. (2 fərqli cavab almalısınız)
# a=256.91872
# print(round(a,2))
# print(round(a,-1))



    # 1. 34 ədədinin əvvəlinə string metodlarının köməyilə 3 sıfır əlavə edin

# a="34"
# print(a.zfill(5))


# 4. Verilen floatın tam hissəsinin neçə ədəddən ibarət olduğunu göstərən program hazırlayın.
#  Bunun üçün input və print funksiyalarından istifadə edin.


# reqem= (input("reqemi daxil et : "))
# reqem=reqem.split(".")
# reqem= len(reqem)
# print(reqem)




# 5. Verilen websaytın əvvəlindəki https://www və sonundakı .az hissələrini silən və 
# istifadəçiyə göstərən program hazırlayın. (input və print ilə)


# sayt= input("linki daxil et : ")
# sayt=sayt.replace("https://www", " ")
# sayt=sayt.replace(".az", " ")

# print(sayt)













# 6. İstifadəçinin girdiyi ədədin həm 7 həm 3 həm də 8-ə eyni anda 
# bölünüb bölünmədiyini istifadəçiyə bildirən kod yazın.




# reqem= int(input("reqem daxil edin : "))
# reqem=reqem%7==0
# reqem=reqem%3==0
# reqem=reqem%8==0


# print(reqem)