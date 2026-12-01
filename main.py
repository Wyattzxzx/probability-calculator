import tkinter as tk
from tkinter import messagebox
import random
import math


# Основные настройки приложения
WIDTH = 1366
HEIGHT = 768

BG_COLOR = "#12141C"
PANEL_COLOR = "#1C202B"
BUTTON_COLOR = "#292F3D"
TEXT_COLOR = "#FFFFFF"
MUTED_COLOR = "#B8BDCC"
ACCENT_COLOR = "#8B7CFF"
BAR_COLOR = "#8B7CFF"
THEORY_COLOR = "#45C4B0"

# Теоретические исходы и вероятности для каждого эксперимента
EXPERIMENTS = {
    "Монета": {
        "outcomes": ["Орёл", "Решка"],
        "probabilities": [0.5, 0.5],
        "description": "Подбрасывание монеты с двумя равновероятными сторонами."
    },
    "Игральный кубик": {
        "outcomes": ["1", "2", "3", "4", "5", "6"],
        "probabilities": [1 / 6] * 6,
        "description": "Бросок правильного шестигранного игрального кубика."
    },
    "Цветные шары": {
        "outcomes": ["Красный", "Синий", "Зелёный"],
        "probabilities": [0.5, 0.3, 0.2],
        "description": "В наборе 5 красных, 3 синих и 2 зелёных шара. После извлечения шар возвращается."
    },
    "Игральные карты": {
        "outcomes": ["Черви", "Бубны", "Трефы", "Пики"],
        "probabilities": [0.25] * 4,
        "description": "Выбор масти из стандартной колоды. После каждого выбора карта возвращается."
    },
    "Случайное число": {
        "outcomes": [str(number) for number in range(1, 11)],
        "probabilities": [0.1] * 10,
        "description": "Генерация равновероятного целого числа от 1 до 10."
    },
    "Колесо фортуны": {
        "outcomes": [f"Сектор {number}" for number in range(1, 7)],
        "probabilities": [1 / 6] * 6,
        "description": "Вращение колеса с шестью одинаковыми по размеру секторами."
    }
}


# Рисование граней игрального кубика
def draw_die(canvas, value, center_x, center_y, size):
    x1 = center_x - size / 2
    y1 = center_y - size / 2
    x2 = center_x + size / 2
    y2 = center_y + size / 2

    canvas.create_rectangle(
        x1, y1, x2, y2,
        fill="#F4F1FF", outline="#C9C1FF", width=3
    )

    positions = {
        1: [(0.5, 0.5)],
        2: [(0.25, 0.25), (0.75, 0.75)],
        3: [(0.25, 0.25), (0.5, 0.5), (0.75, 0.75)],
        4: [(0.25, 0.25), (0.75, 0.25),
            (0.25, 0.75), (0.75, 0.75)],
        5: [(0.25, 0.25), (0.75, 0.25), (0.5, 0.5),
            (0.25, 0.75), (0.75, 0.75)],
        6: [(0.25, 0.22), (0.75, 0.22),
            (0.25, 0.5), (0.75, 0.5),
            (0.25, 0.78), (0.75, 0.78)]
    }

    pip_radius = size * 0.065
    for px, py in positions.get(value, []):
        cx = x1 + size * px
        cy = y1 + size * py
        canvas.create_oval(
            cx - pip_radius, cy - pip_radius,
            cx + pip_radius, cy + pip_radius,
            fill="#29243D", outline=""
        )


