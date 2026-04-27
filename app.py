"""
App demo del Proyecto Unit 5 - Rol C (Application & PaaS Lead)
Version Streamlit
--------------------------------------------------------------
Aplicacion en Streamlit que demuestra el cierre del pipeline:
  Terraform (Rol A) -> Ansible (Rol B) -> PaaS (Rol C)
"""

import os
from datetime import datetime, timezone

import streamlit as st


def ahora_utc() -> str:
    """Devuelve la fecha UTC actual en formato ISO sin microsegundos."""
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def get_config(clave: str, por_defecto: str) -> str:
    """Lee la configuracion de Streamlit secrets primero, luego de variables
    de entorno y, si no existe, devuelve el valor por defecto.
    Asi la misma app funciona en local (sin secrets) y en Streamlit Cloud."""
    try:
        if clave in st.secrets:
            return str(st.secrets[clave])
    except Exception:
        pass
    return os.environ.get(clave, por_defecto)


APP_NAME = "WebApp UAX Unit 5"
APP_VERSION = "1.0.0"
PROYECTO = "proyecto-uax"


def datos_app() -> dict:
    return {
        "app": APP_NAME,
        "version": APP_VERSION,
        "proyecto": PROYECTO,
        "entorno": get_config("APP_ENV", "local"),
        "region": get_config("REGION", "us-east-1"),
        "fecha_utc": ahora_utc(),
    }


# Configuracion de la pagina
st.set_page_config(
    page_title=APP_NAME,
    page_icon="UAX",
    layout="centered",
)

# Cabecera
st.title(APP_NAME)
st.caption("Aplicacion desplegada en PaaS - Rol C")
st.markdown("---")

# Datos del despliegue en formato de metricas
col1, col2 = st.columns(2)
with col1:
    st.metric("Proyecto", PROYECTO)
    st.metric("Version", APP_VERSION)
with col2:
    st.metric("Entorno", get_config("APP_ENV", "local"))
    st.metric("Region", get_config("REGION", "us-east-1"))

st.write(f"**Fecha UTC:** `{ahora_utc()}`")
st.markdown("---")

# Comprobacion del despliegue
st.subheader("Comprobacion del despliegue")
st.write(
    "Pulsa el boton para simular un health-check. Asi demostramos "
    "que la app responde y devuelve los datos en formato JSON."
)

if st.button("Hacer ping al servidor", type="primary"):
    st.success(f"OK - {APP_NAME} responde correctamente")
    st.json(datos_app())

# Barra lateral con la arquitectura
with st.sidebar:
    st.header("Pipeline DevOps")
    st.markdown(
        """
**Rol A - Terraform**
- aws_instance + aws_s3_bucket en LocalStack
- Outputs: ip_publica_servidor, region, nombre_bucket

**Rol B - Ansible**
- Playbook con rol `webapp`
- nginx + plantillas Jinja2
- Idempotencia: `changed=0` en la 2.a ejecucion

**Rol C - Streamlit (PaaS)**
- App en Streamlit
- Despliegue en plataforma gestionada
        """
    )
    st.markdown("---")
    st.caption("Universidad Alfonso X el Sabio - Unit 5")