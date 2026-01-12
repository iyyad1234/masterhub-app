from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.clock import Clock

PRIMARY = (0.15, 0.45, 0.75, 1)   # أزرق
DARK = (0.2, 0.2, 0.2, 1)
LIGHT = (0.95, 0.95, 0.95, 1)

class RegisterScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        main_layout = BoxLayout(
            orientation="vertical",
            padding=40,
            spacing=20
        )

        # 🔝 HEADER: Back (top-left) + Title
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
        back_btn.bind(on_press=self.go_login)

        title = Label(
            text="Create New Account",
            font_size="22sp"
        )

        spacer = Label(size_hint_x=None, width=80)

        header.add_widget(back_btn)
        header.add_widget(title)
        header.add_widget(spacer)

        # 📝 Register fields
        self.full_name = TextInput(
            hint_text="Full Name",
            multiline=False,
            size_hint_y=None,
            height=50
        )

        self.email = TextInput(
            hint_text="Email",
            multiline=False,
            size_hint_y=None,
            height=50
        )

        self.password = TextInput(
            hint_text="Password",
            password=True,
            multiline=False,
            size_hint_y=None,
            height=50
        )

        self.confirm = TextInput(
            hint_text="Confirm Password",
            password=True,
            multiline=False,
            size_hint_y=None,
            height=50
        )

        # REGISTER (text only)
        register_btn = Button(
            text="Register",
            background_normal="",
            background_color=(0, 0, 0, 0),
            color=(0, 0, 1, 1),
            size_hint_y=None,
            height=40
        )
        register_btn.bind(on_press=self.register)

        main_layout.add_widget(header)
        main_layout.add_widget(self.full_name)
        main_layout.add_widget(self.email)
        main_layout.add_widget(self.password)
        main_layout.add_widget(self.confirm)
        main_layout.add_widget(register_btn)

        self.add_widget(main_layout)

    def go_login(self, instance):
        self.manager.current = "login"

    def register(self, instance):
        if (
            not self.full_name.text
            or not self.email.text
            or not self.password.text
            or self.password.text != self.confirm.text
        ):
            self.show_error()
            return

        name = self.full_name.text.strip()
        self.show_welcome(name)

        # بعد 5 ثواني يدخل للـ Dashboard
        Clock.schedule_once(self.go_home, 2)

    def go_home(self, *args):
        self.manager.current = "home"

    def show_welcome(self, name):
        popup = Popup(
            title="Welcome",
            content=Label(
                text=f"Welcome {name} \n\nto your class",
                halign="center"
            ),
            size_hint=(0.8, 0.4),
            auto_dismiss=False
        )
        popup.open()

        Clock.schedule_once(lambda dt: popup.dismiss(), 2)

    def show_error(self):
        popup = Popup(
            title="Error",
            content=Label(text="Please check your information"),
            size_hint=(0.8, 0.4)
        )
        popup.open()
