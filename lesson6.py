# for i in range(100_000, 0, -1):
#     if i%9999==0:
#         print(i)
#         break


alfa = " Men her gun pyhton ourenirem"
cix = "aeiouəıöü"
lats = ""

for i in alfa:
    if i.lower() not in cix:
        lats += i

print(lats)

