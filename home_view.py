import flet as ft
import random

FRASES = [
    "Sin dolor, no hay ganancia 💪",
    "Cada rep cuenta. Cada día importa.",
    "Tu único competidor eres tú de ayer.",
    "El gym no falla, tú no falles al gym.",
    "Levanta más, quéjate menos. 🔥",
    "Consistencia > Intensidad. Siempre.",
]


def build(navegar) -> ft.Control:

    banner = ft.Container(
        height=210,
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
        border_radius=ft.border_radius.only(bottom_left=28, bottom_right=28),
        content=ft.Stack(
            controls=[
                ft.Container(
                    expand=True,
                    gradient=ft.LinearGradient(
                        begin=ft.Alignment.TOP_LEFT,
                        end=ft.Alignment.BOTTOM_RIGHT,
                        colors=["#1C3300", "#0D0D0D"],
                    ),
                ),
                ft.Container(
                    width=180, height=180,
                    right=-40, top=-40,
                    border_radius=90,
                    bgcolor="#C8FF0015",
                ),
                ft.Container(
                    left=24, bottom=24,
                    content=ft.Column(
                        spacing=4,
                        controls=[
                            ft.Row(
                                spacing=8,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Icon(ft.Icons.FITNESS_CENTER, color="#C8FF00", size=20),
                                    ft.Text("GYMTRACK", size=36, weight=ft.FontWeight.W_900, color="#C8FF00"),
                                ],
                            ),
                            ft.Text("Tu entrenamiento. Tu ritmo.", size=13, color="#888888"),
                        ],
                    ),
                ),
            ],
        ),
    )

    frase_card = ft.Container(
        margin=ft.margin.symmetric(horizontal=16),
        padding=16,
        bgcolor="#1A1A1A",
        border_radius=16,
        border=ft.border.all(1, "#C8FF0033"),
        content=ft.Row(
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(ft.Icons.FORMAT_QUOTE, color="#C8FF0055", size=26),
                ft.Text(random.choice(FRASES), size=13, color="#DDDDDD", italic=True, expand=True),
            ],
        ),
    )

    def quick_card(icono, titulo, sub, color, idx):
        return ft.GestureDetector(
            on_tap=lambda e, i=idx: navegar(i),
            content=ft.Container(
                expand=True,
                padding=20,
                bgcolor="#1A1A1A",
                border_radius=20,
                border=ft.border.all(1, color + "44"),
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,
                    controls=[
                        ft.Container(
                            padding=12,
                            bgcolor=color + "22",
                            border_radius=14,
                            content=ft.Icon(icono, color=color, size=28),
                        ),
                        ft.Text(titulo, size=14, weight=ft.FontWeight.BOLD, color="#FFFFFF"),
                        ft.Text(sub, size=11, color="#666666"),
                    ],
                ),
            ),
        )

    cards_row = ft.Row(
        spacing=12,
        controls=[
            quick_card(ft.Icons.CALENDAR_MONTH, "Agenda", "Mis rutinas", "#C8FF00", 1),
            quick_card(ft.Icons.LOCAL_FIRE_DEPARTMENT, "Calorías", "Contador", "#FF4500", 2),
        ],
    )

    def stat_card(valor, label, color, icono):
        return ft.Container(
            expand=True,
            padding=14,
            bgcolor="#1A1A1A",
            border_radius=16,
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=4,
                controls=[
                    ft.Icon(icono, color=color, size=20),
                    ft.Text(valor, size=20, weight=ft.FontWeight.W_900, color=color),
                    ft.Text(label, size=10, color="#666666"),
                ],
            ),
        )

    stats_row = ft.Row(
        spacing=10,
        controls=[
            stat_card("0", "Entrenos", "#C8FF00", ft.Icons.FITNESS_CENTER),
            stat_card("0", "kcal", "#FF4500", ft.Icons.LOCAL_FIRE_DEPARTMENT),
            stat_card("0", "Racha", "#00CFFF", ft.Icons.BOLT),
        ],
    )

    btn_empezar = ft.Container(
        on_click=lambda e: navegar(1),
        padding=ft.padding.symmetric(vertical=16),
        bgcolor="#C8FF00",
        border_radius=14,
        alignment=ft.Alignment.CENTER,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
            controls=[
                ft.Icon(ft.Icons.PLAY_ARROW_ROUNDED, color="#0D0D0D", size=20),
                ft.Text("EMPEZAR ENTRENAMIENTO", size=13, weight=ft.FontWeight.W_900, color="#0D0D0D"),
            ],
        ),
    )

    return ft.Column(
        scroll=ft.ScrollMode.AUTO,
        spacing=0,
        controls=[
            banner,
            ft.Container(height=14),
            frase_card,
            ft.Container(
                padding=ft.padding.symmetric(horizontal=16, vertical=12),
                content=ft.Column(
                    spacing=14,
                    controls=[
                        ft.Text("Acceso rápido", size=15, weight=ft.FontWeight.BOLD, color="#FFFFFF"),
                        cards_row,
                        ft.Divider(color="#2A2A2A", height=1),
                        ft.Text("Tu progreso de hoy", size=15, weight=ft.FontWeight.BOLD, color="#FFFFFF"),
                        stats_row,
                        ft.Container(height=2),
                        btn_empezar,
                    ],
                ),
            ),
        ],
    )