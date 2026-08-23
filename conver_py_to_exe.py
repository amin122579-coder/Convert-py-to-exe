
#inthe name of god

import os
from kivy.core.window import Window
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout

class convert_py_to_exe(App):

    def build(self):
        Window.clearcolor = (0.2, 0, 0.4, 1)
        box = BoxLayout(
            orientation = "vertical",
            padding = 4,
            spacing = 12
            )
        self.tex = TextInput(
            text="",
            font_size = 30,
            multiline = False,
            size_hint_x = 0.5,
            pos_hint = {"center_x" : 0.5}
            )

        self.iconn = TextInput(
            text="",
            font_size = 30,
            multiline = False,
            size_hint_x = 0.5,
            pos_hint = {"center_x" : 0.5}
            )

        b = Button(text="start", font_size = 30, size_hint_x = 0.5,pos_hint = {"center_x" : 0.5})
        b.bind(on_press=self.convert)
        self.result = Label(text = "", font_size = 30)

       #add
        box.add_widget(Label(text="enter name of file", font_size=20))
        box.add_widget(self.tex)
        box.add_widget(Label(text="enter name of (ico)"))
        box.add_widget(self.iconn)
        box.add_widget(b)
        box.add_widget(self.result)

        return box



    def convert(self, *arg):

        try:

            ico = self.iconn.text

            if ico == "":
                os.system(f"pyinstaller -F -w {self.tex.text}")
            else:
                os.system(f"pyinstaller -F -w -i {ico} {self.tex.text}")
           
            self.result.text = "converted"
        except:

            self.result.text = "converted"


if __name__ == "__main__":
    convert_py_to_exe().run()


