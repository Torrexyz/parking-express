import flet as ft

####################

class MonthlysView:

  def __init__(self, parent):
    self.parent = parent
    self.route = "/monthlys"
    self.currentClientData = {}

  #..................#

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
                      value="» Nuevo Cliente «",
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

                  ft.TextField(
                    label="Nombre completo",
                    margin=ft.Margin.only(bottom=15),
                    on_change=lambda evnt: self.set_clientValue("complete_name", evnt.data)
                  ),

                  ft.TextField(
                    label="Contacto telefónico",
                    margin=ft.Margin.only(bottom=15),
                    on_change=lambda evnt: self.set_clientValue("contact_numb", evnt.data)
                  ),

                  ft.RadioGroup(
                    content=ft.Column(
                      margin=ft.Margin.only(bottom=15, left=10),
                      controls=[
                        ft.Text(value="Tipo de vehiculo", size=16),
                        ft.Radio(value="VH1", label="Camioneta"),
                        ft.Radio(value="VH2", label="Sedan"),
                        ft.Radio(value="VH3", label="Moto"),
                        ft.Radio(value="VH0", label="Otro")
                      ]
                    ),
                    on_change=lambda evnt: self.set_clientValue("vehicle_type", evnt.data)
                  ),

                  ft.TextField(
                    label="Placa del vehiculo",
                    margin=ft.Margin.only(bottom=15),
                    on_change=lambda evnt: self.set_clientValue("plate_numb", evnt.data)
                  ),

                  ft.TextField(
                    label="Comentarios (opcional)",
                    multiline=True,
                    margin=ft.Margin.only(bottom=15),
                    width=350,
                    on_change=lambda evnt: self.set_clientValue("comments", evnt.data)
                  ),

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
                    controls=[
                      ft.DataTable(
                        columns=[
                          ft.DataColumn(ft.Text("Id"), heading_row_alignment=ft.MainAxisAlignment.CENTER),
                          ft.DataColumn(ft.Text("Nombre"), heading_row_alignment=ft.MainAxisAlignment.CENTER),
                          ft.DataColumn(ft.Text("Teléfono"), heading_row_alignment=ft.MainAxisAlignment.CENTER),
                          ft.DataColumn(ft.Text("Vehículo"), heading_row_alignment=ft.MainAxisAlignment.CENTER),
                          ft.DataColumn(ft.Text("Placa"), heading_row_alignment=ft.MainAxisAlignment.CENTER),
                          ft.DataColumn(ft.Text("Comentarios"), heading_row_alignment=ft.MainAxisAlignment.CENTER),
                          ft.DataColumn(ft.Text("Editar"), heading_row_alignment=ft.MainAxisAlignment.CENTER),
                          ft.DataColumn(ft.Text("Eliminar"), heading_row_alignment=ft.MainAxisAlignment.CENTER)
                        ],
                        rows=self._invoke_rows,
                        margin=ft.Margin.only(bottom=10)
                      )
                    ],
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

  def _create_datarow(self, col_id, col_name, col_cel, col_vh, col_plate, col_com):
    return ft.DataRow(
      cells=[
        ft.DataCell(ft.Column(controls=ft.Text(col_id), scroll=ft.ScrollMode.AUTO, alignment=ft.MainAxisAlignment.CENTER)),
        ft.DataCell(ft.Column(controls=ft.Text(col_name), scroll=ft.ScrollMode.AUTO, width=150, alignment=ft.MainAxisAlignment.CENTER)),
        ft.DataCell(ft.Column(controls=ft.Text(col_cel), scroll=ft.ScrollMode.AUTO, alignment=ft.MainAxisAlignment.CENTER)),
        ft.DataCell(ft.Column(controls=ft.Text(col_vh), scroll=ft.ScrollMode.AUTO, alignment=ft.MainAxisAlignment.CENTER)),
        ft.DataCell(ft.Column(controls=ft.Text(col_plate), scroll=ft.ScrollMode.AUTO, alignment=ft.MainAxisAlignment.CENTER)),
        ft.DataCell(ft.Column(controls=ft.Text(col_com), scroll=ft.ScrollMode.AUTO, width=300)),
        ft.DataCell(ft.Row(ft.Icon(ft.Icons.EDIT, color="#FFD230"), alignment=ft.MainAxisAlignment.CENTER)),
        ft.DataCell(ft.Row(ft.Icon(ft.Icons.DELETE, color="#FB2C36"), alignment=ft.MainAxisAlignment.CENTER))
      ]
    )
  
  @property
  def _invoke_rows(self):
    return [
      self._create_datarow(1, "Jorge Andres Villan Arevalo", "3146454576", "Camioneta", "DER-345", "Lorem ipsum es un texto de relleno estándar\nLorem ipsum es un texto de relleno estándar\nLorem ipsum es un texto de relleno estándar"),
      self._create_datarow(2, "Jorge Andres Villan Arevalo", "3146454576", "Camioneta", "DER-345", "Lorem ipsum es un texto de relleno estándar\nLorem ipsum es un texto de relleno estándar\nLorem ipsum es un texto de relleno estándar"),
      self._create_datarow(3, "Jorge Andres Villan Arevalo", "3146454576", "Camioneta", "DER-345", "Lorem ipsum es un texto de relleno estándar\nLorem ipsum es un texto de relleno estándar\nLorem ipsum es un texto de relleno estándar")
    ]
  
  #..................#

  def set_clientValue(self, index, value):
    self.currentClientData[index] = value

  def save_clientData(self):
    print(self.currentClientData)

  def update_clientTable(self):
    pass
