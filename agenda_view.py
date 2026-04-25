import flet as ft

DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

COLORES_DIA = {
    "Lunes":      "#C8FF00",
    "Martes":     "#FF4500",
    "Miércoles":  "#00CFFF",
    "Jueves":     "#FF9500",
    "Viernes":    "#C8FF00",
    "Sábado":     "#FF4500",
    "Domingo":    "#AA00FF",
}

RUTINAS_BASE = {
    "Lunes":     [("Sentadillas", "4 series · 12 reps · 60kg", "Piernas"), ("Prensa", "3 series · 15 reps · 80kg", "Piernas")],
    "Martes":    [("Press Banca", "4 series · 10 reps · 70kg", "Pecho"), ("Vuelos", "3 series · 12 reps · 12kg", "Pecho")],
    "Miércoles": [("Dominadas", "4 series · 8 reps", "Espalda"), ("Remo con barra", "3 series · 10 reps · 50kg", "Espalda")],
    "Jueves":    [("Curl bíceps", "3 series · 12 reps · 15kg", "Brazos"), ("Martillo", "3 series · 15 reps · 12kg", "Brazos")],
    "Viernes":   [("Press Militar", "4 series · 10 reps · 40kg", "Hombros"), ("Elevaciones lat.", "3 series · 15 reps · 8kg", "Hombros")],
    "Sábado":    [("Cardio HIIT", "20 min", "Cardio"), ("Planchas", "3 series · 1 min", "Core")],
    "Domingo":   [],
}

GRUPOS = ["Pecho", "Espalda", "Piernas", "Hombros", "Brazos", "Core", "Cardio", "Otro"]


