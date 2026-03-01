#!/usr/bin/env python3
import datetime
import getpass
user = getpass.getuser()
now = datetime.datetime.now()
print(f"Привет, {user}!")
print(f"Сегодня: {now.strftime('%d-%m-%Y %H-%M-%S')}!")
