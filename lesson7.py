# # users = [
# #     {'name': 'Akif', 'username': 'a456', 'password': '1234', 'blocked': False},
# #     {'name': 'Senan', 'username': 'sm_ov', 'password': '5423s', 'blocked': False},
# #     {'name': 'Kamal', 'username': 'km123', 'password': '34-kk-325', 'blocked': True}
# # ]



# # # istifadəçi username səhv girərsə belə bir istifadəçi yoxdur deyin və
# # # şifrəni səhv girərsə şifrəniz yanlışdır deyin və
# # # əgər blok olunubsa siz daxil ola bilməzsiniz deyin və
# # # əgər hər şey qaydasındadırsa “filankes giriş etdiniz” deyin

# # username = input("Username: ")
# # password = input("Password: ")


# # result = None

# # for user in users:
# #     if user['username'] == username:
# #         result= user
# #         break

# # if result is None:
# #     print("Belə bir istifadəçi yoxdur")
# # elif result['password'] != password:
# #     print("Şifrəniz yanlışdır")
# # elif result['blocked']:
# #     print("Siz daxil ola bilməzsiniz")
# # else:
# #     print(f"{result['name']} giriş etdiniz")







# user = { 
#     'name': 'Elnur',
#     'height': 179,
#     'phone': {
#         'model': 'Iphone',
#     },
#     'orders': ['book', 'mouse', 'mousepad']
# }

# # 1. İstifadəçinin boyunu 1sm artırın


# user['height'] = user['height'] + 1


# # 2. Telefonun markasını dəyişərək Samsung edin


# user['phone']="Samsung"


# # 3. İstifadəçinin adını silin


# del user['name']
# # 4. İstifadəçinin ilk sifarişini silin


# del user['orders'][0]


# #     1. İstifadəçinin sifarişlərinin əvvəlinə ball əlavə edin

# user['orders'].insert(0, "ball")




# # 5. Sonuna headphones əlavə edin


# user['orders'].append('Headphones')



# print(user)



# 3. `info = ["Resul", "Serifov", 35]`
#     1. Yuxarıdakı arrayı dinamik olaraq `["Resul Serifov", 25]` vəziyyətinə gətirin


# info = ["Resul", "Serifov", 35]


# info = [info[0] + " " + info[1], 25]

# print(info)


# 4. Aşağıdakı datada məhsulların ad və qiymətləri qeyd olunmuşdur.
    
# shop = {
# 					"t-shirt" : 59.00,
# 					"jeans" : 75.00,
# 					"sweatshirt" : 60.00, 
# 					"shoes" : 124.99, 
# 					"jacket" : 154.90
# 				}

    
# 5. Dictionary əsasən istifadəçi sizə məhsul adı girəcək. Bu məhsulun mağazada olan qiymətini göstərən proqram hazırlayın.
# Girilən məhsul mağaza da olmadığı halda "None" qaytarın.



# product= input("Mehsuluin adi : ")
# price=shop.get(product)
# print(price)




# 6. Mağazaya yeni məhsullar və qiymətlərini əlavə edin.


# shop.setdefault("" , 20)
# print(shop)


# 7. Mağazada nə qədər məhsul olduğunu göstərin



# print(len(shop))



# 8. Məhsulların qiymətini 30% artırıb yeni qiymətləri mağazaya əlavə edin.



# for product in shop:
#     shop[product] = round(shop[product] * 1.3, 2)

# print(shop)




