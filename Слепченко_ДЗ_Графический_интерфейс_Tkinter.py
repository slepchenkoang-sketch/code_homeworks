#1 Создайте приложение "Счетчик кликов". Приложение должно содержать кнопку и метку, отображающую количество нажатий на кнопку. При каждом нажатии на кнопку значение счетчика должно увеличиваться на 1.
from tkinter import *
 
# переменная для хранения количества нажатий
count = 0
 

def click():
    global count            # меняем переменную, объявленную вне функции
    count = count + 1       # увеличиваем счётчик на 1
    label.config(text="Количество нажатий: " + str(count))  # ещё раз обновляем
 
 
window = Tk() #делаем главное окно
window.title("Счётчик кликов")
window.geometry("320x180")

label = Label(window, text="Количество нажатий: 0", font=("Arial", 14)) #делаем сам счётчик кол-ва
label.pack(pady=25)
 
# делаем кнопку, по нажатию запускается функция click
button = Button(window, text="Нажми меня!", font=("Arial", 12), command=click)
button.pack()

window.mainloop()


#2 Создайте приложение "Конвертер температур". Приложение должно позволять пользователю вводить значение температуры в градусах Цельсия и конвертировать его в градусы Фаренгейта. Результат конвертации должен отображаться на экране.
from tkinter import *
 
def convert():
    text = entry.get()                 # получаем текст из поля ввода
    text = text.replace(",", ".")      # разрешаем вводить дробные числа через запятую
    try:
        celsius = float(text)          # превращаем строку в число
        fahrenheit = celsius * 9 / 5 + 32   # формула перевода из гугл джемини
        result_label.config(text=str(round(fahrenheit, 2)) + " °F")
    except ValueError:
        # если ввели не число, показываем сообщение об ошибке
        result_label.config(text="Введите число!")
 
 
window = Tk()  #основное окно
window.title("Конвертер температур")
window.geometry("340x260")
 

frame = Frame(window) #контйенер для виджетов
frame.pack(pady=20)
 

input_label = Label(frame, text="Температура в °C:", font=("Arial", 12)) 
input_label.pack()

entry = Entry(frame, font=("Arial", 14), width=12, justify="center") #строка ввода
entry.pack(pady=8)
 

button = Button(frame, text="Конвертировать", command=convert) #кнопка для запуска конвертации
button.pack(pady=8)
 
result_label = Label(frame, text="Здесь будет результат")
result_label.pack(pady=12)
 
window.mainloop()
 