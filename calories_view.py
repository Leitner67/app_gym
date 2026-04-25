import flet as ft

META_CALORIAS = 2000

COMIDAS = [
    ("🍗 Pollo plancha", 165),
    ("🥚 Huevo entero", 70),
    ("🍚 Arroz (1 taza)", 200),
    ("🥦 Brócoli (100g)", 34),
    ("🍌 Plátano", 89),
    ("🥛 Leche (1 vaso)", 150),
    ("🧀 Queso (30g)", 110),
    ("🍞 Pan integral", 80),
    ("🥜 Maní (30g)", 170),
    ("🍎 Manzana", 95),
    ("🥩 Carne res (100g)", 250),
    ("🐟 Atún lata", 130),
    ("🫙 Yogur griego", 100),
    ("🥑 Aguacate (1/2)", 120),
]

EJERCICIOS = [
    ("🏃 Correr 30min", -300),
    ("🚴 Ciclismo 30min", -250),
    ("💪 Pesas 30min", -180),
    ("🧘 Yoga 30min", -100),
    ("🏊 Nadar 30min", -270),
    ("⚡ HIIT 20min", -220),
    ("🚶 Caminar 30min", -120),
    ("🥊 Boxeo 30min", -300),
]


def build(navegar) -> ft.Control:

    registros = []

    lista_ref     = ft.Ref[ft.Column]()
    total_ref     = ft.Ref[ft.Text]()
    barra_ref     = ft.Ref[ft.ProgressBar]()
    balance_ref   = ft.Ref[ft.Text]()
    consumido_ref = ft.Ref[ft.Text]()
    quemado_ref   = ft.Ref[ft.Text]()
    presets_ref   = ft.Ref[ft.Container]()

    campo_nombre = ft.TextField(
        hint_text="Nombre del alimento",
        bgcolor="#1E1E1E", border_color="#333333",
        focused_border_color="#FF4500", color="#FFFFFF",
        hint_style=ft.TextStyle(color="#555555"),
        prefix_icon=ft.Icons.RESTAURANT,
        expand=True,
    )
    campo_kcal = ft.TextField(
        hint_text="kcal",
        bgcolor="#1E1E1E", border_color="#333333",
        focused_border_color="#FF4500", color="#FFFFFF",
        hint_style=ft.TextStyle(color="#555555"),
        width=85, keyboard_type=ft.KeyboardType.NUMBER,
    )

    def total_consumido():
        return sum(r["kcal"] for r in registros if r["kcal"] > 0)

    def total_quemado():
        return abs(sum(r["kcal"] for r in registros if r["kcal"] < 0))

    def balance():
        return total_consumido() - total_quemado()

    def color_actual():
        b = balance()
        if b > META_CALORIAS: return "#FF4500"
        if b > META_CALORIAS * 0.85: return "#FF9500"
        return "#C8FF00"

    def actualizar_totales():
        c = color_actual()
        total_ref.current.value     = str(balance())
        total_ref.current.color     = c
        barra_ref.current.value     = max(0.0, min(balance() / META_CALORIAS, 1.0))
        barra_ref.current.color     = c
        balance_ref.current.value   = f"de {META_CALORIAS} kcal meta diaria"
        consumido_ref.current.value = f"↑ {total_consumido()} consumidas"
        quemado_ref.current.value   = f"↓ {total_quemado()} quemadas"
        total_ref.current.update()
        barra_ref.current.update()
        balance_ref.current.update()
        consumido_ref.current.update()
        quemado_ref.current.update()

    def card_registro(r, idx):
        es_ej = r["kcal"] < 0
        color = "#00CFFF" if es_ej else "#C8FF00"
        icono = ft.Icons.DIRECTIONS_RUN if es_ej else ft.Icons.RESTAURANT
        return ft.Container(
            padding=ft.padding.symmetric(horizontal=12, vertical=10),
            bgcolor="#1A1A1A", border_radius=12,
            content=ft.Row(
                spacing=10,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(width=4, height=36, bgcolor=color, border_radius=4),
                    ft.Icon(icono, color=color + "88", size=18),
                    ft.Text(r["nombre"], size=13, color="#FFFFFF", expand=True),
                    ft.Text(
                        f"{'−' if es_ej else '+'}{abs(r['kcal'])} kcal",
                        size=13, weight=ft.FontWeight.BOLD, color=color,
                    ),
                    ft.IconButton(
                        icon=ft.Icons.CLOSE_ROUNDED,
                        icon_color="#555555", icon_size=16,
                        on_click=lambda e, i=idx: eliminar(i),
                    ),
                ],
            ),
        )

    def render_lista():
        if not registros:
            return [ft.Container(
                padding=32,
                alignment=ft.Alignment.CENTER,
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,
                    controls=[
                        ft.Icon(ft.Icons.NO_MEALS_ROUNDED, size=60, color="#333333"),
                        ft.Text("Sin registros hoy", size=13, color="#555555"),
                        ft.Text("Toca un alimento o ejercicio ↑", size=11, color="#444444"),
                    ],
                ),
            )]
        return [card_registro(r, i) for i, r in enumerate(registros)]

    def agregar(nombre, kcal):
        if not nombre: return
        registros.append({"nombre": nombre, "kcal": kcal})
        lista_ref.current.controls = render_lista()
        lista_ref.current.update()
        actualizar_totales()

    def eliminar(idx):
        registros.pop(idx)
        lista_ref.current.controls = render_lista()
        lista_ref.current.update()
        actualizar_totales()

    def agregar_manual(e):
        try:
            k = int(campo_kcal.value.strip())
            n = campo_nombre.value.strip() or "Sin nombre"
            agregar(n, k)
            campo_nombre.value = ""
            campo_kcal.value = ""
            campo_nombre.update()
            campo_kcal.update()
        except ValueError:
            pass

    def chip_preset(nombre, kcal):
        es_ej = kcal < 0
        color_bg     = "#00CFFF18" if es_ej else "#C8FF0018"
        color_border = "#00CFFF"   if es_ej else "#C8FF00"
        return ft.GestureDetector(
            on_tap=lambda e, n=nombre, k=kcal: agregar(n, k),
            content=ft.Container(
                padding=ft.padding.symmetric(horizontal=12, vertical=8),
                bgcolor=color_bg, border_radius=20,
                border=ft.border.all(1, color_border),
                content=ft.Text(
                    f"{nombre}  {'−' if es_ej else '+'}{abs(kcal)}",
                    size=11, color="#CCCCCC",
                ),
            ),
        )

    def get_presets_wrap(idx):
        lista = COMIDAS if idx == 0 else EJERCICIOS
        return ft.Row(
            wrap=True,
            spacing=8,
            run_spacing=8,
            controls=[chip_preset(n, k) for n, k in lista],
        )

    def cambiar_tab(idx):
        presets_ref.current.content = get_presets_wrap(idx)
        presets_ref.current.update()

    header = ft.Container(
        padding=ft.padding.only(left=20, right=20, top=20, bottom=16),
        bgcolor="#141414",
        content=ft.Column(
            spacing=10,
            controls=[
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.LOCAL_FIRE_DEPARTMENT, color="#FF4500", size=22),
                        ft.Container(width=8),
                        ft.Text("Contador de Calorías", size=13, color="#777777"),
                    ],
                ),
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.END,
                    controls=[
                        ft.Text(ref=total_ref, value="0", size=52,
                                weight=ft.FontWeight.W_900, color="#C8FF00"),
                        ft.Container(
                            padding=ft.padding.only(bottom=10, left=6),
                            content=ft.Text("kcal", size=18, color="#555555",
                                            weight=ft.FontWeight.BOLD),
                        ),
                    ],
                ),
                ft.Text(ref=balance_ref,
                        value=f"de {META_CALORIAS} kcal meta diaria",
                        size=12, color="#666666"),
                ft.ProgressBar(
                    ref=barra_ref, value=0,
                    color="#C8FF00", bgcolor="#2A2A2A",
                    border_radius=10, height=10,
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(ref=consumido_ref, value="↑ 0 consumidas", size=11, color="#C8FF00"),
                        ft.Text(ref=quemado_ref,   value="↓ 0 quemadas",   size=11, color="#00CFFF"),
                    ],
                ),
            ],
        ),
    )

    tabs_row = ft.Row(
        spacing=8,
        controls=[
            ft.GestureDetector(
                on_tap=lambda e: cambiar_tab(0),
                content=ft.Container(
                    padding=ft.padding.symmetric(horizontal=16, vertical=9),
                    bgcolor="#C8FF00", border_radius=20,
                    content=ft.Text("🍗 Comidas", size=12, weight=ft.FontWeight.BOLD, color="#0D0D0D"),
                ),
            ),
            ft.GestureDetector(
                on_tap=lambda e: cambiar_tab(1),
                content=ft.Container(
                    padding=ft.padding.symmetric(horizontal=16, vertical=9),
                    bgcolor="#1A1A1A", border_radius=20,
                    border=ft.border.all(1, "#333333"),
                    content=ft.Text("🏃 Ejercicios", size=12, weight=ft.FontWeight.BOLD, color="#AAAAAA"),
                ),
            ),
        ],
    )

    formulario = ft.Container(
        padding=16, bgcolor="#141414",
        border=ft.border.only(top=ft.BorderSide(1, "#2A2A2A")),
        content=ft.Column(
            spacing=10,
            controls=[
                ft.Text("Agregar manualmente", size=12, color="#777777"),
                ft.Row(controls=[campo_nombre, campo_kcal], spacing=8),
                ft.Container(
                    on_click=agregar_manual,
                    padding=ft.padding.symmetric(vertical=14),
                    bgcolor="#FF4500", border_radius=12,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=6,
                        controls=[
                            ft.Icon(ft.Icons.ADD_ROUNDED, color="#FFFFFF", size=18),
                            ft.Text("AGREGAR", size=13, weight=ft.FontWeight.W_900, color="#FFFFFF"),
                        ],
                    ),
                ),
            ],
        ),
    )

    return ft.Column(
        spacing=0,
        controls=[
            header,
            ft.Container(
                padding=ft.padding.symmetric(horizontal=16, vertical=12),
                content=ft.Column(
                    spacing=12,
                    controls=[
                        ft.Text("Agrega rápido", size=13, weight=ft.FontWeight.BOLD, color="#AAAAAA"),
                        tabs_row,
                        ft.Container(ref=presets_ref, content=get_presets_wrap(0)),
                        ft.Divider(color="#2A2A2A", height=1),
                        ft.Text("Registros de hoy", size=14, weight=ft.FontWeight.BOLD, color="#FFFFFF"),
                        ft.Column(ref=lista_ref, controls=render_lista(), spacing=8),
                    ],
                ),
            ),
            formulario,
        ],
        scroll=ft.ScrollMode.AUTO,
    )