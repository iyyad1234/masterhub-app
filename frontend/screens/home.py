from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.app import App
from screens.base import BaseScreen

PRIMARY = (0.15, 0.45, 0.75, 1)   # أزرق
DARK = (0.2, 0.2, 0.2, 1)
LIGHT = (0.95, 0.95, 0.95, 1)

class HomeScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        main_layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=20
        )

        # 🔝 HEADER: Back (left) + Title (center)
        header = BoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=40
        )

        back_btn = Button(
            text="Back",
            background_normal="",
            background_color=(0, 0, 0, 0),
            color=(0, 0, 1, 1),   # نفس لون Login
            size_hint_x=None,
            width=80
        )
        back_btn.bind(on_press=self.go_back)

        student_name = App.get_running_app().student_name or "Student"

        title = Label(
            text=f"{student_name} Dashboard",
            font_size="22sp"
        )
        
        spacer = Label(size_hint_x=None, width=80)

        header.add_widget(back_btn)
        header.add_widget(title)
        header.add_widget(spacer)

        # 🧱 DASHBOARD GRID
        grid = GridLayout(
            cols=2,
            spacing=20,
            size_hint_y=1
        )

        self.btn_courses = Button(text="Courses", font_size="18sp")
        self.btn_calendar = Button(text="Calendar", font_size="18sp")
        self.btn_chat = Button(text="Chat", font_size="18sp")
        self.btn_documents = Button(text="Documents", font_size="18sp")
        
        self.btn_courses.bind(on_press=self.go_courses)
        self.btn_calendar.bind(on_press=self.go_calendar)
        self.btn_chat.bind(on_press=self.go_chat)
        self.btn_documents.bind(on_press=self.go_documents)

        grid.add_widget(self.btn_courses)
        grid.add_widget(self.btn_calendar)
        grid.add_widget(self.btn_chat)
        grid.add_widget(self.btn_documents)

        main_layout.add_widget(header)
        main_layout.add_widget(grid)

        self.add_widget(main_layout)

    def go_courses(self, instance):
        self.manager.current = "courses"

    def go_calendar(self, instance):
        self.manager.current = "calendar"

    def go_chat(self, instance):
        self.manager.current = "chat"

    def go_documents(self, instance):
        self.manager.current = "documents"


    def go_back(self, instance):
        self.manager.current = "login"
