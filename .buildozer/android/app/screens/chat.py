from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.app import App

from utils.arabic import ar

PRIMARY = (0.15, 0.45, 0.75, 1)   # أزرق
DARK = (0.2, 0.2, 0.2, 1)
LIGHT = (0.95, 0.95, 0.95, 1)

class ChatScreen(Screen):
    def on_enter(self):
        self.clear_widgets()

        main = BoxLayout(orientation="vertical", padding=20, spacing=10)

        # ===== Header =====
        header = BoxLayout(size_hint_y=None, height=40)

        back_btn = Button(
            text="Back",
            size_hint_x=None,
            width=80,
            background_normal="",
            background_color=(0, 0, 0, 0),
            color=(0, 0, 1, 1)
        )
        back_btn.bind(on_press=self.go_back)

        title = Label(
            text=ar("فضاء النقاش"),
            font_name="Arabic",
            font_size="22sp",
            halign="center",
            valign="middle"
        )
        title.bind(size=lambda i, v: setattr(i, "text_size", v))

        spacer = Label(size_hint_x=None, width=80)

        header.add_widget(back_btn)
        header.add_widget(title)
        header.add_widget(spacer)

        # ===== Messages Area =====
        self.scroll = ScrollView()
        self.messages_layout = BoxLayout(
            orientation="vertical",
            spacing=10,
            size_hint_y=None
        )
        self.messages_layout.bind(
            minimum_height=self.messages_layout.setter("height")
        )

        self.scroll.add_widget(self.messages_layout)

        # ===== Input Area =====
        input_box = BoxLayout(size_hint_y=None, height=50, spacing=10)

        self.message_input = TextInput(
            hint_text=ar("اكتب رسالة..."),
            multiline=False
        )

        send_btn = Button(
            text=ar("إرسال"),
            font_name="Arabic",
            size_hint_x=None,
            width=100
        )
        send_btn.bind(on_press=self.send_message)

        input_box.add_widget(self.message_input)
        input_box.add_widget(send_btn)

        # ===== Build =====
        main.add_widget(header)
        main.add_widget(self.scroll)
        main.add_widget(input_box)

        self.add_widget(main)

        # ===== Mock messages =====
        self.add_message("Admin", "مرحبا بكم في فضاء النقاش")
        self.add_message("Student", "شكراً")

    # ===== Message functions =====
    def add_message(self, sender, text):
        lbl = Label(
            text=f"{sender}: {text}",
            font_name="Arabic",
            size_hint_y=None,
            halign="right",
            valign="middle"
        )
        lbl.bind(
            size=lambda i, v: setattr(i, "text_size", (v[0], None))
        )
        lbl.bind(
            texture_size=lambda i, v: setattr(i, "height", v[1] + 10)
        )

        self.messages_layout.add_widget(lbl)
        self.scroll.scroll_to(lbl)

    def send_message(self, instance):
        raw_text = self.message_input.text.strip()
        if not raw_text:
            return

        app = App.get_running_app()
        sender = getattr(app, "student_name", "Student")

        fixed_text = ar(raw_text)
        
        self.add_message(sender, fixed_text)
        self.message_input.text = ""

    def go_back(self, instance):
        self.manager.current = "home"
