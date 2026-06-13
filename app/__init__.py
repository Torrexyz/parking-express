import flet as ft
from types import SimpleNamespace

from app.views.home import HomeView
from app.views.settings import SettingsView
from app.views.dailys import DailysView
from app.views.history import HistoryView
from app.views.monthlys import MonthlysView
from app.views.spots import SpotsView
from app.views.esp32cam import Esp32camView

####################

class ParkingExpress:
    
  def __init__(self):
    self.page = None
    self.assetsRoute = "app/assets"

  #..................#

  def build(self, page: ft.Page):
    self.page = page

    self.page.fonts = {
      "CaesarDressing": f"{self.assetsRoute}/CaesarDressing-Regular.ttf",
      "ChelseaMarket": f"{self.assetsRoute}/ChelseaMarket-Regular.ttf"
    }

    page.title = ":: Parking Express ::"
    page.window.width = 1200
    page.window.height = 800
    page.window.resizable = False

    page.on_route_change = self.on_route_change

    page.go("/home")
    page.update()

  #..................#

  def on_route_change(self, route):
    self.page.views.clear()

    if self.page.route == "/home":
      self.page.views.append(HomeView(self).build())
    elif self.page.route == "/settings":
      self.page.views.append(SettingsView(self).build())
    elif self.page.route == "/dailys":
      self.page.views.append(DailysView(self).build())
    elif self.page.route == "/history":
      self.page.views.append(HistoryView(self).build())
    elif self.page.route == "/monthlys":
      self.page.views.append(MonthlysView(self).build())
    elif self.page.route == "/spots":
      self.page.views.append(SpotsView(self).build())
    elif self.page.route == "/esp32cam":
      self.page.views.append(Esp32camView(self).build())

    self.page.update()
  
  @property
  def get_window_dims(self):
    return SimpleNamespace(**{
      "x": self.page.window.width,
      "y": self.page.window.height
    })
  
  @property
  def _create_back_button(self):
    return ft.Container(
      margin=ft.Margin.only(bottom=20),
      content=ft.AppBar(
        bgcolor="#D3DEEA",
        title=ft.Text("Regresar", weight=ft.FontWeight.BOLD, font_family="ChelseaMarket"),
        leading=ft.IconButton(icon=ft.Icons.ARROW_BACK, on_click=lambda: self.page.go("/home"))
      )
    )
  #..................#

  def run(self):
    ft.app(target=self.build)
