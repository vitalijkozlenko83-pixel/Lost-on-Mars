import customtkinter as ctk
from PIL import Image
import pygame
import game
import os

# шлях до папки
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# запуск музики
pygame.mixer.init()


# гучність
def update_volume(value):
    pygame.mixer.music.set_volume(float(value))


# головна музика
pygame.mixer.music.load(os.path.join(BASE_DIR, "mainsong2.mp3"))
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)


# головне вікно
window = ctk.CTk()
window.title("Lost on Mars")
window.geometry("1600x800")
window.resizable(False, False)

# іконка
window.iconbitmap(os.path.join(BASE_DIR, "mars.ico"))


# фон
image = Image.open(os.path.join(BASE_DIR, "stars.png"))
image_ctk = ctk.CTkImage(
    light_image=image,
    size=(1600, 800)
)

bg_label = ctk.CTkLabel(
    window,
    image=image_ctk,
    text=""
)
bg_label.pack()


# планета
mars_img = Image.open(os.path.join(BASE_DIR, "marsphotoedited.png"))
mars_ctk = ctk.CTkImage(
    light_image=mars_img,
    size=(716, 716)
)

mars_label = ctk.CTkLabel(
    window,
    image=mars_ctk,
    text="",
    fg_color="#000000"
)
mars_label.place(x=-128, y=300)


# назва гри
title_img = Image.open(os.path.join(BASE_DIR, "ttitlee.png"))
title_ctk = ctk.CTkImage(
    light_image=title_img,
    size=(614, 263)
)

title_label = ctk.CTkLabel(
    window,
    image=title_ctk,
    text="",
    fg_color="#000000"
)
title_label.place(
    relx=0.5,
    rely=0.4,
    anchor="center"
)


# астронавт
astronaut_img = Image.open(os.path.join(BASE_DIR, "astro (2).png"))
astronaut_ctk = ctk.CTkImage(
    light_image=astronaut_img,
    size=(502, 273)
)

astronaut_label = ctk.CTkLabel(
    window,
    image=astronaut_ctk,
    text="",
    fg_color="#000000"
)
astronaut_label.place(
    x=1100,
    y=680,
    anchor="sw"
)


# лінія під назвою
line_border = ctk.CTkFrame(
    window,
    width=560,
    height=14,
    fg_color="#a32e07",
    bg_color="#000000"
)
line_border.place(
    relx=0.5,
    rely=0.58,
    anchor="center"
)

# внутрішня лінія
line = ctk.CTkFrame(
    window,
    width=550,
    height=8,
    fg_color="#ed601f"
)
line.place(
    relx=0.5,
    rely=0.58,
    anchor="center"
)


# старт гри
def start_game():
    window.destroy()
    game.run_game()


# меню налаштувань
def settings_game():
    settings = ctk.CTkToplevel(window)
    settings.title("Налаштування")
    settings.geometry("600x400")
    settings.resizable(False, False)

    # фон налаштувань
    settingsbg = Image.open(os.path.join(BASE_DIR, "stars.png"))
    settingsbg_ctk = ctk.CTkImage(
        light_image=settingsbg,
        size=(600, 400)
    )

    set_label = ctk.CTkLabel(
        settings,
        image=settingsbg_ctk,
        text=""
    )
    set_label.place(x=0, y=0)

    # заголовок
    ctk.CTkLabel(
        settings,
        text="НАЛАШТУВАННЯ ГРИ",
        font=("Consolas", 30, "bold"),
        text_color="#ed601f",
        bg_color="#000000"
    ).place(x=125, y=30)

    # текст гучності
    ctk.CTkLabel(
        settings,
        text="Гучність музики",
        font=("Consolas", 22, "bold"),
        text_color="white",
        bg_color="#000000"
    ).place(x=190, y=95)

    # слайдер
    volume_slider = ctk.CTkSlider(
        settings,
        from_=0,
        to=1,
        width=260,
        command=update_volume
    )
    volume_slider.set(0.5)
    volume_slider.place(x=170, y=140)

    # музика вкл
    def music_on():
        pygame.mixer.music.unpause()

    # музика викл
    def music_off():
        pygame.mixer.music.pause()

    # кнопка music on
    ctk.CTkButton(
        settings,
        text="Music ON",
        font=("Consolas", 16, "bold"),
        width=130,
        fg_color="#257801",
        hover_color="#1f5f03",
        command=music_on
    ).place(x=160, y=190)

    # кнопка music off
    ctk.CTkButton(
        settings,
        text="Music OFF",
        font=("Consolas", 16, "bold"),
        width=130,
        fg_color="#807d71",
        hover_color="#5c5a52",
        command=music_off
    ).place(x=310, y=190)

    # керування
    ctk.CTkLabel(
        settings,
        text="Керування:",
        font=("Consolas", 17, "bold"),
        text_color="#ed601f",
        bg_color="#000000"
    ).place(x=235, y=245)

    # кнопки руху
    ctk.CTkLabel(
        settings,
        text="W A S D - рух     SPACE - рестарт",
        font=("Consolas", 14, "bold"),
        text_color="white",
        bg_color="#000000"
    ).place(x=140, y=275)

    # мета гри
    ctk.CTkLabel(
        settings,
        text="Мета: знайти справжню базу та вижити",
        font=("Consolas", 14, "bold"),
        text_color="white",
        bg_color="#000000"
    ).place(x=115, y=305)

    # закрити
    ctk.CTkButton(
        settings,
        text="Закрити",
        font=("Consolas", 20, "bold"),
        width=160,
        fg_color="#d41c1c",
        hover_color="#8b0000",
        command=settings.destroy
    ).place(x=220, y=345)


# вихід
def exit_game():
    window.destroy()


# кнопка старт
ctk.CTkButton(
    window,
    text="Почати проходження",
    font=("Consolas", 24, "bold"),
    height=38,
    width=340,
    fg_color="#c9520c",
    hover_color="#257801",
    text_color="white",
    bg_color="#000000",
    corner_radius=11,
    command=start_game
).place(x=800, y=540, anchor="center")


# кнопка налаштувань
ctk.CTkButton(
    window,
    text="Налаштування",
    font=("Consolas", 24, "bold"),
    height=38,
    width=340,
    fg_color="#c9520c",
    hover_color="#807d71",
    text_color="white",
    bg_color="#000000",
    corner_radius=11,
    command=settings_game
).place(x=800, y=600, anchor="center")


# кнопка виходу
ctk.CTkButton(
    window,
    text="Вийти",
    font=("Consolas", 24, "bold"),
    height=38,
    width=340,
    fg_color="#c9520c",
    hover_color="#d41c1c",
    text_color="white",
    bg_color="#000000",
    corner_radius=11,
    command=exit_game
).place(x=800, y=660, anchor="center")


# запуск
window.mainloop()