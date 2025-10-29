import reflex as rx
import reflex as rx
from app.state import CrmState

NAV_ITEMS = [
    {"name": "Clientes", "icon": "users", "route": "/"},
    {"name": "Contactos", "icon": "contact", "route": "/contactos"},
    {"name": "Visitas", "icon": "calendar-check", "route": "#"},
]


def sidebar_item(item: dict) -> rx.Component:
    current_path = CrmState.router.page.path
    is_active = rx.cond(
        item["route"] == "/", current_path == "/", current_path.contains(item["route"])
    )
    return rx.el.a(
        rx.icon(item["icon"], class_name="h-5 w-5"),
        rx.el.span(item["name"], class_name="font-medium text-sm"),
        href=item["route"],
        class_name=rx.cond(
            is_active,
            "flex items-center gap-3 rounded-lg px-3 py-2 text-white bg-orange-600 transition-all",
            "flex items-center gap-3 rounded-lg px-3 py-2 text-gray-600 hover:bg-gray-100 transition-all",
        ),
    )


def sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.icon("briefcase", class_name="h-8 w-8 text-orange-600"),
                rx.el.h1("CRM App", class_name="text-2xl font-bold text-gray-800"),
                class_name="flex items-center gap-2 p-4 border-b border-gray-200",
            ),
            rx.el.nav(
                rx.foreach(NAV_ITEMS, sidebar_item), class_name="flex-1 p-4 space-y-2"
            ),
        ),
        class_name="hidden md:flex flex-col w-64 bg-white border-r border-gray-200 h-screen",
    )