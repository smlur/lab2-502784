#ANSII escapes

import time


#print("Hello World\n \\n gogogogo=========") #экранирование
#таблица юникод unicode ANSI
CSI = "\x1b[" #начало всех  префикс эскейп символов
RESET= f"{CSI}0m" #сброс
#print(f"{CSI}31m{CSI}47mHello World\b\b\\n gogogogo=========={RESET}")#фон и цвет
#print(f"{CSI}31;47mHello World\b\b\\n gogogogo=========={RESET}")#сокращенная версия

def loading():
    print("loading")
    for i in range(101):
        #печать с начала строки
        #flush мгновенная печать ирл(иначе ждет конца)
        print(f"{CSI}0G{i}%", end="", flush=True)
        time.sleep(0.1)
    
ZERO = f"{CSI}0G"
ERASE = f"{CSI}2K"


def draw_progressbar(numtasks, width):
    for task in range(1, 1+numtasks):
        for filled in range(width):
            bar = f"{'#' * filled}{'-'*(width - filled-1)}"
            print(f"{ZERO}{ERASE}Задача {task}/{numtasks} {bar}", end="", flush=True)
            time.sleep(0.1)


def draw_line(offset, length, color=220):
    offset_part = f'{" " * offset}'
    filed_part = f'{" " * length}'
    line = f'{offset_part}{CSI}48;5;{color}m{filed_part}{RESET}'
    print(line)


def draw_romb(heigth):
    center = heigth // 2
    offset = center
    print(center, offset)
    step = 1
    length = 1
    colors = range(16, 232)

    while True:
        for color in colors:
            for line in range(heigth):
                draw_line(offset, length, color)
                if line < center:
                    offset -= step
                    length += step*2
                else:
                    offset += step
                    length -= step*2
            print(f"{CSI}{heigth}A", end="", flush=True)
            print(f"{CSI}{offset}D", end="", flush=True)
            length = 1
            offset = center
            time.sleep(0.2)


if __name__ == '__main__':
    draw_romb(15)
#запустить функцию только если файл запускается как основной сценарий(не импорт)

