import flet as ft

import os

####################

class HomeView:

  def __init__(self, parent):
    self.parent = parent
    self.route = "/home"
  
  def build(self):
    return ft.View(
      route=self.route,
      controls=[

        ft.Column(
          controls=[

            ft.Container(
              content=ft.Text(
                value="By » Jean Carlo Torres Soto (@torrexyz)",
                size=20,
                text_align=ft.TextAlign.CENTER,
                font_family="CaesarDressing"
              ),

              bgcolor="#D3DEEA",
              padding=20,
              width=float('inf')

            ),

            ft.Container(
              content=ft.Row(
                controls=ft.Image(
                  src=f"{self.parent.assetsRoute}/logo.png",
                  fit="cover",
                  width=500,
                  height=500
                ),
                alignment=ft.MainAxisAlignment.CENTER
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
              content=ft.Text(
                value=f"versión {os.getenv('VERSION')} (Beta)",
                weight=ft.FontWeight.BOLD,
                font_family="ChelseaMarket",
                size=20
              ),

              alignment=ft.Alignment.BOTTOM_RIGHT,
              padding=ft.Padding.only(top=130, right=20)

            )
            
          ],
          scroll=ft.ScrollMode.AUTO
        )

      ],

      padding=0,
      spacing=0,
      expand=True,
      bgcolor="#E2E8F0"

    )

  #..................#
  
  @property
  def _invoke_buttons(self):
    return [
      self._create_button("Tablero de\nNotas", ft.Icons.CONTENT_PASTE, "#C4B4FF", "/notes"),
      self._create_button("Registro de\nCasetas", ft.Icons.BORDER_HORIZONTAL, "#FCBE7C", "/spots"),
      self._create_button("Registro de\nDiarios", ft.Icons.TODAY, "#7BF1A8", "/dailys"),
      self._create_button("Registro de\nMensuales", ft.Icons.CALENDAR_MONTH, "#38E48E", "/monthlys"),
      self._create_button("Historial", ft.Icons.HISTORY, "#A8B3C2", "/history"),
      self._create_button("Ajustes", ft.Icons.SETTINGS, "#ABA5A0", "/settings"),
    ]
  
  def _create_button(self, text, icon, color, page):
    return ft.Container(
      content=ft.Column(
        controls=[
          ft.Icon(icon, size=40),
          ft.Text(text, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER),
        ],

        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.CENTER
        
      ),

      bgcolor=color,
      border_radius=15,
      width=130,
      height=130,
      ink=True,
      on_click=lambda: self.parent.page.go(page)

    )

  #..................#
  