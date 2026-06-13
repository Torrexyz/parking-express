import flet as ft

####################

class Esp32camView:

  def __init__(self, parent):
    self.parent = parent
    self.route = "/esp32cam"
  
  #..................#
    
  def build(self):
    return ft.View(
      route=self.route,
      
      padding=0,
      spacing=0,
      expand=True,

      bgcolor="#E2E8F0",

      controls=[

        self.parent._create_back_button,

        ft.Container(content=ft.Text("Vista » ESP32CAM"))

      ]
    )
