# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

# 1.
# a = int(input("1-sonni kiriting: "))
# b = int(input("2-sonni kiriting: "))
# print("Yig‘indi:", a + b)

# 2.
# print("Ayirmasi:", a - b)

# 3.
# print("Ko‘paytmasi:", a * b)

# 4.
# son = int(input("Son kiriting: "))
# print("5 ga bo‘lgandagi qoldiq:", son % 5)

# 5.
# print("Kvadrati:", son ** 2)
# print("Kubi:", son ** 3)

# 6.
# if a > b:
#     print("Katta son:", a)
# elif a < b:
#     print("Katta son:", b)
# else:
#     print("Ikkalasi teng.")

# 7.
# x = int(input("Son kiriting: "))
# if x > 0:
#     print("musbat son")
# elif x < 0:
#     print("manfiy son")
# else:
#     print("Nol")

# 8. Ikkita sonning teng yoki teng emasligini aniqlang.
# a=int(input("Son kiriting: "))
# b=int(input("2-son: "))
# print("Tengmi?", a == b)
# print("Teng emasmi?", a != b)

# 9. Foydalanuvchi kiritgan son 10 dan katta va 50 dan kichikligini tekshiring.
# a = int(input("Son kiriting: "))
# if 10 < a < 50:
#     print("10 dan katta va 50 dan kichik.")
# else:
#     print("Shartga mos emas.")

# 10. Uchta son oling va eng kattasini aniqlang.
# x1 = int(input("1-son: "))
# x2 = int(input("2-son: "))
# x3 = int(input("3-son: "))
# print("Eng katta son:", max(x1, x2, x3))
# print("Eng kichik son:", min(x1, x2, x3))
# ikkinchi usul
# if x1 > x2 and x1 > x3:
#     print("Eng katta son:", x1)
# elif x2 > x1 and x2 > x3:
#     print("Eng katta son:", x2)
# elif x3 > x1 and x3 > x2:
#     print("Eng katta son:", x3)
# else:
#     print("Ba'zilari teng.")

# 11. Foydalanuvchidan raqam oling va u juft yoki toq ekanligini toping.
# n = int(input("Son kiriting: "))
# if n % 2 == 0:
#     print("Juft son")
# else:
#     print("Toq son")

# # 12. Ikki sonning o‘rtacha qiymatini hisoblang.
# a = int(input("1-Son kiriting: "))
# b = int(input("2-son: "))
# print("O‘rtacha qiymat:", (a + b) / 2)
#
# # 13. Foydalanuvchidan ikkita son oling, ular teng bo‘lmasa, True chiqaring.
# a = int(input("1-Son kiriting: "))
# b = int(input("2-son: "))
# print("Teng emasmi? =>", a != b)

# # 14. Sonni 10 ga bo‘lgandagi butun qismini ekranga chiqaring.
# son = int(input("Son kiriting: "))
# print("10 ga bo‘lgandagi butun qism:", son // 10)

# 15. Foydalanuvchidan matn oling va u matnda “a” harfi borligini tekshiring.
# matn = input("Matn kiriting: ")
# print("'a' harfi bormi?", "a" in matn)

# 16. Ikki o‘zgaruvchining qiymatini joylarini almashtiring.
# a = int(input("1-Son kiriting: "))
# b = int(input("2-son: "))
# a, b = b, a
# print("Joylari almashtirildi:", a, b)

# 17. Sonning kvadrat ildizini toping (** operatori orqali).
# son=int(input("Son kiriting: "))
# print("Kvadrat ildiz:", son ** 0.5)

# 18. Foydalanuvchi kiritgan ikki sonning natijasi 100 ga teng yoki katta bo‘lsa, True chiqaring.
# a = int(input("1-Son kiriting: "))
# b = int(input("2-son: "))
# print("Yig‘indi >= 100:", (a + b) >= 100)

# 19. Foydalanuvchidan son oling, u 3 ga ham, 5 ga ham bo‘linishini tekshiring.
# a = int(input("Son kiriting: "))
# print("3 va 5 ga bo‘linadimi?", a % 3 == 0 and a % 5 == 0)

# 20. Sonning qiymatini 1 ga oshirish (qisqa operator).
# s = int(input("Son kiriting: "))
# s += 1
# print("1 ga oshirilgan:", s)

# 21. Sonni 2 ga kamaytirish (qisqa operator).
# s = int(input("Son kiriting: "))
# s -= 2
# print("2 ga kamaygan:", s)

# 22. Sonni 3 ga ko‘paytirish (qisqa operator).
# s = int(input("Son kiriting: "))
# s *= 3
# print("3 ga ko‘paygan:", s)

# 23. Sonni 4 ga bo‘lish (qisqa operator).
# s = int(input("Son kiriting: "))
# s /= 4
# print("4 ga bo‘lingan:", s)

# 24. Foydalanuvchidan matn oling, u bo‘sh emasligini “not” operatori bilan tekshiring.
# text = input("Matn kiriting (bo‘sh bo‘lmasin): ")
# print("Bo‘sh emasmi?", not (text == ""))

# 25. Berilgan ro‘yxatda 5 raqami borligini “in” operatori orqali tekshiring.
# lst = [1, 3, 5, 7, 9]
# print("5 ro‘yxatda bormi?", 5 in lst)

# 26. Berilgan ro‘yxatda 7 raqami yo‘qligini “not in” operatori orqali tekshiring.
# lst = [1, 3, 5, 8, 9]
# print("7 ro‘yxatda yo‘qmi?", 7 not in lst)

# 27. Ikkita ro‘yxat bir xil obyekt ekanligini “is” operatori bilan tekshiring.
# A = [1, 2, 3]
# B = A
# C = [1, 2, 3]
# print("A va B bir obyektmi?", A is B)
# print("A va C bir obyektmi?", A is C)
#
# A va B bir obyektmi? True
# A va C bir obyektmi? False

# 28. Foydalanuvchi kiritgan son 2 ning darajasi ekanligini tekshiring.
# num = int(input("Son kiriting: "))
#
# if num <= 0:
#     print("Bu son 2 ning darajasi emas.")
# else:
#     while num % 2 == 0:
#         num //= 2
#     if num == 1:
#         print("Ha, bu son 2 ning darajasi.")
#     else:
#         print("Yo‘q, bu son 2 ning darajasi emas.")


# 29. Berilgan sonning ikkilik ko‘rinishida faqat 1 bitlar sonini sanang.


# 30. Foydalanuvchi kiritgan son ustida barcha arifmetik operatorlarni ketma-ket sinab ko‘ring.
# a = int(input("1-son: "))
# b = int(input("2-son: "))
# print("Qo‘shish:", a + b)
# print("Ayirish:", a - b)
# print("Ko‘paytirish:", a * b)
# print("Bo‘lish:", a / b)
# print("Butun bo‘lish:", a // b)
# print("Qoldiq:", a % b)
# print("Darajaga oshirish:", a ** b)

# javob:
# 1-son: 16
# 2-son: 5
# Qo‘shish: 21
# Ayirish: 11
# Ko‘paytirish: 80
# Bo‘lish: 3.2
# Butun bo‘lish: 3
# Qoldiq: 1
# Darajaga oshirish: 1048576