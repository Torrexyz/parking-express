import flet as ft

####################

class MonthlysView:

  def __init__(self, parent):
    self.parent = parent
    self.route = "/monthlys"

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

        ft.Container(content=ft.Text("Vista » Clientes Mensuales"))
        
      ]
    )
