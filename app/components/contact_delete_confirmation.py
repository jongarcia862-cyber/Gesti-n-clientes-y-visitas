import reflex as rx
from app.state import CrmState


def contact_delete_confirmation_dialog() -> rx.Component:
    return rx.cond(
        CrmState.show_delete_contact_confirmation,
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "flag_triangle_right",
                        class_name="h-10 w-10 text-red-500 mx-auto",
                    ),
                    rx.el.h3(
                        "Eliminar Contacto",
                        class_name="mt-4 text-lg font-medium text-gray-900 text-center",
                    ),
                    rx.el.p(
                        "¿Estás seguro de que quieres eliminar a ",
                        rx.el.strong(CrmState.contact_to_delete["nombre"]),
                        "? Esta acción no se puede deshacer.",
                        class_name="mt-2 text-sm text-gray-500 text-center",
                    ),
                ),
                rx.el.div(
                    rx.el.button(
                        "Cancelar",
                        on_click=CrmState.cancel_delete_contact,
                        class_name="w-full h-9 px-4 inline-flex justify-center rounded-md border border-gray-300 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
                    ),
                    rx.el.button(
                        "Eliminar",
                        on_click=CrmState.delete_contact,
                        class_name="w-full h-9 px-4 inline-flex justify-center rounded-md border border-transparent bg-red-600 text-sm font-medium text-white hover:bg-red-700",
                    ),
                    class_name="mt-5 sm:mt-6 grid grid-cols-2 gap-3",
                ),
                class_name="bg-white p-6 rounded-lg shadow-xl w-full max-w-sm",
            ),
            class_name="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4",
        ),
        None,
    )