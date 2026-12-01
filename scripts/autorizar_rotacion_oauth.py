#!/usr/bin/env python3
"""Autorizar localmente la creación de MER. No guardar secretos en Git."""
import os
from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/drive", "https://www.googleapis.com/auth/spreadsheets"]
def main():
    os.umask(0o077)
    folder = Path.home() / ".config/mercadopublico"
    client = folder / "rotacion-cliente-oauth.json"
    target = folder / "rotacion-oauth.json"
    if not client.is_file():
        raise SystemExit("Falta cliente OAuth de escritorio: " + str(client))
    flow = InstalledAppFlow.from_client_secrets_file(str(client), SCOPES)
    credentials = flow.run_local_server(port=0, access_type="offline", prompt="consent")
    if not credentials.refresh_token:
        raise SystemExit("No se recibió token de renovación")
    tmp = target.with_suffix(".tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w") as stream:
        stream.write(credentials.to_json())
    os.replace(tmp, target)
    print("Autorización guardada localmente; no compartir el archivo.")
if __name__ == "__main__":
    main()
