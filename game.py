
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.screenmanager import ScreenManager, Screen
import random


class MenuScreen(Screen):
    def __init__(self, **kw):
        super(MenuScreen,self).__init__(**kw)
        self.box = BoxLayout(orientation="vertical", spacing=10)
        w1 = Label(text = "HAPHAZARD",color=(0, 0, 0, 1), halign='left',valign='middle')
        w2 = Label(text = 'Категории',color=(0, 0, 0, 1), halign='left',valign='middle')
        butt1 = Button(background_normal='pp.jpg', size_hint=(1, 5),
                       on_press=lambda x: setattr(self.manager, 'current', 'first_screen'))

        w3 = Label(text ='СЛУЧАЙНОЕ БЛЮДО',color=(0, 0, 0, 1))
        butt3 = Button(background_normal='5.jpg', size_hint=(1, 5),on_press=lambda x: setattr(self.manager, 'current', 'two_screen'))
        w4 = Label(text = 'СЛУЧАЙНЫЙ ЗВУК',color=(0, 0, 0, 1))
        butt2 = Button(background_normal='DF.jpg', size_hint=(1, 5))
        w5 = Label(text = 'БРОСИТЬ КУБИК',color=(0, 0, 0, 1))
        self.box.add_widget(w2)
        self.box.add_widget(w1)
        self.box.add_widget(butt1)
        self.box.add_widget(w3)
        self.box.add_widget(butt2)
        self.box.add_widget(w4)
        self.box.add_widget(butt3)
        self.box.add_widget(w5)
        self.add_widget(self.box)

class Food(Screen):
    def __init__(self, **kw):
        super(Food,self).__init__(**kw)
        self.box = BoxLayout(orientation="vertical", spacing=10)
        images_list = [
            '0.jpg',
            '4.jpg',
            '8.jpg',
            '9.jpg',
            '01.jpg',
        ]
        qq = Button(text='случайное блюдо',on_press=lambda x: setattr(self.image_widget, 'source', random.choice(images_list)))
        back = Button(text='назад в меню', on_press=lambda x: setattr(self.manager, 'current', 'menu'))
        self.image_widget = Image(source=images_list[0])
        self.box.add_widget(self.image_widget)
        self.box.add_widget(qq)
        self.box.add_widget(back)
        self.add_widget(self.box)

class Box(Screen):
    def __init__(self, **kw):
        super(Box,self).__init__(**kw)
        self.box = BoxLayout(orientation="vertical", spacing=10)
        box_list = ['1','2','3','4','5','6']
        qq = Button(text='бросить кубик',on_press=lambda x: setattr(self.image_widget, 'text', random.choice(box_list)))
        back = Button(text='назад в меню', on_press=lambda x: setattr(self.manager, 'current', 'menu'))
        self.image_widget = Label(text=random.choice(box_list),color=(0, 1, 0, 1))
        self.box.add_widget(self.image_widget)
        self.box.add_widget(qq)
        self.box.add_widget(back)
        self.add_widget(self.box)

class MainApp(App):
    def build(self):
     Window.clearcolor = (1, 1, 1, 1)
     sm = ScreenManager()
     sm.add_widget(MenuScreen(name='menu'))
     sm.add_widget(Food(name='first_screen'))
     sm.add_widget(Box(name='two_screen'))
     return sm


if __name__ == '__main__':
   MainApp().run()


















