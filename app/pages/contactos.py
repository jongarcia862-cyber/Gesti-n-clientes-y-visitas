import reflex as rx
from app.state import CrmState
from app.components.sidebar import sidebar
from app.components.contact_modal import contact_modal
from app.components.contact_delete_confirmation import (
    contact_delete_confirmation_dialog,
)


def contactos() -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.el.main(
            rx.el.div(
                rx.el.h1("Contactos", class_name="text-2xl font-bold text-gray-900"),
                _filters_and_actions(),
                _contacts_table(),
                class_name="space-y-6",
            ),
            class_name="flex-1 p-8 bg-gray-50",
        ),
        contact_modal(),
        contact_delete_confirmation_dialog(),
        class_name="flex h-screen bg-gray-50 font-['Roboto']",
    )


def _filters_and_actions() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.input(
                placeholder="Buscar contacto...",
                on_change=CrmState.set_contact_search_query.debounce(300),
                class_name="w-full md:w-64 rounded-md border-gray-300 shadow-sm focus:border-orange-500 focus:ring-orange-500 sm:text-sm",
            ),
            rx.el.select(
                rx.el.option("Todos los Clientes", value="all"),
                rx.foreach(
                    CrmState.clients,
                    lambda client: rx.el.option(client["nombre"], value=client["id"]),
                ),
                value=CrmState.contact_filter_client,
                on_change=CrmState.set_contact_filter_client,
                class_name="w-full md:w-64 rounded-md border-gray-300 shadow-sm focus:border-orange-500 focus:ring-orange-500 sm:text-sm",
            ),
            class_name="flex flex-col md:flex-row gap-4",
        ),
        rx.el.button(
            rx.icon("plus", class_name="mr-2 h-5 w-5"),
            "Añadir Contacto",
            on_click=CrmState.show_add_contact_modal,
            class_name="inline-flex items-center h-9 px-4 justify-center rounded-md bg-orange-600 text-white text-sm font-medium hover:bg-orange-700 shadow-sm",
        ),
        class_name="flex flex-col md:flex-row justify-between items-center",
    )


def _contacts_table() -> rx.Component:
    return rx.el.div(
        rx.el.table(
            rx.el.thead(
                rx.el.tr(
                    _table_header("Nombre"),
                    _table_header("Cliente"),
                    rx.el.th("Acciones", class_name="px-6 py-3 text-right"),
                )
            ),
            rx.el.tbody(rx.foreach(CrmState.filtered_contacts, _table_row)),
            class_name="min-w-full divide-y divide-gray-200 table-auto",
        ),
        class_name="overflow-hidden shadow ring-1 ring-black ring-opacity-5 sm:rounded-lg",
    )


def _table_header(text: str) -> rx.Component:
    return rx.el.th(
        text,
        scope="col",
        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
    )


def _table_row(contact: rx.Var) -> rx.Component:
    client_name = CrmState.client_map.get(
        contact["client_id"], {"nombre": "Cliente no encontrado"}
    )["nombre"]
    return rx.el.tr(
        rx.el.td(
            contact["nombre"],
            class_name="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900",
        ),
        rx.el.td(
            client_name, class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500"
        ),
        rx.el.td(
            rx.el.div(
                rx.el.button(
                    rx.icon("copy", class_name="h-4 w-4"),
                    on_click=lambda: CrmState.show_edit_contact_modal(contact),
                    class_name="p-1 text-gray-500 hover:text-orange-600",
                ),
                rx.el.button(
                    rx.icon("trash-2", class_name="h-4 w-4"),
                    on_click=lambda: CrmState.confirm_delete_contact(contact),
                    class_name="p-1 text-gray-500 hover:text-red-600",
                ),
                class_name="flex items-center justify-end gap-2",
            ),
            class_name="whitespace-nowrap px-6 py-4 text-right text-sm font-medium",
        ),
        class_name="bg-white hover:bg-gray-50",
    )