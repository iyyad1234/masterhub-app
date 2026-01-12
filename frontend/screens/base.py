from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

PRIMARY = (0.15, 0.45, 0.75, 1)   # أزرق
DARK = (0.2, 0.2, 0.2, 1)
LIGHT = (0.95, 0.95, 0.95, 1)

class BaseScreen(Screen):
    def build_header(self, title_text):
        header = BoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=40
        )

        back_btn = Button(
            text="Back",
            background_normal="",
            background_color=(0, 0, 0, 0),
            color=(0, 0, 1, 1),
            size_hint_x=None,
            width=80
        )
        back_btn.bind(on_press=self.go_back)

        title = Label(
            text=title_text,
            font_size="22sp"
        )

        spacer = Label(size_hint_x=None, width=80)

        header.add_widget(back_btn)
        header.add_widget(title)
        header.add_widget(spacer)

        return header

    def go_back(self, instance):
        self.manager.current = "home"