# Рисование одного результата эксперимента
def draw_snapshot(canvas, name, outcome, center_x, center_y, scale=1):
    if name == "Игральный кубик":
        draw_die(canvas, int(outcome), center_x, center_y, 76 * scale)

    elif name == "Монета":
        radius = 37 * scale
        canvas.create_oval(
            center_x - radius, center_y - radius,
            center_x + radius, center_y + radius,
            fill="#D9A441", outline="#FFE29A", width=4
        )
        inner = radius * 0.78
        canvas.create_oval(
            center_x - inner, center_y - inner,
            center_x + inner, center_y + inner,
            outline="#A66D22", width=3
        )
        canvas.create_text(
            center_x, center_y, text=outcome,
            fill="#39240B", font=("Arial", 12, "bold")
        )

    elif name == "Цветные шары":
        colors = {
            "Красный": "#E65B66",
            "Синий": "#548DEB",
            "Зелёный": "#48B98C"
        }
        radius = 35 * scale
        color = colors[outcome]
        canvas.create_oval(
            center_x - radius, center_y - radius,
            center_x + radius, center_y + radius,
            fill=color, outline="#FFFFFF", width=3
        )
        canvas.create_oval(
            center_x - radius * 0.48, center_y - radius * 0.58,
            center_x - radius * 0.12, center_y - radius * 0.22,
            fill="#FFFFFF", outline=""
        )

    elif name == "Игральные карты":
        suits = {
            "Черви": ("♥", "#E34F66"),
            "Бубны": ("♦", "#E34F66"),
            "Трефы": ("♣", "#29243D"),
            "Пики": ("♠", "#29243D")
        }
        symbol, color = suits[outcome]
        card_w, card_h = 62 * scale, 88 * scale
        canvas.create_rectangle(
            center_x - card_w / 2, center_y - card_h / 2,
            center_x + card_w / 2, center_y + card_h / 2,
            fill="#F4F1FF", outline=ACCENT_COLOR, width=3
        )
        canvas.create_text(
            center_x, center_y, text=symbol,
            fill=color, font=("Arial", 34, "bold")
        )

    elif name == "Случайное число":
        box = 82 * scale
        canvas.create_rectangle(
            center_x - box / 2, center_y - box / 2,
            center_x + box / 2, center_y + box / 2,
            fill=BG_COLOR, outline=ACCENT_COLOR, width=4
        )
        canvas.create_text(
            center_x, center_y, text=outcome,
            fill=TEXT_COLOR, font=("Arial", 32, "bold")
        )

    elif name == "Колесо фортуны":
        colors = ["#8B7CFF", "#45C4B0", "#E6A64C",
                  "#E36B82", "#548DEB", "#A77BEA"]
        diameter = 104 * scale
        x1, y1 = center_x - diameter / 2, center_y - diameter / 2
        x2, y2 = center_x + diameter / 2, center_y + diameter / 2
        selected = int(outcome.split()[-1]) - 1

        for index, color in enumerate(colors):
            canvas.create_arc(
                x1, y1, x2, y2,
                start=index * 60, extent=60,
                fill=color,
                outline="#FFFFFF" if index == selected else BG_COLOR,
                width=4 if index == selected else 1
            )
        canvas.create_oval(
            center_x - 8 * scale, center_y - 8 * scale,
            center_x + 8 * scale, center_y + 8 * scale,
            fill="#F4F1FF", outline=""
        )


# Отображение первого и последнего результатов
def draw_experiment_visual(canvas, name, first_outcome=None, last_outcome=None):
    canvas.delete("all")
    width = max(canvas.winfo_width(), 420)
    height = max(canvas.winfo_height(), 150)
    center_y = height * 0.58

    if first_outcome is None:
        canvas.create_text(
            width / 2, height / 2,
            text="Здесь появятся первый и последний результаты",
            fill=MUTED_COLOR, font=("Arial", 10)
        )
        return

    if last_outcome is None:
        canvas.create_text(
            width / 2, 24, text="Результат эксперимента",
            fill=ACCENT_COLOR, font=("Arial", 10, "bold")
        )
        draw_snapshot(canvas, name, first_outcome, width / 2, center_y)
        return

    left_x = width * 0.28
    right_x = width * 0.72

    canvas.create_text(
        left_x, 24, text="Первый результат эксперимента",
        fill=ACCENT_COLOR, font=("Arial", 10, "bold")
    )
    canvas.create_text(
        right_x, 24, text="Последний результат эксперимента",
        fill=ACCENT_COLOR, font=("Arial", 10, "bold")
    )
    draw_snapshot(canvas, name, first_outcome, left_x, center_y, 0.9)
    draw_snapshot(canvas, name, last_outcome, right_x, center_y, 0.9)


