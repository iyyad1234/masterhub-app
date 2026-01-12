import os
from kivy.core.text import LabelBase
from screens.documents import DocumentsScreen

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

LabelBase.register(
    name="Arabic",
    fn_regular=os.path.join(
        BASE_DIR, "assets", "fonts", "NotoNaskhArabic-Regular.ttf"
    )
)

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from screens.login import LoginScreen
from screens.register import RegisterScreen
from screens.home import HomeScreen
from screens.courses import CoursesScreen
from screens.calendar import CalendarScreen
from screens.chat import ChatScreen

class MasterApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.student_name = "Student"   # 👈 مهم

    def build(self):
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name="login"))
        sm.add_widget(RegisterScreen(name="register"))
        sm.add_widget(HomeScreen(name="home"))
        sm.add_widget(CoursesScreen(name="courses"))
        sm.add_widget(DocumentsScreen(name="documents"))
        sm.add_widget(CalendarScreen(name="calendar"))
        sm.add_widget(ChatScreen(name="chat"))
        return sm


if __name__ == "__main__":
    MasterApp().run()
