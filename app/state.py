import reflex as rx
from typing import Optional
import uuid
from .models import Client, Contact, Visit
from .services import GoogleSheetsService


class CrmState(rx.State):
    clients: list[Client] = []
    contacts: list[Contact] = []
    visits: list[Visit] = []
    is_loading: bool = True
    show_client_modal: bool = False
    is_editing: bool = False
    editing_client_id: str = ""
    client_to_delete: Optional[Client] = None
    show_delete_confirmation: bool = False
    form_nombre: str = ""
    form_empresa: str = ""
    form_email: str = ""
    form_telefono: str = ""
    form_direccion: str = ""
    form_error: str = ""
    selected_client_id: str = ""
    show_contact_modal: bool = False
    is_editing_contact: bool = False
    editing_contact_id: str = ""
    contact_to_delete: Optional[Contact] = None
    show_delete_contact_confirmation: bool = False
    form_contact_nombre: str = ""
    form_contact_email: str = ""
    form_contact_telefono: str = ""
    form_contact_cargo: str = ""
    form_contact_client_id: str = ""
    form_contact_error: str = ""
    contact_search_query: str = ""
    contact_filter_client: str = "all"

    @rx.event
    async def load_data(self):
        self.is_loading = True
        try:
            service = GoogleSheetsService()
            self.clients = service.get_clients()
            self.contacts = service.get_contacts()
        finally:
            self.is_loading = False

    @rx.var
    def client_map(self) -> dict[str, Client]:
        return {client["id"]: client for client in self.clients}

    @rx.var
    def sorted_clients(self) -> list[Client]:
        return sorted(self.clients, key=lambda c: c.get("id", ""), reverse=True)

    @rx.var
    def contacts_for_selected_client(self) -> list[Contact]:
        if not self.selected_client_id:
            return []
        return [c for c in self.contacts if c["client_id"] == self.selected_client_id]

    @rx.event
    def show_client_contacts(self, client_id: str):
        if self.selected_client_id == client_id:
            self.selected_client_id = ""
        else:
            self.selected_client_id = client_id

    @rx.var
    def form_client(self) -> Client:
        return {
            "id": self.editing_client_id,
            "nombre": self.form_nombre,
            "empresa": self.form_empresa,
            "email": self.form_email,
            "telefono": self.form_telefono,
            "direccion": self.form_direccion,
        }

    def _reset_form(self):
        self.form_nombre = ""
        self.form_empresa = ""
        self.form_email = ""
        self.form_telefono = ""
        self.form_direccion = ""
        self.editing_client_id = ""
        self.form_error = ""

    @rx.event
    def show_add_client_modal(self):
        self.is_editing = False
        self._reset_form()
        self.show_client_modal = True

    @rx.event
    def show_edit_client_modal(self, client: Client):
        self.is_editing = True
        self.editing_client_id = client["id"]
        self.form_nombre = client["nombre"]
        self.form_empresa = client["empresa"]
        self.form_email = client["email"]
        self.form_telefono = client["telefono"]
        self.form_direccion = client["direccion"]
        self.show_client_modal = True

    @rx.event
    def close_client_modal(self):
        self.show_client_modal = False
        self._reset_form()

    def _validate_form(self) -> bool:
        if (
            not self.form_nombre
            or not self.form_empresa
            or (not self.form_email)
            or (not self.form_telefono)
        ):
            self.form_error = "Nombre, Empresa, Email y Teléfono son campos requeridos."
            return False
        self.form_error = ""
        return True

    @rx.event
    def save_client(self):
        if not self._validate_form():
            return
        client_data = self.form_client
        if self.is_editing:
            self.clients = [
                client_data if c["id"] == self.editing_client_id else c
                for c in self.clients
            ]
        else:
            client_data["id"] = str(uuid.uuid4())
            self.clients.append(client_data)
        self.show_client_modal = False
        self._reset_form()

    @rx.event
    def confirm_delete_client(self, client: Client):
        self.client_to_delete = client
        self.show_delete_confirmation = True

    @rx.event
    def delete_client(self):
        if self.client_to_delete:
            self.clients = [
                c for c in self.clients if c["id"] != self.client_to_delete["id"]
            ]
        self.show_delete_confirmation = False
        self.client_to_delete = None

    @rx.event
    def cancel_delete(self):
        self.show_delete_confirmation = False
        self.client_to_delete = None

    @rx.var
    def filtered_contacts(self) -> list[Contact]:
        query = self.contact_search_query.lower()
        filtered_by_client = [
            contact
            for contact in self.contacts
            if self.contact_filter_client == "all"
            or contact["client_id"] == self.contact_filter_client
        ]
        if not query:
            return filtered_by_client
        return [
            contact
            for contact in filtered_by_client
            if query in contact["nombre"].lower()
        ]

    def _reset_contact_form(self):
        self.form_contact_nombre = ""
        self.form_contact_email = ""
        self.form_contact_telefono = ""
        self.form_contact_cargo = ""
        self.form_contact_client_id = ""
        self.editing_contact_id = ""
        self.form_contact_error = ""

    @rx.event
    def show_add_contact_modal(self):
        self.is_editing_contact = False
        self._reset_contact_form()
        self.show_contact_modal = True

    @rx.event
    def show_edit_contact_modal(self, contact: Contact):
        self.is_editing_contact = True
        self.editing_contact_id = contact["id"]
        self.form_contact_nombre = contact["nombre"]
        self.form_contact_email = contact["email"]
        self.form_contact_telefono = contact["telefono"]
        self.form_contact_cargo = contact["cargo"]
        self.form_contact_client_id = contact["client_id"]
        self.show_contact_modal = True

    @rx.event
    def close_contact_modal(self):
        self.show_contact_modal = False
        self._reset_contact_form()

    def _validate_contact_form(self) -> bool:
        if (
            not self.form_contact_nombre
            or not self.form_contact_email
            or (not self.form_contact_client_id)
        ):
            self.form_contact_error = "Nombre, Email y Cliente son campos requeridos."
            return False
        self.form_contact_error = ""
        return True

    @rx.event
    def save_contact(self):
        if not self._validate_contact_form():
            return
        contact_data = {
            "id": self.editing_contact_id,
            "client_id": self.form_contact_client_id,
            "nombre": self.form_contact_nombre,
            "email": self.form_contact_email,
            "telefono": self.form_contact_telefono,
            "cargo": self.form_contact_cargo,
        }
        if self.is_editing_contact:
            self.contacts = [
                contact_data if c["id"] == self.editing_contact_id else c
                for c in self.contacts
            ]
        else:
            contact_data["id"] = str(uuid.uuid4())
            self.contacts.append(contact_data)
        self.show_contact_modal = False
        self._reset_contact_form()

    @rx.event
    def confirm_delete_contact(self, contact: Contact):
        self.contact_to_delete = contact
        self.show_delete_contact_confirmation = True

    @rx.event
    def delete_contact(self):
        if self.contact_to_delete:
            self.contacts = [
                c for c in self.contacts if c["id"] != self.contact_to_delete["id"]
            ]
        self.show_delete_contact_confirmation = False
        self.contact_to_delete = None

    @rx.event
    def cancel_delete_contact(self):
        self.show_delete_contact_confirmation = False
        self.contact_to_delete = None