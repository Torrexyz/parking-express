import flet as ft

from typing import Callable

####################

def show_info_dialog(page: ft.Page, title: str, message: str, width = False):
  dlg = ft.AlertDialog(
    title=ft.Row(
      [
        ft.Icon(ft.Icons.INFO, color=ft.Colors.BLUE, size=30),
        ft.Text(title, weight=ft.FontWeight.BOLD),
      ],
      spacing=10,
    ),
    content=ft.Text(message, size=17, width=float('inf') if width == False else width),
    actions=[
      ft.TextButton("Aceptar", on_click=lambda e: page.pop_dialog())
    ],
    actions_alignment=ft.MainAxisAlignment.END,
  )
  page.show_dialog(dlg)


def show_warning_dialog(page: ft.Page, title: str, message: str, width = False):
  dlg = ft.AlertDialog(
    title=ft.Row(
      [
        ft.Icon(ft.Icons.WARNING, color=ft.Colors.ORANGE, size=30),
        ft.Text(title, weight=ft.FontWeight.BOLD),
      ],
      spacing=10,
    ),
    content=ft.Text(message, size=17, width=float('inf') if width == False else width),
    actions=[
      ft.TextButton("Aceptar", on_click=lambda e: page.pop_dialog())
    ],
    actions_alignment=ft.MainAxisAlignment.END,
  )
  page.show_dialog(dlg)


def show_error_dialog(page: ft.Page, title: str, message: str, width = False):
  dlg = ft.AlertDialog(
    title=ft.Row(
      [
        ft.Icon(ft.Icons.ERROR, color=ft.Colors.RED, size=30),
        ft.Text(title, weight=ft.FontWeight.BOLD),
      ],
      spacing=10,
    ),
    content=ft.Text(message, size=17, width=float('inf') if width == False else width),
    actions=[
      ft.TextButton("Aceptar", on_click=lambda e: page.pop_dialog()),
    ],
    actions_alignment=ft.MainAxisAlignment.END,
  )
  page.show_dialog(dlg)

def show_confirm_dialog(page: ft.Page, title: str, message: str, on_true_click: Callable, on_false_click: Callable):
  dlg = ft.AlertDialog(
    title=ft.Row(
      [
        ft.Icon(ft.Icons.HELP, size=30),
        ft.Text(title, weight=ft.FontWeight.BOLD),
      ],
      spacing=10,
    ),
    content=ft.Text(message, size=17),
    actions=[
      ft.TextButton("Cancelar", on_click=lambda e: (page.pop_dialog(), on_false_click())),
      ft.TextButton("Aceptar", on_click=lambda e: (page.pop_dialog(), on_true_click())),
    ],
    actions_alignment=ft.MainAxisAlignment.END,
  )
  page.show_dialog(dlg)
