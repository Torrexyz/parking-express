import flet as ft

####################

class SpotsView:

  def __init__(self, parent):
    self.parent = parent
    self.route = "/spots"
  
  #..................#
    
  def build(self):
    return ft.View(
      route=self.route,

      controls=[

        self.parent._create_back_button,
        ft.Container(content=ft.Text("Vista » Casetas"))
        
      ],

      padding=0,
      spacing=0,
      expand=True,
      bgcolor="#E2E8F0"
      
    )
