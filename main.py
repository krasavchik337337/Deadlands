import arcade
import arcade.gui

# Настройки окна
WINDOW_TITLE = "Deadlands"
BACKGROUND_PATH = "assets/background.jpg"

# Цвета
BACKGROUND_COLOR = (13, 15, 24)
TITLE_COLOR = (180, 65, 75)

# Размеры меню
BUTTON_WIDTH = 340
BUTTON_HEIGHT = 65
BUTTON_SPACING = 22

# Кнопки
MENU_ITEMS = [
    ("new_game", "Новая игра"),
    ("continue", "Продолжить"),
    ("settings", "Настройки"),
    ("exit", "Выход"),
]

BUTTON_STYLE = {
    "normal": arcade.gui.UIFlatButton.UIStyle(
        font_size=22,
    ),
    "hover": arcade.gui.UIFlatButton.UIStyle(
        font_size=22,
    ),
    "press": arcade.gui.UIFlatButton.UIStyle(
        font_size=22,
        font_color=arcade.color.BLACK,
        bg=arcade.color.WHITE,
    ),
    "disabled": arcade.gui.UIFlatButton.UIStyle(
        font_size=22,
        font_color=arcade.color.LIGHT_GRAY,
        bg=arcade.color.GRAY,
    )
}


class MainMenu(arcade.View):
    """Главное меню игры Deadlands."""

    def __init__(self):
        super().__init__()
        self.background_texture = arcade.load_texture(BACKGROUND_PATH)

        self.manager = arcade.gui.UIManager()
        self.buttons = {}

        self.create_menu()

    def create_menu(self):
        anchor = self.manager.add(
            arcade.gui.UIAnchorLayout()
        )

        title = arcade.gui.UILabel(
            text="DEADLANDS",
            font_size=64,
            text_color=TITLE_COLOR,
            bold=True,
            width=600,
            align="center",
        )

        anchor.add(
            title,
            anchor_x="center_x",
            anchor_y="top",
            align_y=-140,
        )

        button_layout = arcade.gui.UIBoxLayout(
            vertical=True,
            align="center",
            space_between=BUTTON_SPACING,
        )

        for action, text in MENU_ITEMS:
            button = arcade.gui.UIFlatButton(
                text=text,
                width=BUTTON_WIDTH,
                height=BUTTON_HEIGHT,
                style=BUTTON_STYLE,
            )
            if action == "exit":
                @button.event("on_click")
                def on_exit(event):
                    self.window.close()

            self.buttons[action] = button
            button_layout.add(button)

        anchor.add(
            button_layout,
            anchor_x="center_x",
            anchor_y="center_y",
        )

    def on_show_view(self):
        self.manager.enable()

    def on_hide_view(self):
        self.manager.disable()

    def on_draw(self):
        self.clear()
        arcade.draw_texture_rect(
            self.background_texture,
            arcade.XYWH(
                self.window.width / 2,
                self.window.height / 2,
                self.window.width,
                self.window.height,
            )
        )

        self.manager.draw()


def main():
    """Запуск игры."""

    window = arcade.Window(
        title=WINDOW_TITLE,
        fullscreen=True
    )
    menu = MainMenu()
    window.show_view(menu)

    arcade.run()


if __name__ == "__main__":
    main()
