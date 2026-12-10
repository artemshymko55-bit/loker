from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.core.window import Window
from kivy.core.audio import SoundLoader
from kivy.clock import Clock

PASSWORD = "201422"

class LockerApp(App):
    def build(self):
        Window.clearcolor = (0, 0, 0, 1)
        self.main_layout = BoxLayout(orientation='vertical', padding=50, spacing=30)
        self.label = Label(text="ТЕЛЕФОН ЗАБЛОКИРОВАН\n\nНекакой тебе порнухи\n\nВведи код:", color=(1, 0, 0, 1), font_size='28sp', halign='center')
        self.main_layout.add_widget(self.label)
        self.entry = TextInput(password=True, multiline=False, font_size='24sp', halign='center', size_hint=(1, 0.2))
        self.entry.bind(on_text_validate=self.check_password)
        self.main_layout.add_widget(self.entry)
        btn = Button(text="РАЗБЛОКИРОВАТЬ", font_size='20sp', background_color=(1, 0, 0, 1), size_hint=(1, 0.2))
        btn.bind(on_press=self.check_password)
        self.main_layout.add_widget(btn)
        return self.main_layout

    def check_password(self, instance):
        if self.entry.text == PASSWORD:
            App.get_running_app().stop()
        else:
            self.trigger_scream()

    def trigger_scream(self):
        self.label.text = "ТЫ ТРУП!"
        self.entry.text = ""
        self.sound = SoundLoader.load('https://www.myinstants.com/media/sounds/screaming-sheep.mp3')
        if self.sound: self.sound.play()
        scream_img = Image(source='https://i.ibb.co/6P0K4Zk/scary.jpg', allow_stretch=True, keep_ratio=False)
        self.main_layout.clear_widgets()
        self.main_layout.add_widget(scream_img)
        Clock.schedule_once(self.reset_ui, 3)

    def reset_ui(self, dt):
        self.main_layout.clear_widgets()
        self.label.text = "НЕВЕРНЫЙ КОД!\n\nПОПРОБУЙ ЕЩЕ РАЗ:"
        self.main_layout.add_widget(self.label)
        self.main_layout.add_widget(self.entry)
        btn = Button(text="РАЗБЛОКИРОВАТЬ", font_size='20sp', background_color=(1, 0, 0, 1), size_hint=(1, 0.2))
        btn.bind(on_press=self.check_password)
        self.main_layout.add_widget(btn)
        if self.sound: self.sound.stop()

if name == 'main':
    LockerApp().run()b
