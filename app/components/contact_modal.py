import reflex as rx
from app.state import CrmState


def contact_modal() -> rx.Component:
    return rx.cond(
        CrmState.show_contact_modal,
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        rx.cond(
                            CrmState.is_editing_contact,
                            "Editar Contacto",
                            "Añadir Contacto",
                        ),
                        class_name="text-2xl font-bold text-gray-800",
                    ),
                    rx.el.button(
                        rx.icon("x", class_name="h-5 w-5"),
                        on_click=CrmState.close_contact_modal,
                        class_name="p-1 rounded-full hover:bg-gray-200",
                    ),
                    class_name="flex justify-between items-center pb-4 border-b border-gray-200 mb-6",
                ),
                rx.el.div(
                    _form_input(
                        "Nombre",
                        "contact_nombre",
                        CrmState.form_contact_nombre,
                        CrmState.set_form_contact_nombre,
                    ),
                    _form_input(
                        "Email",
                        "contact_email",
                        CrmState.form_contact_email,
                        CrmState.set_form_contact_email,
                        type="email",
                    ),
                    _form_input(
                        "Teléfono",
                        "contact_telefono",
                        CrmState.form_contact_telefono,
                        CrmState.set_form_contact_telefono,
                        type="tel",
                    ),
                    _form_input(
                        "Cargo",
                        "contact_cargo",
                        CrmState.form_contact_cargo,
                        CrmState.set_form_contact_cargo,
                    ),
                    _client_selector(),
                    class_name="space-y-4",
                ),
                rx.cond(
                    CrmState.form_contact_error != "",
                    rx.el.p(
                        CrmState.form_contact_error,
                        class_name="text-red-500 text-sm mt-4",
                    ),
                    None,
                ),
                rx.el.div(
                    rx.el.button(
                        "Cancelar",
                        on_click=CrmState.close_contact_modal,
                        class_name="h-9 px-4 justify-center rounded-md border border-gray-300 bg-white text-sm font-medium hover:bg-gray-50",
                    ),
                    rx.el.button(
                        "Guardar",
                        on_click=CrmState.save_contact,
                        class_name="h-9 px-4 justify-center rounded-md bg-orange-600 text-white text-sm font-medium hover:bg-orange-700 shadow-sm",
                    ),
                    class_name="flex justify-end gap-3 mt-8 pt-4 border-t border-gray-200",
                ),
                class_name="bg-white p-6 rounded-lg shadow-xl w-full max-w-lg",
            ),
            class_name="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4",
        ),
        None,
    )


def _form_input(
    label: str,
    name: str,
    value: rx.Var,
    on_change: rx.event.EventHandler,
    type: str = "text",
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label, html_for=name, class_name="text-sm font-medium text-gray-700"
        ),
        rx.el.input(
            id=name,
            type=type,
            on_change=on_change,
            class_name="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-orange-500 focus:ring-orange-500 sm:text-sm",
            default_value=value,
        ),
    )


def _client_selector() -> rx.Component:
    return rx.el.div(
        rx.el.label(
            "Cliente Asociado",
            html_for="client_id",
            class_name="text-sm font-medium text-gray-700",
        ),
        rx.el.select(
            rx.el.option("Seleccionar cliente", value="", disabled=True),
            rx.foreach(
                CrmState.clients,
                lambda client: rx.el.option(client["nombre"], value=client["id"]),
            ),
            id="client_id",
            value=CrmState.form_contact_client_id,
            on_change=CrmState.set_form_contact_client_id,
            class_name="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-orange-500 focus:ring-orange-500 sm:text-sm",
        ),
    )