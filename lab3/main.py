import tkinter as tk
import random
from pygame import mixer 


# Функция включения музыки в плеере
def play_music():
    mixer.init()
    #загружаем музыку
    mixer.music.load("cozy.mp3")
    #зацикиваем ее
    mixer.music.play(-1)

def create_string():
    parts = ['', '', '']
    part1 = ""
    part2 = ""
    part3 = ""
    for _ in range(4):
        part1 += random.choice("0123456789QWERTYUIOPASDFGHJKLZXCVBNM")
    for _ in range(4):
        part2 += random.choice("0123456789QWERTYUIOPASDFGHJKLZXCVBNM")
    for _ in range(4):
        part3 += random.choice("0123456789QWERTYUIOPASDFGHJKLZXCVBNM")
    result = f"{part1}-{part2}-{part3}"
    if all(sum(ord(i) for i in j) < 300 for j in result.split("-")):
        return result
    return create_string()


def create_string_alt():
    parts = []
    for _ in range(3):
        part = ""
        for _ in range(4):
            part += random.choice("0123456789QWERTYUIOPASDFGHJKLZXCVBNM")
        parts.append(part)
    
    result = '-'.join(parts)
    if all(sum(ord(i) for i in j) < 300 for j in result.split("-")):
        return result
    return create_string_alt()

def init_frames(root):
    frame_main = tk.Frame(root, bg="")
    frame_main.pack(fill=tk.BOTH, expand=True)

    bg = tk.PhotoImage(file="4.png") # задний фон

    canva = tk.Canvas(frame_main, width=700, height=400, highlightthickness=0)
    canva.create_image(0, 0, anchor=tk.NW, image=bg)
    canva.image = bg # чтобы картинка после выхода из функции оставалась 
    canva.place(x=0, y=0, relwidth=1, relheight=1)


    but = tk.Button(frame_main, 
                    text="Создать код",
                    bg="black",
                    fg="white",
                    font=("Arial", 14),
                    command=lambda: animation(canva))
    but.place(relx=0.5, rely=0.5, anchor='center')  



def animation(canva):
    # Очищаем предыдущую анимацию
    canva.delete("all")

    image_ = tk.PhotoImage(file="4.png")
    canva.create_image(0, 0, anchor=tk.NW, image=image_)
    canva.image = image_

    text_id = canva.create_text(350, 350,  # центр Canvas
                               text=create_string_alt(),
                               font=("Courier", 24),
                               fill='black')
    
    # Создаем прямоугольники для анимации
    r1 = canva.create_rectangle(0,0,50,400, fill="red") 
    r2 = canva.create_rectangle(50,0,100,400, fill="orange") 
    r3 = canva.create_rectangle(100,0,150,400, fill="yellow") 
    r4 = canva.create_rectangle(150,0,200,400, fill="green") 
    r5 = canva.create_rectangle(200,0,250,400, fill="cyan") 
    r6 = canva.create_rectangle(250,0,300,400, fill="blue") 
    r7 = canva.create_rectangle(300,0,350,400, fill="purple")

    r11 = canva.create_rectangle(350,0,400,400, fill="red") 
    r22 = canva.create_rectangle(400,0,450,400, fill="orange") 
    r33 = canva.create_rectangle(450,0,500,400, fill="yellow") 
    r44 = canva.create_rectangle(500,0,550,400, fill="green") 
    r55 = canva.create_rectangle(550,0,600,400, fill="cyan") 
    r66 = canva.create_rectangle(600,0,650,400, fill="blue") 
    r77 = canva.create_rectangle(650,0,700,400, fill="purple")

    for i in [r1, r2, r3, r4, r5, r6, r7,
              r11, r22, r33, r44, r55, r66, r77]:
        canva.tag_raise(i)

    # Запускаем анимацию
    move_up(canva, r1, 1)
    move_up(canva, r3, 1)
    move_up(canva, r5, 1)
    move_up(canva, r7, 1)
    move_up(canva, r22, 1)
    move_up(canva, r44, 1)
    move_up(canva, r66, 1)

    move_down(canva, r2, 1)
    move_down(canva, r4, 1)
    move_down(canva, r6, 1)
    move_down(canva, r11, 1)
    move_down(canva, r33, 1)
    move_down(canva, r55, 1)
    move_down(canva, r77, 1)


def move_up(canva, r, x):
    canva.move(r, 0, -10)
    if x <= 100:
        canva.after(50, lambda: move_up(canva, r, x+1))

def move_down(canva, r, x):
    canva.move(r, 0, 10)
    if x <= 100:
        canva.after(50, lambda: move_down(canva, r, x+1))

def init_gui():
    # Создаем окно
    root = tk.Tk()
    root.title("Создание ключей онлайн бесплатно без смс и регистрации")
    root.geometry("700x400+400+200")
    init_frames(root)
    play_music()
    return root


if __name__ == "__main__":
    root = init_gui()
    root.mainloop()