#1
name=str(input("Пожалуйста, введите своё имя"))
surname=str(input("Пожалуйста, введите свою фамилию"))
print(f"Hello {name} {surname}")

#2
days=int(input("Введите промежуток времени в днях"))
hours=days*24
minutes=days*1440
seconds=days*86400
print(f"В {days} днях {hours} часов, или {minutes} минут, или {seconds} секунд")

#3
line=input("Введите строку стихотворения:")
length=len(line)
print(f"Длина вашей строки {length}")
first=int(input("Введите начальную позицию:"))
last=int(input("Введите конечную позицию:"))
final=line[first-1:last]
print(f"Вот что получилось из вашей строки: {final}")