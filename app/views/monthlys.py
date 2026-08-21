import flet as ft

from app.utils.alert_dialog import *

####################

class MonthlysView:

  def __init__(self, parent):
    self.parent = parent
    self.route = "/monthlys"
    self.currentClientData = {}
    self._define_refs

  def build(self):
    return ft.View(
      route=self.route,
      controls=[

        self.parent._create_back_button,

        ft.Row(
          controls=[

            ft.Container(
              content=ft.Column(
                controls=[

                  ft.Container(
                    content=ft.Text(
                      value="» Formulario de cliente «",
                      font_family="ChelseaMarket",
                      size=20
                    ),

                    bgcolor="#DAE2EB",
                    width=float('inf'),
                    alignment=ft.Alignment.CENTER,
                    padding=ft.Padding.all(10),
                    border_radius=10,
                    margin=ft.Margin.only(bottom=30)

                  ),

                  self.clientInputRef["complete_name"],
                  self.clientInputRef["contact_numb"],
                  self.clientInputRef["vehicle_type"],
                  self.clientInputRef["plate_numb"],
                  self.clientInputRef["comment"],

                  ft.Container(
                    content=ft.ElevatedButton(
                      content=ft.Text(value="Guardar", weight=ft.FontWeight.BOLD, size=17, color="white"),
                      bgcolor=ft.Colors.BLUE_400,
                      on_click=self.save_clientData
                    ),

                    alignment=ft.Alignment.CENTER_LEFT,
                    margin=ft.Margin.only(top=20)

                  )

                ],
                scroll=ft.ScrollMode.AUTO
              ),

              padding=ft.Padding.only(left=25, top=10, right=25),
              width=self.parent.get_window_dims.x*0.35

            ),

            ft.Container(
              content=ft.Column(
                controls=[
                  ft.Row(
                    controls=[self.clientTableRef],
                    scroll=ft.ScrollMode.AUTO
                  )
                ],
                scroll=ft.ScrollMode.AUTO
              ),

              bgcolor="#F1F5F9",
              expand=True,
              border_radius=ft.BorderRadius.only(top_left=15, bottom_left=15),
              padding=15

            )

          ],

          margin=ft.Margin.only(bottom=20),
          expand=True

        ),

        ft.Row(
          controls=ft.Container(
            content=ft.Row(
              controls=[

                ft.Text(value="...")

              ],
              alignment=ft.MainAxisAlignment.CENTER
            ),

            bgcolor="white",
            expand=True,
            height=50

          )
        )
        
      ],

      padding=0,
      spacing=0,
      expand=True,
      bgcolor="#E2E8F0"
      
    )

  #..................#

  @property
  def _define_refs(self):
    self.vehicleTypeRef = {
      "VH0": "Otro",
      "VH1": "Camioneta",
      "VH2": "Sedan",
      "VH3": "Moto"
    }

    self.clientTableRef = ft.DataTable(
      columns=[
        ft.DataColumn(ft.Text("#"), heading_row_alignment=ft.MainAxisAlignment.CENTER),
        ft.DataColumn(ft.Text("Nombre"), heading_row_alignment=ft.MainAxisAlignment.CENTER),
        ft.DataColumn(ft.Text("Contacto"), heading_row_alignment=ft.MainAxisAlignment.CENTER),
        ft.DataColumn(ft.Text("Vehículo"), heading_row_alignment=ft.MainAxisAlignment.CENTER),
        ft.DataColumn(ft.Text("Nro. Placa"), heading_row_alignment=ft.MainAxisAlignment.CENTER),
        ft.DataColumn(ft.Text("Comentario"), heading_row_alignment=ft.MainAxisAlignment.CENTER),
        ft.DataColumn(ft.Text("Editar"), heading_row_alignment=ft.MainAxisAlignment.CENTER),
        ft.DataColumn(ft.Text("Eliminar"), heading_row_alignment=ft.MainAxisAlignment.CENTER)
      ],
      rows=self._invoke_rows,
      margin=ft.Margin.only(bottom=15),
      data_row_max_height=70,
    )

    self.clientInputRef = {}

    self.clientInputRef["complete_name"] = ft.TextField(
      label="Nombre completo",
      margin=ft.Margin.only(bottom=15),
      on_change=lambda evnt: self.set_clientValue("complete_name", evnt.data)
    )

    self.clientInputRef["contact_numb"] = ft.TextField(
      label="Contacto telefónico",
      margin=ft.Margin.only(bottom=15),
      on_change=lambda evnt: self.set_clientValue("contact_numb", evnt.data)
    )
        
    self.clientInputRef["vehicle_type"] = ft.RadioGroup(
      content=ft.Column(
        margin=ft.Margin.only(bottom=15, left=10),
        controls=[
          ft.Text(value="Tipo de vehiculo", size=16),
          ft.Radio(value="VH1", label=self.vehicleTypeRef["VH1"]),
          ft.Radio(value="VH2", label=self.vehicleTypeRef["VH2"]),
          ft.Radio(value="VH3", label=self.vehicleTypeRef["VH3"]),
          ft.Radio(value="VH0", label=self.vehicleTypeRef["VH0"])
        ]
      ),
      on_change=lambda evnt: self.set_clientValue("vehicle_type", evnt.data)
    )
        
    self.clientInputRef["plate_numb"] = ft.TextField(
      label="Placa del vehiculo",
      margin=ft.Margin.only(bottom=15),
      on_change=lambda evnt: self.set_clientValue("plate_numb", evnt.data)
    )
        
    self.clientInputRef["comment"] = ft.TextField(
      label="Comentarios (opcional)",
      multiline=True,
      margin=ft.Margin.only(bottom=15),
      width=350,
      on_change=lambda evnt: self.set_clientValue("comment", evnt.data)
    )

  def _create_datarow(self, col_id, col_name, col_cel, col_vh, col_plate, col_com):
    return ft.DataRow(
      cells=[
        ft.DataCell(ft.Column(controls=ft.Text(col_id), scroll=ft.ScrollMode.AUTO, alignment=ft.MainAxisAlignment.CENTER)),
        ft.DataCell(ft.Column(controls=ft.Text(col_name, size=15, text_align=ft.TextAlign.CENTER), scroll=ft.ScrollMode.AUTO, width=150, alignment=ft.MainAxisAlignment.CENTER)),
        ft.DataCell(ft.Column(controls=ft.Text(col_cel, size=15), scroll=ft.ScrollMode.AUTO, alignment=ft.MainAxisAlignment.CENTER)),
        ft.DataCell(ft.Column(controls=ft.Text(col_vh, size=15), scroll=ft.ScrollMode.AUTO, alignment=ft.MainAxisAlignment.CENTER)),
        ft.DataCell(ft.Column(controls=ft.Text(col_plate, size=15), scroll=ft.ScrollMode.AUTO, alignment=ft.MainAxisAlignment.CENTER)),
        ft.DataCell(ft.Row(ft.IconButton(icon=ft.Icons.COMMENT, icon_color="#3091FF", on_click=lambda: self.show_clientComment(col_name, col_com)) if not col_com == None else ft.IconButton(icon=ft.Icons.BLOCK, icon_color="#FF3030", on_click=lambda: self.show_clientComment(col_name, False)), alignment=ft.MainAxisAlignment.CENTER)),
        ft.DataCell(ft.Row(ft.IconButton(icon=ft.Icons.EDIT, icon_color="#FFD230", on_click=lambda: self.update_clientTable(col_id)), alignment=ft.MainAxisAlignment.CENTER)),
        ft.DataCell(ft.Row(ft.IconButton(icon=ft.Icons.DELETE, icon_color="#FB2C36", on_click=lambda: self.delete_clientData(col_id, col_name)), alignment=ft.MainAxisAlignment.CENTER))
      ]
    )
  
  @property
  def _invoke_rows(self):
    rows_container = []
    fetchall_data = self.parent.dbconn.R("SELECT * FROM monthly_clients ORDER BY id ASC")

    for client_data in fetchall_data:
      rows_container.append(self._create_datarow(
        client_data["id"],
        client_data["complete_name"],
        client_data["contact_numb"],
        self.vehicleTypeRef[client_data["vehicle_type"]],
        client_data["plate_numb"],
        client_data["comment"]
      ))

    return rows_container

  @property
  def _clear_inputs(self):
    self.clientInputRef["complete_name"].value = ""
    self.clientInputRef["contact_numb"].value = ""
    self.clientInputRef["vehicle_type"].value = ""
    self.clientInputRef["plate_numb"].value = ""
    self.clientInputRef["comment"].value = ""
    self.currentClientData = {}
  
  #..................#

  def set_clientValue(self, index, value):
    self.currentClientData[index] = value

  def save_clientData(self):
    if len(self.currentClientData.get("complete_name") or "") == 0:
      show_warning_dialog(self.parent.page, "Información incompleta", "No puedes dejar vacia la siguiente casilla:\n  » Nombre completo")
      return
    if len(self.currentClientData.get("contact_numb") or "") == 0:
      show_warning_dialog(self.parent.page, "Información incompleta", "No puedes dejar vacia la siguiente casilla:\n  » Contacto telefónico")
      return
    if len(self.currentClientData.get("vehicle_type") or "") == 0:
      show_warning_dialog(self.parent.page, "Información incompleta", "No puedes dejar vacia la siguiente elección:\n  » Tipo de vehiculo")
      return
    if len(self.currentClientData.get("plate_numb") or "") == 0:
      show_warning_dialog(self.parent.page, "Información incompleta", "No puedes dejar vacia la siguiente casilla:\n  » Placa del vehiculo")
      return
    if len(self.currentClientData.get("comment") or "") == 0:
      self.currentClientData["comment"] = None

    duplicate_control_query = self.parent.dbconn.R('SELECT id, complete_name FROM monthly_clients WHERE plate_numb = "' + self.currentClientData["plate_numb"] + '"')

    if len(duplicate_control_query) > 0:

      def aux_updateClientData(self, clientData):
        self.parent.dbconn.CUD("UPDATE monthly_clients SET complete_name = '" + clientData["complete_name"] + "', contact_numb = '" + clientData["contact_numb"] + "', vehicle_type = '" + clientData["vehicle_type"] + "', plate_numb = '" + clientData["plate_numb"] + "', comment = " + (("'" + clientData["comment"] + "'") if clientData["comment"] else "NULL") + " WHERE id = " + str(clientData["id"]))
        show_info_dialog(self.parent.page, "Cliente actualizado", "Se ha actualizado exitosamente el siguiente cliente:\n  » " + clientData["complete_name"])
        self.clientTableRef.rows = self._invoke_rows
        self._clear_inputs
        self.parent.page.update()

      show_confirm_dialog(
        self.parent.page, "Cliente encontrado", "Ya existe un cliente mensual registrado con la placa (" + self.currentClientData["plate_numb"] + ")\n  » (#" + str(duplicate_control_query[0]["id"]) + ") " + duplicate_control_query[0]["complete_name"] + "\n\nQuieres actualizar sus datos?",
        lambda: aux_updateClientData(self, self.currentClientData),
        lambda: (self._clear_inputs, self.parent.page.update())
      )

    else:

      self.parent.dbconn.CUD("INSERT INTO monthly_clients (complete_name, contact_numb, vehicle_type, plate_numb, comment) VALUES (?, ?, ?, ?, ?)", (
        self.currentClientData["complete_name"],
        self.currentClientData["contact_numb"],
        self.currentClientData["vehicle_type"],
        self.currentClientData["plate_numb"],
        self.currentClientData["comment"],
      ))

      show_info_dialog(
        self.parent.page,
        "Datos guardados",
        "Se ha almacenado con exito la información"
      )

      self.clientTableRef.rows.append(self._create_datarow(
        self.parent.dbconn.R('SELECT id FROM monthly_clients WHERE plate_numb = "' + self.currentClientData["plate_numb"] + '"')[0]["id"],
        self.currentClientData["complete_name"],
        self.currentClientData["contact_numb"],
        self.vehicleTypeRef[self.currentClientData["vehicle_type"]],
        self.currentClientData["plate_numb"],
        self.currentClientData["comment"]
      ))

      self._clear_inputs
      self.parent.page.update()

  def delete_clientData(self, col_id, col_name):

    def aux_deleter(self, col_id, col_name):
      if self.parent.dbconn.CUD(f"DELETE FROM monthly_clients WHERE id = '{col_id}'") > 0:
        self.clientTableRef.rows = self._invoke_rows
        show_info_dialog(self.parent.page, "Datos eliminados", "Se ha eliminado con éxito el siguiente cliente:\n  » " + col_name)
      else:
        show_warning_dialog(self.parent.page, "Error de datos", "No se ha podido eliminar al cliente " + col_name)
      self.parent.page.update()

    show_confirm_dialog(
      self.parent.page,
      "Eliminación de cliente",
      "Quieres eliminar al siguiente cliente?\n  » " + col_name,
      lambda: aux_deleter(self, col_id, col_name),
      lambda: None
    )

  def update_clientTable(self, col_id):
    clientData = self.parent.dbconn.R(f"SELECT * FROM monthly_clients WHERE id = '{col_id}'")
    if len(clientData) == 1:
      self.currentClientData = clientData = clientData[0]
      self.clientInputRef["complete_name"].value = clientData["complete_name"]
      self.clientInputRef["contact_numb"].value = clientData["contact_numb"]
      self.clientInputRef["vehicle_type"].value = clientData["vehicle_type"]
      self.clientInputRef["plate_numb"].value = clientData["plate_numb"]
      self.clientInputRef["comment"].value = clientData["comment"]

  #..................#

  def show_clientComment(self, col_name, col_com):
    if col_com:
      show_info_dialog(self.parent.page, f"Comentario para {col_name}", col_com, 500)
    else:
      show_warning_dialog(self.parent.page, "Sin comentario", f"Actualmente el cliente {col_name}\nno tiene un comentario registrado")
