from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.clock import Clock
from kivy.app import App

PRIMARY = (0.15, 0.45, 0.75, 1)   # أزرق
DARK = (0.2, 0.2, 0.2, 1)
LIGHT = (0.95, 0.95, 0.95, 1)

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation="vertical",
            padding=40,
            spacing=20
        )

        title = Label(
            text="Master Hub",
            font_size="22sp",
            size_hint_y=None,
            height=60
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

        login_btn = Button(
            text="Login",
            background_normal="",
            background_color=(0, 0, 0, 0),
            color=(0, 0, 1, 1),
            size_hint_y=None,
            height=40
            )
        login_btn.bind(on_press=self.login)

        register_btn = Button(
            text="Create new account",
            background_normal="",
            background_color=(0, 0, 0, 0),
            color=(0, 0, 1, 1),
            size_hint_y=None,
            height=40
            )
        register_btn.bind(on_press=self.go_register)

        # ❌ EXIT (text only)
        exit_btn = Button(
            text="Exit",
            background_normal="",
            background_color=(0, 0, 0, 0),
            color=(1, 0, 0, 1),   # أحمر
            size_hint_y=None,
            height=40
        )
        exit_btn.bind(on_press=self.exit_app)

        layout.add_widget(title)
        layout.add_widget(self.email)
        layout.add_widget(self.password)
        layout.add_widget(login_btn)
        layout.add_widget(register_btn)
        layout.add_widget(exit_btn)

        self.add_widget(layout)

    def login(self, instance):
        if not self.email.text or not self.password.text:
            self.show_popup("Error", "Please enter email and password")
            return
        
        name = self.email.text.split("@")[0]

        self.show_welcome(name)
            
        Clock.schedule_once(lambda dt: self.go_home(), 2)

    def go_home(self, *args):
        self.manager.current = "home"

    def go_register(self, instance):
        self.manager.current = "register"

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

    def show_popup(self, title, message):
        popup = Popup(
            title=title,
            content=Label(text=message),
            size_hint=(0.8, 0.4)
        )
        popup.open()

    def exit_app(self, instance):
        content = BoxLayout(
            orientation="vertical",
            spacing=20,
            padding=20
        )

        message = Label(
            text="Are you sure you want to exit?",
            halign="center"
        )

        message = Label(
            text="Are you sure you want to exit?",
            halign="center"
        )

        btn_layout = BoxLayout(
            orientation="horizontal",
            spacing=20,
            size_hint_y=None,
            height=40
        )

        yes_btn = Button(
            text="Yes",
            background_normal="",
            background_color=(0, 0, 0, 0),
            color=(1, 0, 0, 1)
        )

        cancel_btn = Button(
            text="Cancel",
            background_normal="",
            background_color=(0, 0, 0, 0),
            color=(0, 0, 1, 1)
        )

        popup = Popup(
            title="Confirmation",
            content=content,
            size_hint=(0.8, 0.35),
            auto_dismiss=False
        )

        yes_btn.bind(on_press=lambda x: App.get_running_app().stop())
        cancel_btn.bind(on_press=lambda x: popup.dismiss())

        btn_layout.add_widget(yes_btn)
        btn_layout.add_widget(cancel_btn)

        content.add_widget(message)
        content.add_widget(btn_layout)

        popup.open()


