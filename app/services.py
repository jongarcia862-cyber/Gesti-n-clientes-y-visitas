import gspread
from google.oauth2.service_account import Credentials
import os
import json
from .models import Client, Contact, Visit


class GoogleSheetsService:
    def __init__(self):
        creds_json = os.getenv("GOOGLE_SHEETS_CREDENTIALS")
        if not creds_json:
            raise ValueError("GOOGLE_SHEETS_CREDENTIALS environment variable not set.")
        creds_dict = json.loads(creds_json)
        scopes = [
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive",
        ]
        creds = Credentials.from_service_account_info(creds_dict, scopes=scopes)
        self.client = gspread.authorize(creds)
        self.sheet_id = "1jyU85c66_EPnb4cNr1KhoaG5UIlzIg07L3lCVnJUyu0"
        self.spreadsheet = self.client.open_by_key(self.sheet_id)

    def get_clients(self) -> list[Client]:
        worksheet = self.spreadsheet.worksheet("CLIENTES")
        records = worksheet.get_all_records()
        clients = []
        for record in records:
            client_id = str(record.get("id_cliente", "")).strip()
            nombre = str(record.get("nombre", "")).strip()
            if (
                not client_id
                or not nombre
                or client_id.upper() in ["ID_CLIENTE", "C00001"]
            ):
                continue
            clients.append(
                Client(
                    id=client_id,
                    nombre=nombre,
                    empresa=str(record.get("CIF", "")).strip(),
                    email=str(record.get("mail", "")).strip(),
                    telefono=str(record.get("telefono", "")).strip(),
                    direccion=str(record.get("direccion", "")).strip(),
                    CP=str(record.get("CP", "")).strip() or None,
                    ciudad=str(record.get("ciudad", "")).strip() or None,
                    provincia=str(record.get("provincia", "")).strip() or None,
                )
            )
        return clients

    def get_contacts(self) -> list[Contact]:
        worksheet = self.spreadsheet.worksheet("CONTACTOS")
        records = worksheet.get_all_records()
        contacts = []
        for record in records:
            contact_id = str(record.get("id_contacto", "")).strip()
            client_id = str(record.get("id_cliente", "")).strip()
            nombre = str(record.get("nombre_contacto", "")).strip()
            if (
                not contact_id
                or not client_id
                or (not nombre)
                or (contact_id.upper() in ["ID_CONTACTO", "CT000001"])
            ):
                continue
            contacts.append(
                Contact(
                    id=contact_id,
                    client_id=client_id,
                    nombre=nombre,
                    email=str(record.get("mail_contacto", "")) or None,
                    telefono=str(record.get("telefono_contacto", "")) or None,
                    cargo=str(record.get("cargo", "")) or None,
                )
            )
        return contacts

    def get_visits(self) -> list[Visit]:
        return []