# Построение диаграммы экспериментальных и теоретических вероятностей
def draw_chart(canvas, outcomes, counts, probabilities, trials):
    canvas.delete("all")

    width = max(canvas.winfo_width(), 450)
    height = max(canvas.winfo_height(), 160)

    left = 112
    right = 48
    top = 27
    bottom = 8
    usable_width = max(width - left - right, 100)
    row_height = max(15, (height - top - bottom) / len(outcomes))

    canvas.create_rectangle(12, 9, 23, 18, fill=BAR_COLOR, outline="")
    canvas.create_text(
        29, 13, text="Эксперимент", anchor="w",
        fill=TEXT_COLOR, font=("Arial", 8)
    )
    canvas.create_rectangle(132, 9, 143, 18, fill=THEORY_COLOR, outline="")
    canvas.create_text(
        149, 13, text="Теория", anchor="w",
        fill=TEXT_COLOR, font=("Arial", 8)
    )

    for index, (outcome, count, probability) in enumerate(
        zip(outcomes, counts, probabilities)
    ):
        y = top + index * row_height + row_height / 2
        actual_percent = count / trials * 100
        theoretical_percent = probability * 100

        canvas.create_text(
            left - 8, y, text=outcome, anchor="e",
            fill=TEXT_COLOR, font=("Arial", 8)
        )

        actual_width = usable_width * actual_percent / 100
        theory_width = usable_width * theoretical_percent / 100

        canvas.create_rectangle(
            left, y - 6, left + actual_width, y - 1,
            fill=BAR_COLOR, outline=""
        )
        canvas.create_rectangle(
            left, y + 2, left + theory_width, y + 7,
            fill=THEORY_COLOR, outline=""
        )

        canvas.create_text(
            min(left + actual_width + 4, width - 35),
            y - 4, text=f"{actual_percent:.1f}%",
            anchor="w", fill=MUTED_COLOR, font=("Arial", 8)
        )


# Проведение испытаний и обновление результатов
def run_and_store(name, trials_entry, result_label, chart_canvas,
                  chart_data, visual_canvas):
    try:
        trials = int(trials_entry.get())
        if trials <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Ошибка", "Введите целое число больше нуля!")
        return

    experiment = EXPERIMENTS[name]
    outcomes = experiment["outcomes"]
    probabilities = experiment["probabilities"]

    results = random.choices(outcomes, weights=probabilities, k=trials)
    counts = [results.count(outcome) for outcome in outcomes]

    lines = [f"Количество испытаний: {trials}", "", "РЕЗУЛЬТАТЫ:"]
    for outcome, count, probability in zip(outcomes, counts, probabilities):
        actual_percent = count / trials * 100
        theoretical_percent = probability * 100
        lines.append(
            f"{outcome}: {count} | Эксперимент: {actual_percent:.2f}%"
            f" | Теория: {theoretical_percent:.2f}%"
        )

    result_label.config(text="\n".join(lines))
    chart_data["values"] = (outcomes, counts, probabilities, trials)
    draw_chart(chart_canvas, outcomes, counts, probabilities, trials)

    first_outcome = results[0]
    last_outcome = results[-1]

    # При одном испытании показываем только один результат
    visual_canvas.visual_data = {
        "first": first_outcome,
        "last": None if trials == 1 else last_outcome
    }
    visual_canvas.visual_single = (trials == 1)
    draw_experiment_visual(
        visual_canvas, name, first_outcome,
        None if trials == 1 else last_outcome
    )


# Обновление диаграммы при изменении размеров окна
def redraw_chart(event, chart_canvas, chart_data):
    if chart_data["values"] is None:
        return
    outcomes, counts, probabilities, trials = chart_data["values"]
    draw_chart(chart_canvas, outcomes, counts, probabilities, trials)


