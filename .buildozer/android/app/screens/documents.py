import os
import sys
import subprocess
import shutil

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

# ===== Documents mapping =====
DOCUMENTS = {
    "القوانين": {
        "قانون الجماعات المحلية": "loi_collectivites.pdf"
    },
    "المذكرات": {
        "مذكرة المالية العمومية": "note_finances.pdf"
    },
    "المراسيم": {
        "مرسوم الرقابة المالية": "decret_controle.pdf"
    }
}


class DocumentsScreen(Screen):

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
            text=ar("الوثائق"),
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

        # ===== Build documents =====
        for category, files in DOCUMENTS.items():

            # ---- Category title ----
            cat_lbl = Label(
                text=ar(category),
                font_name="Arabic",
                font_size="18sp",
                size_hint_y=None,
                height=40,
                halign="right",
                valign="middle"
            )
            cat_lbl.bind(size=lambda i, v: setattr(i, "text_size", (v[0], None)))
            content.add_widget(cat_lbl)

            for doc_name, pdf_file in files.items():
                btn = Button(
                    text=ar(f"{doc_name}"),
                    font_name="Arabic",
                    size_hint_y=None,
                    height=40,
                    padding=(40, 0)
                )
                btn.bind(
                    on_press=lambda x, c=category, d=doc_name: self.open_document(c, d)
                )
                content.add_widget(btn)

        scroll.add_widget(content)

        main.add_widget(header)
        main.add_widget(scroll)

        self.add_widget(main)

    # ===== Open document popup =====
    def open_document(self, category, name):
        box = BoxLayout(orientation="vertical", padding=20, spacing=15)

        title_lbl = Label(
            text=ar(name),
            font_name="Arabic",
            font_size="18sp",
            halign="center"
        )
        title_lbl.bind(size=lambda i, v: setattr(i, "text_size", v))

        btns = BoxLayout(size_hint_y=None, height=40, spacing=10)

        preview_btn = Button(text=ar("معاينة"), font_name="Arabic")
        download_btn = Button(text=ar("تحميل"), font_name="Arabic", background_color=(0.2, 0.6, 0.2, 1))
        close_btn = Button(text=ar("إغلاق"), font_name="Arabic")

        popup = Popup(
            title="",
            content=box,
            size_hint=(0.85, 0.45),
            auto_dismiss=False
        )

        preview_btn.bind(
            on_press=lambda x: self.preview_pdf(category, name)
        )
        download_btn.bind(
            on_press=lambda x: self.download_pdf(category, name)
        )
        close_btn.bind(on_press=popup.dismiss)

        btns.add_widget(preview_btn)
        btns.add_widget(download_btn)
        btns.add_widget(close_btn)

        box.add_widget(title_lbl)
        box.add_widget(btns)

        popup.open()

    # ===== Preview PDF =====
    def preview_pdf(self, category, name):
        pdf = DOCUMENTS[category][name]
        path = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "assets", "pdfs", pdf)
        )

        if sys.platform.startswith("win"):
            os.startfile(path)
        elif sys.platform.startswith("darwin"):
            subprocess.call(("open", path))
        else:
            subprocess.call(("xdg-open", path))

    # ===== Download PDF =====
    def download_pdf(self, category, name):
        pdf = DOCUMENTS[category][name]
        src = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "assets", "pdfs", pdf)
        )
        dest = os.path.join(os.path.expanduser("~"), pdf)

        shutil.copy(src, dest)

        Popup(
            title="",
            content=Label(
                text=ar("تم تحميل الملف إلى مجلد المستخدم"),
                font_name="Arabic",
                halign="center"
            ),
            size_hint=(0.6, 0.3)
        ).open()

    def go_back(self, instance):
        self.manager.current = "home"
