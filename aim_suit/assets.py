from pathlib import Path

import arcade

ART = Path(__file__).resolve().parents[1] / 'resources' / 'art'

_textures = {}


def texture(name):
    if name not in _textures:
        _textures[name] = arcade.load_texture(str(ART / name))
    return _textures[name]


def draw_texture(image, center_x, center_y, width=None, height=None,
                 alpha=255, angle=0, pixelated=False):
    width = width or image.width
    height = height or image.height
    rect = arcade.LBWH(
        center_x - width / 2, center_y - height / 2, width, height)
    arcade.draw_texture_rect(
        image, rect, angle=angle, alpha=alpha, pixelated=pixelated)


class Picture:
    def __init__(self, name):
        self.name = name
        self.texture = None

    def draw(self, center_x, center_y, width=None, height=None,
             alpha=255, angle=0, pixelated=False):
        if self.texture is None:
            self.texture = texture(self.name)
        draw_texture(self.texture, center_x, center_y, width, height,
                     alpha, angle, pixelated)
