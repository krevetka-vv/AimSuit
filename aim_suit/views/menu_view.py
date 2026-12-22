import arcade

from aim_suit import assets, constants
from aim_suit.ui.menu_button import MenuButton

BACKGROUND_SCALE = 1.03
MARK_PAD = 32


class MenuView(arcade.View):
    def __init__(self, window):
        super().__init__(window)
        self.time = 0.0
        self.selected = 0
        self.background = assets.Picture('menu_bg.png')
        self.dots = assets.Picture('menu_dots.png')
        self.mark = assets.Picture('menu_mark.png')
        self.title_bar = assets.Picture('menu_title_bar.png')
        self.buttons = [
            MenuButton('НАЧАТЬ СМЕНУ', 100, 292, 430, 48),
            MenuButton('НАСТРОЙКИ', 100, 232, 430, 48),
            MenuButton('ОБ ИГРЕ', 100, 172, 430, 48),
            MenuButton('ВЫЙТИ ИЗ ШТАБА', 100, 112, 430, 48),
        ]
        width = constants.DESIGN_WIDTH
        self.title_shadow = arcade.Text(
            'AIM', 106, 528, constants.DARK_RED, font_size=132,
            font_name=constants.FONT, bold=True)
        self.title_top = arcade.Text(
            'AIM', 96, 536, constants.WHITE, font_size=132,
            font_name=constants.FONT, bold=True)
        self.title_bottom_shadow = arcade.Text(
            'SUIT', 106, 398, constants.BLACK, font_size=132,
            font_name=constants.FONT, bold=True)
        self.title_bottom = arcade.Text(
            'SUIT', 96, 406, constants.RED, font_size=132,
            font_name=constants.FONT, bold=True)
        self.caption = arcade.Text(
            'ТРЕНАЖЁР РЕАКЦИИ // ПРОТОКОЛ СТАЖЁРА', 100, 372,
            constants.GRAY, font_size=14, font_name=constants.MONO)
        self.title_texts = (
            self.title_shadow, self.title_top, self.title_bottom_shadow,
            self.title_bottom, self.caption)
        self.sector = arcade.Text(
            'СЕКТОР 07', width - 300, 648, constants.RED,
            font_size=13, font_name=constants.MONO, bold=True)
        self.headquarters = arcade.Text(
            'ШТАБ АГЕНТСТВА', width - 300, 618, constants.WHITE,
            font_size=22, font_name=constants.FONT, bold=True)
        self.access = arcade.Text(
            'СТАЖЁР // ДОПУСК ВРЕМЕННЫЙ', width - 300, 596,
            constants.GRAY, font_size=10, font_name=constants.MONO)
        self.hint = arcade.Text(
            'W / S — ВЫБОР     ESC — ВЫХОД',
            100, 52, constants.GRAY, font_size=12,
            font_name=constants.MONO)

    def on_show_view(self):
        self.time = 0.0
        self.selected = 0

    def on_update(self, delta_time):
        self.time += delta_time

    def on_draw(self):
        self.window.camera.use()
        self.clear(color=constants.BLACK)
        self.draw_background()
        self.draw_title()
        for index, button in enumerate(self.buttons):
            button.draw(index == self.selected)
        self.draw_info()
        self.draw_footer()

    def draw_background(self):
        width = constants.DESIGN_WIDTH
        height = constants.DESIGN_HEIGHT
        center_x = width / 2
        center_y = height / 2
        self.background.draw(
            center_x, center_y, width * BACKGROUND_SCALE,
            height * BACKGROUND_SCALE)
        self.dots.draw(center_x, center_y, width, height)
        self.mark.draw(
            center_x, center_y, width + MARK_PAD * 2, height + MARK_PAD * 2)

    def draw_title(self):
        self.title_bar.draw(311, 383.5, 434, 27)
        for text in self.title_texts:
            text.draw()

    def draw_info(self):
        self.sector.draw()
        self.headquarters.draw()
        self.access.draw()

    def draw_footer(self):
        width = constants.DESIGN_WIDTH
        arcade.draw_line(
            100, 84, width - 100, 84, constants.DARK_GRAY, 1)
        self.hint.color = (
            constants.WHITE
            if int(self.time * 2.0) % 2 else constants.GRAY)
        self.hint.draw()

    def on_key_press(self, key, modifiers):
        if key in (arcade.key.W, arcade.key.UP):
            self.selected = (self.selected - 1) % len(self.buttons)
        elif key in (arcade.key.S, arcade.key.DOWN):
            self.selected = (self.selected + 1) % len(self.buttons)
        elif key == arcade.key.ESCAPE:
            arcade.exit()

    def on_mouse_motion(self, x, y, dx, dy):
        x, y = self.window.to_design(x, y)
        for index, button in enumerate(self.buttons):
            if button.contains(x, y):
                self.selected = index
                break

    def on_mouse_press(self, x, y, button, modifiers):
        x, y = self.window.to_design(x, y)
        for index, item in enumerate(self.buttons):
            if item.contains(x, y):
                self.selected = index
                break
