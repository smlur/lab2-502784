import tkinter as tk


MSG_HEIGHT = 2 #2 символа высоты
PAD = 2 #otstup


def init_frames(root):
    #создаем главный фрейм
    frame_main = tk.Frame(root)
    frame_main.pack(fill=tk.BOTH, expand=True)
    #создание фреймов внутри главного окна
    input_frame = tk.Frame(frame_main)
    input_frame.pack(fill=tk.X, side=tk.BOTTOM)

    msg_frame = tk.Frame(frame_main)
    msg_frame.pack(side=tk.RIGHT)

    nickname_frame = tk.Frame(frame_main)
    nickname_frame.pack(fill=tk.X, side=tk.BOTTOM)

    lbl = tk.Label(frame_main,
             height=MSG_HEIGHT,
             text="New dialog")
    lbl.pack(side=tk.TOP)

    return frame_main, msg_frame, nickname_frame, input_frame


def init_input_frame(frame, frame_nickname, msg_frame):
    txt_entry = tk.Entry(frame)
    txt_entry.pack(fill=tk.X,
                   side=tk.LEFT,
                   expand=True)
    
    nick_label = tk.Label(frame_nickname,
                          text="NIckname")
    nick_label.pack(side=tk.LEFT)
    
    nick_entry = tk.Entry(frame_nickname)
    nick_entry.insert(0, "ANON")
    nick_entry.pack(side=tk.LEFT)

    def click(txt_entry):
        text = txt_entry.get()
        add_label(msg_frame, text)

    btn = tk.Button(frame, 
              text="Send!",
              command=lambda: click(txt_entry))
    btn.pack(side=tk.LEFT)


def add_label(frame, text):
    lbl = tk.Label(frame, 
                   height=MSG_HEIGHT,
                   background='#92c2f2',
                   text=text)
    lbl.pack(side=tk.TOP,
             padx=PAD,
             pady=PAD,
             anchor=tk.NE) #привязка к углу по компасу
    


def init_gui():
    #создаем окно
    root = tk.Tk()
    init_frames(root)
    frames = init_frames(root)
    input_frame = frames[3]
    nickname_frame = frames[2]
    msg_frame = frames[1]
    init_input_frame(input_frame, nickname_frame, msg_frame)
    return root



 
