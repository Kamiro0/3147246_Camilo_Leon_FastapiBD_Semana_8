# Panadería Artesanal BreadMaster - Semana 8 🍞

👤 **Desarrollador:** Camilo Andrés León Roldán  
📧 **Email:** Camilo-Leon@users.noreply.github.com  
🔒 **Privacidad:** Correo configurado de forma privada según las recomendaciones de GitHub  
📅 **Fecha de creación:** 2025-09-28 14:23:51  
📂 **Ruta del proyecto:** `/c/Users/camil/breadmaster_complete`  
💻 **Equipo de trabajo:** BOGDFPCGMP5669  

---

## 🔧 Configuración en el entorno local  

Este proyecto corresponde a la **Semana 8** del bootcamp y está enfocado en **Gestión de Datos** y **Code Quality**, aplicados a la API de la panadería BreadMaster.  
La estructura está optimizada para trabajo en equipo, con buenas prácticas de desarrollo:  

- **Entorno virtual dedicado:** `venv/`  
- **Dependencias separadas:** listadas en `requirements.txt`  
- **Estructura modular:** separación clara entre `routers/`, `models/`, `schemas/`, `database.py` y `main.py`  
- **Calidad de código:** organización, consistencia en los imports, y eliminación de dependencias innecesarias  

---

## 🚀 Instalación y ejecución  

1. **Activar el entorno virtual**  
   ```bash
   source venv/Scripts/activate
   ```
   *(en Linux/Mac usar `source venv/bin/activate`)*  

2. **Instalar las dependencias**  
   ```bash
   pip install -r requirements.txt
   ```

3. **Ejecutar el servidor de desarrollo**  
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

---

## 📝 Notas del desarrollador  

- **Git configurado de forma local** → solo para este proyecto, no afecta la configuración global.  
- **Correo en GitHub privado** → protección de datos personales.  
- **Entorno aislado** → todas las librerías se instalan dentro de `venv/`.  
- **Puerto predeterminado:** `8000` (se puede cambiar en caso de conflicto).  
- **Base de datos:** SQLite con `aiosqlite` como driver asíncrono.  

---

## 🛠️ Solución de problemas  

- Si el entorno virtual no se activa:  
  ```bash
  rm -rf venv && python -m venv venv
  ```

- Si falta el driver de SQLite:  
  ```bash
  pip install aiosqlite
  ```

- Si hay conflicto con el puerto:  
  Cambiar el valor de `--port` en el comando de ejecución.  

- Si Git no funciona:  
  ```bash
  git config user.name "Tu Nombre"
  git config user.email "TuEmailPrivadoGitHub"
  ```

---

## 📊 Estado actual del bootcamp: **Semana 8 - Gestión de Datos + Code Quality**  

En esta semana:  
- Implementé una **API estructurada con FastAPI**, conectada a una base de datos SQLite.  
- Apliqué **principios de calidad de código**, eliminando imports circulares y organizando la arquitectura del proyecto.  
- Incorporé separación de responsabilidades: `routers/`, `models/`, `database/`, `schemas/`.  
- Probé la API en **Swagger UI** (`/docs`) y validé el CRUD básico de productos, clientes y pedidos.  

---

## 💡 Reflexión final - Semana 8  

En esta semana comprendí la importancia de mantener la **calidad del código** desde la base del proyecto.  
La gestión de datos no solo se trata de almacenar información, sino de hacerlo con una arquitectura clara, escalable y mantenible.  

Al corregir problemas como los *circular imports* y dependencias faltantes, entendí cómo estos detalles pueden afectar la escalabilidad de un proyecto real.  
Hoy siento que BreadMaster dejó de ser una simple práctica y se acerca cada vez más a un sistema profesional de gestión de datos para una empresa real.  
