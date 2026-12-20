## For Practice

# 1. `ferma = ['at', 'qoyun', 'inek', 'at', 'inek', 'qoyun', 'at', 'at', 'keci']` 
# şəklində fermaya sahib bir fermer bizdən bəzi köməkliklər istəyir.
# Fermerə kömək etmək üçün aşağıdakı tapşırıqları yerinə yetirin.
  
# ------------------------------------

# ferma = ['at', 'qoyun', 'inek', 'at', 'inek', 'qoyun', 'at', 'at', 'keci']

# ------------------------------------

# 1. Fermada keçinin sırasını tapın


# print(ferma.index("keci"))



# 2. Fermadakı heyvanları ad sırasına görə sıralayın

       
# ferma.sort()
# print(ferma)


# 3. Fermadan bir at çıxarıb, ən sağdan bir toyuq əlavə edin

# ferma.pop(0)
# ferma.append("TOYUQ")
# print(ferma)




# 4. Ən soldan bir keci əlavə edin


# ferma.insert(0,"KECI")
# print(ferma)



# 5. Fermanın yarısını dinamik bir şəkildə silin


# half = len(ferma) // 2
# del ferma[:half]

# print(ferma)

  






# 2. Yeni gələn `['at', 'qoyun', 'inek', 'inek', 'qoyun']` heyvanları fermaya əlavə edin


# ------------------------------------
  

# ferma=['at', 'qoyun', 'inek', 'inek', 'qoyun']


# ------------------------------------



# 1. Fermadakı heyvanları 3 qatına çıxarın

# ferma = ferma * 3
# print(ferma)


# 2. Fermadakı heyvanları tərsinə sıralayın

# ferma.reverse()
# print(ferma)


# 3. Fermadakı ineklerin sayının ümumi fermanın neçə faizi olduğunu tapın

# inek=ferma.index("inek")
# umumi_say=ferma.__len__()
# resul=inek/umumi_say*100

# print(f"INEKLER fermanin {resul}% -ni teskil edir")

# 4. Oxşar fermadan istəyən basqa bir fermerə fermamızın kopyasını verin

# ferma2 = ferma.copy()

# 5. Fermada təmir işi getməlidi, heyvanları çölə çıxarmaq üçün fermanı təmizləyin



# ferma.clear()
# print(ferma)   


