from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.popup import Popup
import random

class MyApp(App):
    def build(self):
        self.layout = FloatLayout()

        # Window title
        self.title = "Devilxsheresh"

        # Question label (similar to Tkinter pack with pady=20)
        question = Label(
            text="DO I LOOK GOOD HONESTLY TELL ME?",
            size_hint=(1, 0.1),
            pos_hint={'center_x': 0.5, 'top': 0.95}
        )
        self.layout.add_widget(question)

        # YES button
        yes_btn = Button(
            text="YES",
            size_hint=(0.3, 0.15),
            pos_hint={'center_x': 0.3, 'center_y': 0.5}
        )
        yes_btn.bind(on_press=self.show_popup)
        self.layout.add_widget(yes_btn)

        # NO button
        self.no_btn = Button(
            text="NO",
            size_hint=(0.3, 0.15),
            pos_hint={'center_x': 0.7, 'center_y': 0.5}
        )
        # Move away when finger touches it
        self.no_btn.bind(on_touch_down=self.move_button)
        self.layout.add_widget(self.no_btn)

        return self.layout

    def show_popup(self, instance):
        popup = Popup(
            title="Thanks....",
            content=Label(text="mujhe pta tha 😊😂❤🤣(⌐■_■)(●'◡'●)"),
            size_hint=(0.8, 0.4)
        )
        popup.open()

    def move_button(self, instance, touch):
        if instance.collide_point(*touch.pos):
            # Random position (like Tkinter randint 0–350 in 400x400 window)
            new_x = random.uniform(0.1, 0.8)
            new_y = random.uniform(0.2, 0.8)
            self.no_btn.pos_hint = {"center_x": new_x, "center_y": new_y}
            self.no_btn.parent.do_layout()

if __name__ == "__main__":
    MyApp().run()