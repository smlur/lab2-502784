import sys

RESET = "\033[0m"

def draw_flag():
    # Выводим всё в одной строке с переносами
    print(f"Флаг Польши\n\033[47m{' ' * 10}{RESET}\n\033[41m{' ' * 10}{RESET}\n", flush=True)

def draw_art():
    art_lines = []
    for i in range(5):
        if i % 2 == 0:
            art_lines.append(f"\033[100m{' ' * 15}{RESET}", flush=True)
        else:
            if i == 1:
                art_lines.append(f"\033[107m{' ' * 7}\033[100m \033[107m{' ' * 7}{RESET}", flush=True)
            else:
                art_lines.append(f"\033[107m{' ' * 3}\033[100m \033[107m{' ' * 7}\033[100m \033[107m{' ' * 3}{RESET}", flush=True)
    print('\n'.join(art_lines) + '\n')

if __name__ == '__main__':
    # Принудительно сбрасываем буфер в начале
    sys.stdout.flush()
    draw_flag()
    draw_art()
    # Остальные функции...