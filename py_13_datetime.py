import datetime

date = datetime.date(2025, 1, 1)
today = datetime.date.today()

now = datetime.datetime.now()
now = now.strftime("%H:%M:%S %d-%m-%y")
print(now)

