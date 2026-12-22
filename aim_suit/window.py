import arcade

from aim_suit import constants
from aim_suit.views.menu_view import MenuView


class AimSuitWindow(arcade.Window):
    def __init__(self):
        super().__init__(
            constants.WINDOW_WIDTH,
            constants.WINDOW_HEIGHT,
            constants.WINDOW_TITLE,
            resizable=False,
            update_rate=constants.WINDOW_UPDATE_RATE,
            center_window=True,
        )
        self.camera = arcade.Camera2D(
            position=(constants.DESIGN_WIDTH / 2,
                      constants.DESIGN_HEIGHT / 2),
            zoom=constants.WINDOW_WIDTH / constants.DESIGN_WIDTH,
        )
        self.menu_view = MenuView(self)
        self.show_menu()

    def to_design(self, x, y):
        return (
            x * constants.DESIGN_WIDTH / constants.WINDOW_WIDTH,
            y * constants.DESIGN_HEIGHT / constants.WINDOW_HEIGHT,
        )

    def reset_camera(self):
        self.camera.position = (
            constants.DESIGN_WIDTH / 2, constants.DESIGN_HEIGHT / 2)
        self.camera.zoom = constants.WINDOW_WIDTH / constants.DESIGN_WIDTH

    def show_menu(self):
        self.reset_camera()
        self.show_view(self.menu_view)
