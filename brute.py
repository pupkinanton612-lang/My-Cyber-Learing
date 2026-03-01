#!/usr/bin/env python3
password = input("Придумайте пароль для проверки:")
found = False
dictionary = ["qwerty", "123456", "admin", "ninja", "password", "god"]
print(f"\n=== Начинаю взлом пароля ... ===")

for word in dictionary:
	print(f"Пробую слово {word}")
	if word == password:
		print(f"\n[!!!] ПАРОЛЬ ВЗЛОМАН: {word}")
		found = True
		break
	else:
		print(f"\n[-] Пробую {word}..  НЕ ПОДОШЕЛ")
if not found:
	print("\n[?] Твой пароль слишком сложный, хорошая работа!")
