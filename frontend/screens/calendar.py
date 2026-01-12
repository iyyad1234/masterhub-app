from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup

from utils.arabic import ar

PRIMARY = (0.15, 0.45, 0.75, 1)   # أزرق
DARK = (0.2, 0.2, 0.2, 1)
LIGHT = (0.95, 0.95, 0.95, 1)

# ===== Mock Calendar Data =====
EVENTS = [
    {
        "date": "15 / 06 / 2026",
        "title": "امتحان المنازعات الادارية",
        "type": "Exam"
    },
    {
        "date": "20 / 06 / 2026",
        "title": "عرض القانون الدستوري",
        "type": "Presentation"
    },
    {
        "date": "25 / 06 / 2026",
        "title": "امتحان تدبير مالية الجماعات",
        "type": "Exam"
    }
]


class CalendarScreen(Screen):

    def on_enter(self):
        self.clear_widgets()

        main = BoxLayout(orientation="vertical", padding=20, spacing=20)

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
            text=ar("الرزنامة"),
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

        # ===== Scroll =====
        scroll = ScrollView()
        content = BoxLayout(
            orientation="vertical",
            spacing=15,
            size_hint_y=None
        )
        content.bind(minimum_height=content.setter("height"))

        # ===== Events =====
        for event in EVENTS:
            btn = Button(
                text=ar(f"{event['date']}  -  {event['title']}"),
                font_name="Arabic",
                size_hint_y=None,
                height=45
            )
            btn.bind(on_press=lambda x, e=event: self.open_event(e))
            content.add_widget(btn)

        scroll.add_widget(content)

        main.add_widget(header)
        main.add_widget(scroll)
        self.add_widget(main)

    # ===== Event Popup =====
    def open_event(self, event):
        box = BoxLayout(orientation="vertical", padding=20, spacing=15)

        title_lbl = Label(
            text=ar(event["title"]),
            font_name="Arabic",
            font_size="18sp",
            halign="center"
        )
        title_lbl.bind(size=lambda i, v: setattr(i, "text_size", v))

        date_lbl = Label(
            text=ar(f"التاريخ: {event['date']}"),
            font_name="Arabic",
            halign="center"
        )
        date_lbl.bind(size=lambda i, v: setattr(i, "text_size", v))

        close_btn = Button(
            text=ar("إغلاق"),
            font_name="Arabic",
            size_hint_y=None,
            height=40
        )

        popup = Popup(
            title="",
            content=box,
            size_hint=(0.8, 0.4),
            auto_dismiss=False
        )

        close_btn.bind(on_press=popup.dismiss)

        box.add_widget(title_lbl)
        box.add_widget(date_lbl)
        box.add_widget(close_btn)

        popup.open()

    def go_back(self, instance):
        self.manager.current = "home"
