import arcade

from aim_suit import assets, constants
from aim_suit.ui.menu_button import MenuButton
from aim_suit.ui.parallax import Parallax

BACKGROUND_SCALE = 1.03
MARK_PAD = 32
FAR_DEPTH = (5.0, 3.0)
DOTS_DEPTH = (10.0, 6.0)
MARK_DEPTH = (18.0, 11.0)
TITLE_DEPTH = (8.0, 5.0)


class MenuView(arcade.View):
    def __init__(self, window):
        super().__init__(window)
        self.time = 0.0
        self.selected = 0
        self.parallax = Parallax()
        self.parallax.reset(
            constants.DESIGN_WIDTH / 2, constants.DESIGN_HEIGHT / 2)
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
            'ТРЕНАЖЁР РЕАКЦИИ', 100, 372,
            constants.GRAY, font_size=14, font_name=constants.MONO)
        self.title_texts = (
            self.title_shadow, self.title_top, self.title_bottom_shadow,
            self.title_bottom, self.caption)
        self.title_base = [
            (text.x, text.y) for text in self.title_texts]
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
        self.parallax.reset(
            constants.DESIGN_WIDTH / 2, constants.DESIGN_HEIGHT / 2)

    def on_update(self, delta_time):
        self.time += delta_time
        self.parallax.update(
            delta_time, constants.DESIGN_WIDTH, constants.DESIGN_HEIGHT)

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
        far_x, far_y = self.parallax.offset(FAR_DEPTH)
        dots_x, dots_y = self.parallax.offset(DOTS_DEPTH)
        mark_x, mark_y = self.parallax.offset(MARK_DEPTH)
        self.background.draw(
            center_x + far_x, center_y + far_y,
            width * BACKGROUND_SCALE, height * BACKGROUND_SCALE)
        self.dots.draw(
            center_x + dots_x, center_y + dots_y, width, height)
        self.mark.draw(
            center_x + mark_x, center_y + mark_y,
            width + MARK_PAD * 2, height + MARK_PAD * 2)

    def draw_title(self):
        offset_x, offset_y = self.parallax.offset(TITLE_DEPTH)
        self.title_bar.draw(
            311 + offset_x, 383.5 + offset_y, 434, 27)
        for text, (base_x, base_y) in zip(
                self.title_texts, self.title_base):
            text.x = base_x + offset_x
            text.y = base_y + offset_y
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
        self.parallax.track(x, y)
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