def build(navegar) -> ft.Control:

    rutinas = {d: list(e) for d, e in RUTINAS_BASE.items()}
    dia_actual = [DIAS[0]]

    lista_ref  = ft.Ref[ft.Column]()
    titulo_ref = ft.Ref[ft.Text]()
    sub_ref    = ft.Ref[ft.Text]()
    chips_ref  = ft.Ref[ft.Row]()
    error_ref  = ft.Ref[ft.Text]()

    campo_nombre = ft.TextField(
        hint_text="Ej: Sentadillas",
        bgcolor="#1E1E1E", border_color="#333333",
        focused_border_color="#C8FF00", color="#FFFFFF",
        hint_style=ft.TextStyle(color="#555555"),
        prefix_icon=ft.Icons.FITNESS_CENTER,
        expand=True,
    )
    campo_series = ft.TextField(
        hint_text="Series",
        bgcolor="#1E1E1E", border_color="#333333",
        focused_border_color="#C8FF00", color="#FFFFFF",
        hint_style=ft.TextStyle(color="#555555"),
        keyboard_type=ft.KeyboardType.NUMBER, width=80,
    )
    campo_reps = ft.TextField(
        hint_text="Reps",
        bgcolor="#1E1E1E", border_color="#333333",
        focused_border_color="#C8FF00", color="#FFFFFF",
        hint_style=ft.TextStyle(color="#555555"),
        keyboard_type=ft.KeyboardType.NUMBER, width=75,
    )
    campo_peso = ft.TextField(
        hint_text="kg",
        bgcolor="#1E1E1E", border_color="#333333",
        focused_border_color="#C8FF00", color="#FFFFFF",
        hint_style=ft.TextStyle(color="#555555"),
        keyboard_type=ft.KeyboardType.NUMBER, width=70,
    )
    dropdown_grupo = ft.Dropdown(
        options=[ft.dropdown.Option(g) for g in GRUPOS],
        value="Otro",
        bgcolor="#1E1E1E", border_color="#333333",
        focused_border_color="#C8FF00", color="#FFFFFF",
        width=130, text_size=13,
    )

    def card_ejercicio(nombre, resumen, grupo, dia, idx):
        color = COLORES_DIA[dia]
        return ft.Container(
            margin=ft.margin.only(bottom=2),
            padding=ft.padding.symmetric(horizontal=14, vertical=12),
            bgcolor="#1A1A1A", border_radius=14,
            border=ft.border.all(1, "#2A2A2A"),
            content=ft.Row(
                spacing=10,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(width=4, height=44, bgcolor=color, border_radius=4),
                    ft.Column(
                        spacing=4, expand=True,
                        controls=[
                            ft.Text(nombre, size=14, weight=ft.FontWeight.BOLD, color="#FFFFFF"),
                            ft.Row(
                                spacing=6,
                                wrap=True,
                                controls=[
                                    ft.Container(
                                        padding=ft.padding.symmetric(horizontal=8, vertical=3),
                                        bgcolor=color + "22", border_radius=20,
                                        content=ft.Text(resumen, size=11, color=color),
                                    ),
                                    ft.Container(
                                        padding=ft.padding.symmetric(horizontal=8, vertical=3),
                                        bgcolor="#FFFFFF11", border_radius=20,
                                        content=ft.Text(grupo, size=10, color="#888888"),
                                    ),
                                ],
                            ),
                        ],
                    ),
                    ft.IconButton(
                        icon=ft.Icons.DELETE_OUTLINE_ROUNDED,
                        icon_color="#FF4500", icon_size=20,
                        on_click=lambda e, i=idx, d=dia: eliminar(d, i),
                    ),
                ],
            ),
        )

    def render():
        dia = dia_actual[0]
        items = rutinas[dia]
        if not items:
            return [ft.Container(
                padding=40,
                alignment=ft.Alignment.CENTER,
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,
                    controls=[
                        ft.Icon(ft.Icons.EVENT_NOTE_OUTLINED, size=60, color="#333333"),
                        ft.Text("Sin ejercicios para este día", size=13, color="#555555"),
                        ft.Text("Agrega tu primera rutina ↓", size=11, color="#444444"),
                    ],
                ),
            )]
        return [card_ejercicio(n, s, g, dia, i) for i, (n, s, g) in enumerate(items)]

    def actualizar_lista():
        lista_ref.current.controls = render()
        lista_ref.current.update()

    def actualizar_header():
        dia = dia_actual[0]
        titulo_ref.current.value = dia
        sub_ref.current.value = f"{len(rutinas[dia])} ejercicio(s) programado(s)"
        titulo_ref.current.update()
        sub_ref.current.update()

    def mostrar_error(msg):
        error_ref.current.value = msg
        error_ref.current.update()

    def agregar(e):
        nombre = campo_nombre.value.strip()
        grupo  = dropdown_grupo.value or "Otro"

        try:
            series = int(campo_series.value.strip())   if campo_series.value.strip() else 0
            reps   = int(campo_reps.value.strip())     if campo_reps.value.strip()   else 0
            peso   = float(campo_peso.value.strip())   if campo_peso.value.strip()   else 0.0
        except ValueError:
            mostrar_error("⚠️ Series, reps y peso deben ser números válidos.")
            return

        if not nombre:
            mostrar_error("⚠️ Escribe el nombre del ejercicio.")
            return
        if series < 0 or reps < 0 or peso < 0:
            mostrar_error("⚠️ Los valores no pueden ser negativos.")
            return
        if series > 1000 or reps > 1000 or peso > 5000:
            mostrar_error("⚠️ Valores irreales detectados 😅 Revísalos.")
            return

        mostrar_error("")

        partes = []
        if series: partes.append(f"{series} series")
        if reps:   partes.append(f"{reps} reps")
        if peso:   partes.append(f"{peso}kg")
        resumen = " · ".join(partes) if partes else "—"

        rutinas[dia_actual[0]].append((nombre, resumen, grupo))

        for campo in [campo_nombre, campo_series, campo_reps, campo_peso]:
            campo.value = ""
            campo.update()

        actualizar_lista()
        actualizar_header()

    def eliminar(dia, idx):
        rutinas[dia].pop(idx)
        actualizar_lista()
        actualizar_header()

    def cambiar_dia(dia):
        dia_actual[0] = dia
        mostrar_error("")
        actualizar_header()
        actualizar_lista()
        chips_ref.current.controls = [chip(d) for d in DIAS]
        chips_ref.current.update()

    def chip(dia):
        color = COLORES_DIA[dia]
        activo = dia == dia_actual[0]
        return ft.GestureDetector(
            on_tap=lambda e, d=dia: cambiar_dia(d),
            content=ft.Container(
                padding=ft.padding.symmetric(horizontal=14, vertical=9),
                bgcolor=color if activo else "#1A1A1A",
                border_radius=20,
                border=ft.border.all(1, color if not activo else "transparent"),
                content=ft.Text(
                    dia[:3].upper(), size=11, weight=ft.FontWeight.BOLD,
                    color="#0D0D0D" if activo else "#777777",
                ),
            ),
        )

    return ft.Column(
        spacing=0, expand=True,
        controls=[
            ft.Container(
                padding=ft.padding.only(left=20, right=20, top=20, bottom=14),
                bgcolor="#141414",
                content=ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.CALENDAR_MONTH, color="#C8FF00", size=22),
                        ft.Container(width=10),
                        ft.Column(
                            spacing=2, expand=True,
                            controls=[
                                ft.Text(ref=titulo_ref, value=DIAS[0], size=26,
                                        weight=ft.FontWeight.W_900, color="#C8FF00"),
                                ft.Text(ref=sub_ref,
                                        value=f"{len(rutinas[DIAS[0]])} ejercicio(s) programado(s)",
                                        size=12, color="#777777"),
                            ],
                        ),
                    ],
                ),
            ),
            ft.Container(
                padding=ft.padding.symmetric(horizontal=16, vertical=10),
                content=ft.Row(
                    ref=chips_ref,
                    controls=[chip(d) for d in DIAS],
                    scroll=ft.ScrollMode.AUTO,
                    spacing=8,
                ),
            ),
            ft.Container(
                padding=ft.padding.symmetric(horizontal=16),
                expand=True,
                content=ft.Column(
                    ref=lista_ref, controls=render(),
                    spacing=8, scroll=ft.ScrollMode.AUTO,
                ),
            ),
            ft.Container(
                padding=16, bgcolor="#141414",
                border=ft.border.only(top=ft.BorderSide(1, "#2A2A2A")),
                content=ft.Column(
                    spacing=10,
                    controls=[
                        ft.Text("Agregar ejercicio", size=12, weight=ft.FontWeight.BOLD, color="#AAAAAA"),
                        ft.Row(controls=[campo_nombre]),
                        ft.Row(
                            spacing=8,
                            controls=[
                                ft.Column(spacing=2, controls=[ft.Text("Series", size=10, color="#777777"), campo_series]),
                                ft.Column(spacing=2, controls=[ft.Text("Reps",   size=10, color="#777777"), campo_reps]),
                                ft.Column(spacing=2, controls=[ft.Text("Peso",   size=10, color="#777777"), campo_peso]),
                            ],
                        ),
                        ft.Row(
                            spacing=8,
                            controls=[
                                dropdown_grupo,
                                ft.Container(
                                    expand=True,
                                    on_click=agregar,
                                    padding=ft.padding.symmetric(vertical=14),
                                    bgcolor="#C8FF00", border_radius=12,
                                    alignment=ft.Alignment.CENTER,
                                    content=ft.Row(
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        spacing=6,
                                        controls=[
                                            ft.Icon(ft.Icons.ADD_ROUNDED, color="#0D0D0D", size=18),
                                            ft.Text("AGREGAR", size=13, weight=ft.FontWeight.W_900, color="#0D0D0D"),
                                        ],
                                    ),
                                ),
                            ],
                        ),
                        ft.Text(ref=error_ref, value="", color="#FF4500", size=11),
                    ],
                ),
            ),
        ],
    )