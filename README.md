# Sistema de Gestión CRM - SISEMP

Sistema completo de gestión de relaciones con clientes (CRM) con backend en Flask, frontend en HTML/CSS/JavaScript y landing page con chatbot.

## 📋 Requisitos Previos

- **Python 3.8+** instalado en el sistema
- **Node.js** (opcional, solo si usas npm para el frontend)
- **Git Bash** o **PowerShell** para ejecutar comandos

## 🚀 Inicio Rápido

### Opción 1: Ejecutar Todo Automáticamente

Ejecuta el script que inicia todos los servicios:

**Windows (PowerShell):**
```powershell
.\INICIAR_TODO.ps1
```

**Windows (CMD):**
```batch
INICIAR_TODO.bat
```

Esto iniciará automáticamente:
- Backend en http://localhost:5000
- Frontend en http://localhost:3000
- Landing page en http://localhost:8000

---

## 📦 Instalación Manual por Componente

### 1. Backend (API Flask)

#### Instalación

```powershell
# Navegar al directorio del backend
cd backend

# Crear entorno virtual (recomendado)
python -m venv venv

# Activar entorno virtual
# En PowerShell:
.\venv\Scripts\Activate.ps1
# En CMD:
.\venv\Scripts\activate.bat

# Instalar dependencias
pip install -r requirements.txt
```

#### Configuración de la Base de Datos

```powershell
# Inicializar la base de datos con datos de ejemplo
python init_db.py

# O crear una base de datos limpia
python init_fresh_db.py

# O poblar con datos específicos de transporte
python seed_transport_data.py
```

#### Ejecutar Backend

```powershell
# Opción 1: Script de inicio
.\start_server.ps1

# Opción 2: Directamente con Python
python app.py

# Opción 3: Con Flask CLI
flask run
```

El backend estará disponible en: **http://localhost:5000**

#### Endpoints Principales

- `GET /api/clientes` - Listar clientes
- `POST /api/clientes` - Crear cliente
- `PUT /api/clientes/<id>` - Actualizar cliente
- `DELETE /api/clientes/<id>` - Eliminar cliente
- `GET /api/oportunidades` - Listar oportunidades
- `POST /api/oportunidades` - Crear oportunidad

---

### 2. Frontend (Interfaz CRM)

#### Instalación

```powershell
# Navegar al directorio del frontend
cd frontend

# No requiere instalación adicional si usas Python HTTP server
```

#### Ejecutar Frontend

```powershell
# Opción 1: Script de inicio
.\start_frontend.ps1

# Opción 2: Con Python HTTP server
python -m http.server 3000

# Opción 3: Con npm (si tienes Node.js)
npm start
```

El frontend estará disponible en: **http://localhost:3000**

#### Archivos Principales

- `index.html` - Aplicación principal del CRM
- `script.js` - Lógica de la aplicación
- `styles.css` - Estilos de la interfaz
- `test.html` - Página de pruebas

---

### 3. Landing Page (Página de Aterrizaje con Chatbot)

#### Instalación

```powershell
# Navegar al directorio de landing
cd landing

# Crear entorno virtual (recomendado)
python -m venv venv

# Activar entorno virtual
.\venv\Scripts\Activate.ps1

# Instalar dependencias
pip install -r requirements.txt
```

#### Configuración del Chatbot

Crea un archivo `.env` en el directorio `landing` con tu API key de Groq:

```env
GROQ_API_KEY=tu_api_key_aqui
```

#### Ejecutar Landing Page

```powershell
# Iniciar el servidor del chatbot (puerto 5001)
python chat-server.py

# En otra terminal, servir los archivos estáticos (puerto 8000)
python -m http.server 8000
```

La landing page estará disponible en: **http://localhost:8000**

---

## 🧪 Pruebas y Verificación

### Probar el Backend

```powershell
cd backend

# Verificar conexión a la base de datos
python test_db_connection.py

# Verificar esquema de la base de datos
python check_schema.py

# Probar endpoints de la API
python test_api.py
python test_endpoints.py

# Verificar clientes en la base de datos
python check_clientes.py
```

### Probar el Frontend

Abre tu navegador en http://localhost:3000 y verifica:
- ✅ Listado de clientes
- ✅ Creación de nuevo cliente
- ✅ Edición de cliente existente
- ✅ Eliminación de cliente
- ✅ Gestión de oportunidades

---

## 🛠️ Comandos Útiles

### Backend

```powershell
# Agregar más datos de prueba
python add_more_data.py

# Poblar base de datos con datos simples
python seed_simple.py

# Crear base de datos directamente
python create_db_direct.py

# Configurar base de datos desde cero
python setup_database.py
```

### Detener Servicios

Para detener los servicios, presiona `Ctrl + C` en cada terminal donde estén ejecutándose.

---

## 📁 Estructura del Proyecto

```
sisemp final/
├── backend/              # API Flask
│   ├── app.py           # Aplicación principal
│   ├── requirements.txt # Dependencias Python
│   ├── crm.db          # Base de datos SQLite
│   └── ...             # Scripts de inicialización
├── frontend/            # Interfaz de usuario
│   ├── index.html      # Página principal
│   ├── script.js       # Lógica del cliente
│   └── styles.css      # Estilos
├── landing/             # Página de aterrizaje
│   ├── chat-server.py  # Servidor del chatbot
│   ├── index.html      # Landing page
│   └── requirements.txt # Dependencias Python
├── INICIAR_TODO.bat    # Script de inicio Windows
└── INICIAR_TODO.ps1    # Script de inicio PowerShell
```

---

## 🔧 Solución de Problemas

### Error: Puerto ya en uso

Si algún puerto está ocupado, puedes:

1. Cambiar el puerto en el código
2. Detener el proceso que usa el puerto:

```powershell
# Ver qué proceso usa el puerto 5000
netstat -ano | findstr :5000

# Detener el proceso (reemplaza PID con el número del proceso)
taskkill /PID <PID> /F
```

### Error: Módulo no encontrado

Asegúrate de tener el entorno virtual activado e instala las dependencias:

```powershell
pip install -r requirements.txt
```

### Error: Base de datos no encontrada

Inicializa la base de datos:

```powershell
cd backend
python init_db.py
```

---

## 📝 Notas Adicionales

- El backend usa SQLite, por lo que no necesitas instalar un servidor de base de datos separado
- Los datos de prueba se crean automáticamente al ejecutar `init_db.py`
- El chatbot de la landing page requiere una API key de Groq (https://groq.com)
- Todos los servicios pueden ejecutarse simultáneamente en diferentes puertos

---

## 🤝 Contribuciones

Para contribuir al proyecto:

1. Haz fork del repositorio
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crea un Pull Request

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT.

---

## 👨‍💻 Soporte

Para problemas o preguntas, abre un issue en el repositorio del proyecto.
