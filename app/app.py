import reflex as rx
from app.state import CrmState
from app.components.sidebar import sidebar
from app.components.client_modal import client_modal
from app.components.delete_confirmation import delete_confirmation_dialog


def client_row(client: rx.Var) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            client["nombre"],
            class_name="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900",
        ),
        rx.el.td(
            client["empresa"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            client["email"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            client["telefono"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.button(
                    rx.icon("copy", class_name="h-4 w-4"),
                    on_click=lambda: CrmState.show_edit_client_modal(client),
                    class_name="p-1 text-gray-500 hover:text-orange-600",
                ),
                rx.el.button(
                    rx.icon("trash-2", class_name="h-4 w-4"),
                    on_click=lambda: CrmState.confirm_delete_client(client),
                    class_name="p-1 text-gray-500 hover:text-red-600",
                ),
                class_name="flex items-center justify-end gap-2",
            ),
            class_name="whitespace-nowrap px-6 py-4 text-right text-sm font-medium",
        ),
        on_double_click=lambda: CrmState.show_client_contacts(client["id"]),
        class_name=rx.cond(
            CrmState.selected_client_id == client["id"],
            "bg-orange-100 cursor-pointer",
            "bg-white hover:bg-gray-50 cursor-pointer",
        ),
    )


def index() -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.el.main(
            rx.el.div(
                rx.el.div(
                    rx.el.h1("Clientes", class_name="text-2xl font-bold text-gray-900"),
                    rx.el.button(
                        rx.icon("plus", class_name="mr-2 h-5 w-5"),
                        "Añadir Cliente",
                        on_click=CrmState.show_add_client_modal,
                        class_name="inline-flex items-center h-9 px-4 justify-center rounded-md bg-orange-600 text-white text-sm font-medium hover:bg-orange-700 shadow-sm",
                    ),
                    class_name="flex items-center justify-between mb-6",
                ),
                rx.cond(
                    CrmState.is_loading,
                    rx.el.div(
                        rx.el.div(
                            class_name="animate-spin rounded-full h-12 w-12 border-b-2 border-orange-600"
                        ),
                        class_name="flex justify-center items-center p-10",
                    ),
                    rx.cond(
                        CrmState.sorted_clients.length() > 0,
                        rx.el.div(
                            rx.el.table(
                                rx.el.thead(
                                    rx.el.tr(
                                        rx.el.th(
                                            "Nombre",
                                            class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                        ),
                                        rx.el.th(
                                            "Empresa",
                                            class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                        ),
                                        rx.el.th(
                                            "Email",
                                            class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                        ),
                                        rx.el.th(
                                            "Teléfono",
                                            class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                        ),
                                        rx.el.th("", class_name="px-6 py-3"),
                                    )
                                ),
                                rx.el.tbody(
                                    rx.foreach(CrmState.sorted_clients, client_row)
                                ),
                                class_name="min-w-full divide-y divide-gray-200 table-auto",
                            ),
                            rx.cond(
                                CrmState.selected_client_id != "",
                                rx.el.div(
                                    rx.el.h3(
                                        "Contactos del Cliente",
                                        class_name="text-lg font-semibold mt-6 mb-2",
                                    ),
                                    rx.el.ul(
                                        rx.foreach(
                                            CrmState.contacts_for_selected_client,
                                            lambda contact: rx.el.li(
                                                contact["nombre"],
                                                class_name="p-2 bg-gray-100 rounded-md",
                                            ),
                                        ),
                                        class_name="space-y-2",
                                    ),
                                    class_name="mt-4 p-4 border rounded-lg bg-white",
                                ),
                                None,
                            ),
                            class_name="overflow-hidden shadow ring-1 ring-black ring-opacity-5 sm:rounded-lg",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "No hay clientes para mostrar. ¡Añade uno nuevo para empezar!",
                                class_name="text-gray-500",
                            ),
                            class_name="flex justify-center items-center p-10 bg-gray-100 rounded-lg",
                        ),
                    ),
                ),
            ),
            class_name="flex-1 p-8 bg-gray-50",
        ),
        client_modal(),
        delete_confirmation_dialog(),
        class_name="flex h-screen bg-gray-50 font-['Roboto']",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
from app.pages.contactos import contactos

app.add_page(index, route="/", on_load=CrmState.load_data)
app.add_page(contactos, route="/contactos", on_load=CrmState.load_data)