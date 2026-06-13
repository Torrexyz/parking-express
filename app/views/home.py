import flet as ft

####################

class HomeView:

  def __init__(self, parent):
    self.parent = parent
    self.route = "/home"
  
  #..................#

  def build(self):
    return ft.View(
      route=self.route,

      padding=0,
      spacing=0,
      expand=True,

      bgcolor="#E2E8F0",
      
      controls=[
        ft.Column(
          scroll=ft.ScrollMode.AUTO,
          controls=[

            ft.Container(
              bgcolor="#D3DEEA",
              padding=20,
              width=float('inf'),
              content=ft.Text(
                value="By » Jean Carlo Torres Soto (@torrexyz)",
                size=20,
                text_align=ft.TextAlign.CENTER,
                font_family="CaesarDressing"
              )
            ),

            ft.Container(
              content=ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                controls=ft.Image(
                  src=f"{self.parent.assetsRoute}/logo.png",
                  fit="cover",
                  width=500,
                  height=500
                )
              )
            ),

            ft.Container(
              content=ft.Row(
                controls=self._invoke_buttons,
                alignment="center",
                spacing=30
              )
            ),

            ft.Container(
              alignment=ft.Alignment.BOTTOM_RIGHT,
              padding=ft.Padding.only(top=40, right=15),
              content=ft.Text(
                value="versión 0.1 (Beta)",
                weight=ft.FontWeight.BOLD,
                font_family="ChelseaMarket",
                size=20
              )
            )
            
          ]

        )
      ]
    )
  
  @property
  def _invoke_buttons(self):
    return [
      self._create_button("Camara de\nPlacas", ft.Icons.CAMERA, "#C4B4FF", "/settings"),
      self._create_button("Revisar\nCasetas", ft.Icons.BORDER_HORIZONTAL, "#FCBE7C", "/spots"),
      self._create_button("Registro\nDiarios", ft.Icons.TODAY, "#7BF1A8", "/dailys"),
      self._create_button("Registro\nMensuales", ft.Icons.CALENDAR_MONTH, "#38E48E", "/monthlys"),
      self._create_button("Historial", ft.Icons.HISTORY, "#A8B3C2", "/history"),
      self._create_button("Ajustes", ft.Icons.SETTINGS, "#ABA5A0", "/settings"),
    ]
  
  #..................#

  def _create_button(self, text, icon, color, page):
    return ft.Container(
      bgcolor=color,
      border_radius=15,
      width=120,
      height=120,
      
      ink=True,
      on_click=lambda: self.parent.page.go(page),

      content=ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
          ft.Icon(icon, size=40),
          ft.Text(text, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER),
        ]
      )
    )
