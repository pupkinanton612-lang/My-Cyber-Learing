#!/usr/bin/env python3
import os

targets = ["google.com", "yandex.ru", "8.8.8.8", "127.0.0.1"]
with open("report.txt", "w") as f:
	f.write("=== ОТЧЕТ ПО БЕЗОПАСНОСТИ ===\n")
	for site in targets:
		print(f"Проверяю {site}...")
		response = os.system(f"ping -c 1 {site} > /dev/null 2>&1")
		if response == 0:
			status = f"[+] {site} - ДОСТУПЕН"
		else:
			status = f"[-] {site} - НЕДОСТУПЕН"
		print(status)
		f.write(status + "\n")
print("\n[!] Проверка завершена. Отчет сохранен в файл report.txt")

