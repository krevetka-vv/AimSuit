import arcade

from aim_suit import assets, constants


class MenuButton:
    def __init__(self, text, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.image = assets.Picture('menu_button.png')
        self.selected_image = assets.Picture('menu_button_selected.png')
        self.label = arcade.Text(
            text, x + 48, y + height / 2, constants.WHITE,
            font_size=19, font_name=constants.FONT, bold=True,
            anchor_y='center',
        )

    def contains(self, x, y):
        return (self.x <= x <= self.x + self.width
                and self.y <= y <= self.y + self.height)

    def draw(self, selected):
        offset = 14 if selected else 0
        self.label.x = self.x + 48 + offset
        image = self.selected_image if selected else self.image
        image.draw(
            self.x + self.width / 2 + offset,
            self.y + self.height / 2, self.width, self.height)
        self.label.color = (
            constants.WHITE if selected else (168, 168, 178))
        self.label.draw()
