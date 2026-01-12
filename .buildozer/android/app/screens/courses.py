from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from utils.arabic import ar
from kivy.graphics import Color, Rectangle
import os
import shutil
from kivy.uix.filechooser import FileChooserIconView
import sys
import subprocess

PRIMARY = (0.15, 0.45, 0.75, 1)   # أزرق
DARK = (0.2, 0.2, 0.2, 1)
LIGHT = (0.95, 0.95, 0.95, 1)

PDF_FILES = {
    "المنازعات الادارية": {
        "درس 1": "monazaat_dars1.pdf",
        "عرض 1": "monazaat_presentation1.pdf"
    },
    "المبادئ الاساسية في القانون الدستوري": {
        "درس 1": "dostori_dars1.pdf"
    }
}

class CoursesScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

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
            text=ar("المقررات الدراسية"),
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

        # ===== DATA =====
        subjects = {
            "القانون وتدبير المرفق العام والمقاولات": {
                "دروس": ["درس 1", "درس 2"],
                "عروض": ["عرض 1"]
            },
            "المنازعات الادارية": {
                "دروس": ["درس 1"],
                "عروض": ["عرض 1", "عرض 2"]
            },
            "المبادئ الاساسية في القانون الدستوري": {
                "دروس": ["درس 1", "درس 2"],
                "عروض": []
            },
            "تدبير مالية الجماعات المحلية": {
                "دروس": ["درس 1"],
                "عروض": ["عرض 1"]
            },
            "أنظمة الرقابة وتقييم التدبير المالي العام": {
                "دروس": ["درس 1"],
                "عروض": ["عرض 1"]
            },
            "الابتكار البيداغوجي": {
                "دروس": ["درس 1"],
                "عروض": ["عرض 1"]
            },
            "اللغة الانجليزية": {
                "دروس": ["Lesson 1"],
                "عروض": ["Presentation 1"]
            }
        }

        # ===== UI BUILD =====
        for subject, items in subjects.items():

            subject_box = BoxLayout(
                size_hint_y=None,
                height=50,
                padding=(10, 5)
            )

            subject_lbl = Label(
                text=ar(subject),
                font_name="Arabic",
                font_size="18sp",
                size_hint_y=None,
                height=40,
                halign="right",
                valign="middle"
            )
            subject_lbl.bind(size=lambda i, v: setattr(i, "text_size", (v[0], None)))

            subject_box.add_widget(subject_lbl)
            content.add_widget(subject_box)

            for lesson in items["دروس"]:
                btn = self.simple_button(f"{lesson}", subject)
                content.add_widget(btn)

            for pres in items["عروض"]:
                btn = self.simple_button(f"{pres}", subject)
                content.add_widget(btn)

        scroll.add_widget(content)

        main.add_widget(header)
        main.add_widget(scroll)
        self.add_widget(main)

    # ===== Helpers =====
    def simple_button(self, text, subject):
        btn = Button(
            text=ar(text),
            font_name="Arabic",
            font_size="16sp",
            size_hint_y=None,
            height=40
        )
        btn.bind(on_press=lambda x: self.open_item(subject, text))
        return btn
    
    def open_item(self, subject, item):
        # ===== Container =====
        box = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        # ===== Title =====
        title_lbl = Label(
            text=ar("معاينة"),
            font_name="Arabic",
            font_size="18sp",
            halign="center",
            size_hint_y=None,
            height=30
        )
        title_lbl.bind(size=lambda i, v: setattr(i, "text_size", v))

        # ===== Content =====
        content_lbl = Label(
            text=ar(f"{subject}\n\n{item}"),
            font_name="Arabic",
            halign="center"
        )
        content_lbl.bind(size=lambda i, v: setattr(i, "text_size", v))

        # ===== Buttons Layout =====
        btns = BoxLayout(
            size_hint_y=None,
            height=40,
            spacing=10
        )

        # ===== Preview Button =====
        preview_btn = Button(
            text=ar("معاينة"),
            font_name="Arabic"
        )

        # ===== Download Button =====
        download_btn = Button(
            text=ar("تحميل"),
            font_name="Arabic",
            background_color=(0.2, 0.6, 0.2, 1)  # أخضر
        )

        # ===== Close Button =====
        close_btn = Button(
            text=ar("إغلاق"),
            font_name="Arabic"
        )

        # ===== Popup =====
        popup = Popup(
            title="",              # بلا title عربي
            content=box,
            size_hint=(0.85, 0.5),
            auto_dismiss=False
        )

        # ===== Button Actions =====
        preview_btn.bind(on_press=lambda x: self.preview_pdf(subject, item))
        download_btn.bind(on_press=lambda x: self.download_real(subject, item))
        close_btn.bind(on_press=popup.dismiss)

        # ===== Build =====
        btns.add_widget(preview_btn)
        btns.add_widget(download_btn)
        btns.add_widget(close_btn)

        box.add_widget(title_lbl)
        box.add_widget(content_lbl)
        box.add_widget(btns)

        popup.open()

    def download_mock(self, subject, item):
        Popup(
            title="",
            content=Label(
                text=ar(f"✔️ تم تحميل الملف:\n\n{item}"),
                font_name="Arabic",
                halign="center"
            ),
            size_hint=(0.6, 0.3)
        ).open()

    def download_real(self, subject, item):
        # تأكد واش كاين ملف مرتبط
        if subject not in PDF_FILES or item not in PDF_FILES[subject]:
            Popup(
                title="",
                content=Label(
                    text=ar("لا يوجد ملف لهذا الدرس"),
                    font_name="Arabic",
                    halign="center"
                ),
                size_hint=(0.6, 0.3)
            ).open()
            return

        pdf_name = PDF_FILES[subject][item]
        source_path = os.path.join(
            os.path.dirname(__file__),
            "..",
            "assets",
            "pdfs",
            pdf_name
        )
        source_path = os.path.abspath(source_path)

        chooser = FileChooserIconView(path=os.path.expanduser("~"))

        box = BoxLayout(orientation="vertical", padding=10, spacing=10)
        box.add_widget(chooser)

        btns = BoxLayout(size_hint_y=None, height=40, spacing=10)

        save_btn = Button(text=ar("حفظ هنا"), font_name="Arabic")
        cancel_btn = Button(text=ar("إلغاء"), font_name="Arabic")

        btns.add_widget(save_btn)
        btns.add_widget(cancel_btn)

        box.add_widget(btns)

        popup = Popup(
            title="",
            content=box,
            size_hint=(0.9, 0.9),
            auto_dismiss=False
        )

        def save_file(instance):
            if not chooser.path:
                return
            dest_path = os.path.join(chooser.path, pdf_name)
            shutil.copy(source_path, dest_path)

            popup.dismiss()
            Popup(
                title="",
                content=Label(
                    text=ar("تم تحميل الملف بنجاح"),
                    font_name="Arabic",
                    halign="center"
                ),
                size_hint=(0.6, 0.3)
            ).open()

        save_btn.bind(on_press=save_file)
        cancel_btn.bind(on_press=popup.dismiss)

        popup.open()

    def preview_pdf(self, subject, item):
        # تأكد واش كاين ملف
        if subject not in PDF_FILES or item not in PDF_FILES[subject]:
            Popup(
                title="",
                content=Label(
                    text=ar("لا يوجد ملف للمعاينة"),
                    font_name="Arabic",
                    halign="center"
                ),
                size_hint=(0.6, 0.3)
            ).open()
            return

        pdf_name = PDF_FILES[subject][item]

        pdf_path = os.path.join(
            os.path.dirname(__file__),
            "..",
            "assets",
            "pdfs",
            pdf_name
        )
        pdf_path = os.path.abspath(pdf_path)

        # فتح حسب النظام
        try:
            if sys.platform.startswith("win"):
                os.startfile(pdf_path)  # Windows
            elif sys.platform.startswith("darwin"):
                subprocess.call(("open", pdf_path))  # macOS
            else:
                subprocess.call(("xdg-open", pdf_path))  # Linux
        except Exception as e:
            Popup(
                title="",
                content=Label(
                    text=ar("تعذر فتح الملف"),
                    font_name="Arabic",
                    halign="center"
                ),
                size_hint=(0.6, 0.3)
            ).open()

    def go_back(self, instance):
        self.manager.current = "home"