# Создание окна выбранного эксперимента
def open_experiment(name):
    window = tk.Toplevel(root)
    window.title(name)
    window.geometry("860x900")
    window.minsize(760, 820)
    window.configure(bg=BG_COLOR)

    # Название и описание эксперимента
    tk.Label(
        window, text=name, font=("Arial", 22, "bold"),
        fg=ACCENT_COLOR, bg=BG_COLOR
    ).pack(pady=(12, 3))

    tk.Label(
        window, text=EXPERIMENTS[name]["description"],
        font=("Arial", 9), fg=MUTED_COLOR, bg=BG_COLOR,
        wraplength=790, justify="center"
    ).pack(padx=22, pady=(0, 5))

    # Поле для количества испытаний
    tk.Label(
        window, text="Количество испытаний:",
        font=("Arial", 10), fg=TEXT_COLOR, bg=BG_COLOR
    ).pack(pady=(3, 2))

    trials_entry = tk.Entry(
        window, font=("Arial", 12), justify="center",
        width=15, relief="flat"
    )
    trials_entry.insert(0, "1000")
    trials_entry.pack(ipady=4, pady=(0, 7))

    # Иллюстрация первого и последнего результата
    visual_canvas = tk.Canvas(
        window, height=180, bg=PANEL_COLOR, highlightthickness=0
    )
    visual_canvas.pack(fill="x", padx=22, pady=(3, 7))
    visual_canvas.visual_single = False
    visual_canvas.bind(
        "<Configure>",
        lambda event: redraw_visual_from_state(visual_canvas, name)
    )
    visual_canvas.visual_data = {"first": None, "last": None}
    window.after_idle(
        lambda: draw_experiment_visual(visual_canvas, name)
    )

    # Текстовые результаты эксперимента
    result_label = tk.Label(
        window,
        text="Здесь появятся результаты эксперимента",
        font=("Arial", 9), fg=TEXT_COLOR, bg=PANEL_COLOR,
        justify="left", anchor="w", padx=13, pady=8,
        wraplength=800
    )
    result_label.pack(fill="x", padx=22, pady=(2, 6))

    # Диаграмма сравнения вероятностей
    tk.Label(
        window,
        text="Экспериментальная и теоретическая вероятность",
        font=("Arial", 9, "bold"), fg=TEXT_COLOR, bg=BG_COLOR
    ).pack(pady=(2, 3))

    chart_canvas = tk.Canvas(
        window, height=220, bg=PANEL_COLOR, highlightthickness=0
    )
    chart_canvas.pack(fill="x", padx=22, pady=(0, 5))

    chart_data = {"values": None}
    chart_canvas.bind(
        "<Configure>",
        lambda event: redraw_chart(event, chart_canvas, chart_data)
    )

    # Кнопка остаётся внизу и не сжимается диаграммой
    tk.Button(
        window,
        text="Повторить эксперимент",
        font=("Arial", 11, "bold"),
        fg=TEXT_COLOR, bg=ACCENT_COLOR,
        activebackground="#7060E8",
        activeforeground=TEXT_COLOR,
        relief="flat", bd=0,
        width=25, height=2,
        cursor="hand2",
        command=lambda: run_and_store(
            name, trials_entry, result_label, chart_canvas,
            chart_data, visual_canvas
        )
    ).pack(pady=(5, 12), ipadx=6)


# Перерисовка иллюстраций при изменении размеров окна
def redraw_visual_from_state(canvas, name):
    data = getattr(canvas, "visual_data", {"first": None, "last": None})
    canvas.visual_single = data["last"] is None and data["first"] is not None
    draw_experiment_visual(canvas, name, data["first"], data["last"])


# Создание главного окна приложения
root = tk.Tk()
root.title("Probability Lab")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.resizable(False, False)
root.configure(bg=BG_COLOR)

# Заголовок главного окна
tk.Label(
    root, text="PROBABILITY LAB",
    font=("Arial", 28, "bold"),
    fg=ACCENT_COLOR, bg=BG_COLOR
).pack(pady=(35, 5))

tk.Label(
    root, text="Лаборатория случайных событий",
    font=("Arial", 13), fg=TEXT_COLOR, bg=BG_COLOR
).pack(pady=(0, 25))

# Главное меню экспериментов
menu_frame = tk.Frame(root, bg=PANEL_COLOR, padx=30, pady=25)
menu_frame.pack()

for experiment in EXPERIMENTS:
    tk.Button(
        menu_frame,
        text=experiment,
        font=("Arial", 14),
        fg=TEXT_COLOR, bg=BUTTON_COLOR,
        activebackground=ACCENT_COLOR,
        activeforeground=TEXT_COLOR,
        relief="flat", bd=0,
        width=30, height=2,
        cursor="hand2",
        command=lambda selected=experiment: open_experiment(selected)
    ).pack(pady=7)

# Запуск главного цикла приложения
root.mainloop()