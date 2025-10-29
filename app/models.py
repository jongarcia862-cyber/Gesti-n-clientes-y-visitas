from typing import TypedDict, Optional


class Client(TypedDict):
    id: str
    nombre: str
    empresa: str
    email: str
    telefono: str
    direccion: str
    CP: Optional[str]
    ciudad: Optional[str]
    provincia: Optional[str]


class Contact(TypedDict):
    id: str
    client_id: str
    nombre: str
    email: Optional[str] = None
    telefono: Optional[str] = None
    cargo: Optional[str] = None


class Visit(TypedDict):
    id: str
    client_id: str
    contact_id: Optional[str]
    fecha_propuesta: Optional[str]
    fecha_proxima: Optional[str]
    tipo_venta: Optional[str]
    procedencia: Optional[str]
    total_ofertado: Optional[float]
    total_vendido: Optional[float]
    estado: Optional[str]
    notas: str
    resultado: str