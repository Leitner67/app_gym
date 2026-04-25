import flet as ft
import home_view
import agenda_view
import calories_view


def main(page: ft.Page):
    page.title = "GymTrack - Tu compañero de entrenamiento"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0D0D0D"
    page.padding = 0
    page.window.width = 400
    page.window.height = 700
    page.window.resizable = False

    page.theme = ft.Theme(
        color_scheme=ft.ColorScheme(
            primary="#C8FF00",
            secondary="#FF4500",
            surface="#1A1A1A",
        )
    )
    def cargar_vista(idx: int):
        vistas = {
            0: home_view.build,
            1: agenda_view.build,
            2: calories_view.build,
        }
        contenido.content = vistas[idx](navegar)
        page.update()

    def navegar(idx: int):
        page.navigation_bar.selected_index = idx
        cargar_vista(idx)
        page.update()
    contenido = ft.Container(expand=True)

    def on_nav_change(e):
        cargar_vista(page.navigation_bar.selected_index)

    page.navigation_bar = ft.NavigationBar(
        selected_index=0,
        bgcolor="#141414",
        indicator_color="#C8FF00",
        indicator_shape=ft.RoundedRectangleBorder(radius=12),
        on_change=on_nav_change,
        destinations=[
            ft.NavigationBarDestination(
                icon=ft.Icons.HOME_OUTLINED,
                selected_icon=ft.Icons.HOME_ROUNDED,
                label="Inicio",
            ),
            ft.NavigationBarDestination(
                icon=ft.Icons.CALENDAR_MONTH_OUTLINED,
                selected_icon=ft.Icons.CALENDAR_MONTH,
                label="Agenda",
            ),
            ft.NavigationBarDestination(
                icon=ft.Icons.LOCAL_FIRE_DEPARTMENT_OUTLINED,
                selected_icon=ft.Icons.LOCAL_FIRE_DEPARTMENT,
                label="Calorías",
            ),
        ],
    )



    page.add(contenido)
    cargar_vista(0)


ft.run(main)