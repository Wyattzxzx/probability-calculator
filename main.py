import tkinter as tk
from tkinter import messagebox
import random


WIDTH = 1366
HEIGHT = 768
BG_COLOR = "#12141C"
PANEL_COLOR = "#1C202B"
BUTTON_COLOR = "#292F3D"
TEXT_COLOR = "#FFFFFF"
ACCENT_COLOR = "#8B7CFF"

root = tk.Tk()
root.title("Probability Lab")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.resizable(False, False)
root.configure(bg=BG_COLOR)

def coin_experiment(trials_entry, result_label):
    try:
        trials = int(trials_entry.get())
        if trials <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror(
            "Ошибка",
            "Введите целое число больше нуля!"
        )
        return
    
    results = [random.choice(["Орёл", "Решка"])
               for _ in range(trials)]
    heads = results.count("Орёл")
    tails = results.count("Решка")
    heads_percent = heads / trials * 100
    tails_percent = tails / trials * 100
    result_text = (
        f"Количество испытаний: {trials}\n\n"
        f"ОРЁЛ\n"
        f"Выпало: {heads}\n"
        f"Вероятность: {heads_percent:.2f}%\n\n"
        f"РЕШКА\n"
        f"Выпало: {tails}\n"
        f"Вероятность: {tails_percent:.2f}%\n\n"
        f"Теоретическая вероятность:\n"
        f"Орёл — 50%\n"
        f"Решка — 50%"
    )
    result_label.config(text=result_text)


# Открытие окна эксперимента
def open_experiment(name):

    window = tk.Toplevel(root)
    window.title(name)
    window.geometry("500x600")
    window.resizable(False, False)
    window.configure(bg=BG_COLOR)
    title = tk.Label(
        window,
        text=name,
        font=("Arial", 23, "bold"),
        fg=ACCENT_COLOR,
        bg=BG_COLOR
    )
    title.pack(pady=25)
    description = tk.Label(
        window,
        text="Настройте параметры эксперимента",
        font=("Arial", 12),
        fg=TEXT_COLOR,
        bg=BG_COLOR
    )
    description.pack(pady=10)
    trials_label = tk.Label(
        window,
        text="Количество испытаний:",
        font=("Arial", 12),
        fg=TEXT_COLOR,
        bg=BG_COLOR
    )
    trials_label.pack(pady=(15, 5))
    trials_entry = tk.Entry(
        window,
        font=("Arial", 14),
        justify="center",
        width=15
    )
    trials_entry.insert(0, "1000")
    trials_entry.pack(pady=10)
    if name == "Монета":
        start_command = lambda: coin_experiment(
        trials_entry,
        result_label
        )
    else:
        start_command = lambda: messagebox.showinfo(
            "Скоро",
            "Этот эксперимент будет добавлен на следующих этапах!"
        )
    start_button = tk.Button(
        window,
        text="Запустить эксперимент",
        font=("Arial", 12, "bold"),
        fg=TEXT_COLOR,
        bg=ACCENT_COLOR,
        activebackground="#7060E8",
        relief="flat",
        width=25,
        height=2,
        command=start_command
    )
    start_button.pack(pady=20)
    result_label = tk.Label(
        window,
        text="Здесь появятся результаты эксперимента",
        font=("Arial", 12),
        fg=TEXT_COLOR,
        bg=PANEL_COLOR,
        justify="left",
        padx=20,
        pady=15
    )
    result_label.pack(pady=15, fill="x", padx=25)

title = tk.Label(
    root,
    text="PROBABILITY LAB",
    font=("Arial", 28, "bold"),
    fg=ACCENT_COLOR,
    bg=BG_COLOR
)
title.pack(pady=(35, 5))

subtitle = tk.Label(
    root,
    text="Лаборатория случайных событий",
    font=("Arial", 13),
    fg=TEXT_COLOR,
    bg=BG_COLOR
)
subtitle.pack(pady=(0, 25))

menu_frame = tk.Frame(
    root,
    bg=PANEL_COLOR,
    padx=30,
    pady=25
)
menu_frame.pack()

experiments = [
    "Монета",
    "Игральный кубик",
    "Цветные шары",
    "Игральные карты",
    "Случайное число",
    "Колесо фортуны"
]

for experiment in experiments:
    button = tk.Button(
        menu_frame,
        text=experiment,
        font=("Arial", 14),
        fg=TEXT_COLOR,
        bg=BUTTON_COLOR,
        activebackground=ACCENT_COLOR,
        activeforeground=TEXT_COLOR,
        relief="flat",
        width=30,
        height=2,
        cursor="hand2",
        command=lambda name=experiment: open_experiment(name)
    )
    button.pack(pady=7)

root.mainloop()