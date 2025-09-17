# import random                                                        #KENDİ YAZDIĞIM "DnD Zar" KODU

# gecerli_zarlar = [4, 6, 8, 10, 12, 20, 100]

# d20 = random.randint(1,20)
# d4 = random.randint(1,4)
# d6 = random.randint(1,6)
# d8 = random.randint(1,8)
# d10 = random.randint(1,10)
# d12 = random.randint(1,12)
# d100 = random.randint(1,100)

# x = int(input("Atmak İstediğiniz Zar? (4, 6, 8, 12, 20, 100) "))

# while True:

#     if x not in (20,4,6,8,10,12,100):
#          print("⚠ Geçersiz zar tipi! Sadece şu değerler geçerli: '4','6','8','10','12','20','100'")
#          break
#     if x == 20:
#         print(d20)
#         break
#     if x == 4:
#         print(d4)
#         break
#     if x == 6:
#         print(d6)
#         break   
#     if x == 8:
#         print(d8)
#         break
#     if x == 10:
#         print(d10)
#         break
#     if x == 12:
#         print(d12)
#         break
#     if x == 100:
#         print(d100)
#         break
    

                                                                     #ChatGPT ile yazdığım hali: 

import random

zar_tipleri = [4, 6, 8, 10, 12, 20, 100]

while True:
    x = int(input("Atmak İstediğiniz Zar? (4, 6, 8, 10, 12, 20, 100) - Çıkmak için 0: "))
    
    if x == 0:
        print("🎲 Oyun bitti.")
        break
    
    if x in zar_tipleri:
        print(f"🎲 {x}'lik zar sonucu: {random.randint(1, x)}")
    else:
        print("⚠ Geçersiz zar tipi! Sadece şu değerler geçerli:", zar_tipleri)