# Esencia — Tienda Online de Perfumes

Tienda online elegante de perfumes con panel de administración y ventas por WhatsApp.

## Tecnología

| Capa | Tecnología |
|------|------------|
| Backend | **Python + FastAPI** |
| Base de datos | **SQLite** |
| Servidor | **Uvicorn** |
| Frontend | HTML + CSS + JavaScript vanilla |
| Contenedor | Docker |
| Despliegue | **Railway** |

## Estructura del proyecto

```
esencia-tienda-online/
├── backend/
│   ├── __init__.py
│   ├── main.py          ← API FastAPI
│   ├── db.py            ← SQLite (productos + config)
│   └── requirements.txt
├── index.html          ← Tienda pública
├── admin.html          ← Panel de administración
├── about.html
├── contacto.html
├── assets/
├── Dockerfile
├── railway.json
├── .env.example
└── README.md
```

## API disponible

### Pública
- `GET /api/products` → Lista de productos activos
- `GET /api/config` → WhatsApp, mensaje y textos
- `GET /api/categories` → Categorías
- `GET /api/health` → Healthcheck

### Administración (requiere header `X-Admin-Key`)
- `GET/POST/PUT/DELETE /api/admin/products`
- `PUT /api/admin/products/reorder`
- `PUT /api/admin/products/{id}/sold-out`
- `POST /api/admin/upload`
- `GET /api/admin/config`
- `PUT /api/admin/config/whatsapp`
- `PUT /api/admin/config/wa-message`
- `PUT /api/admin/config/about`
- `GET /api/admin/stats`

## Cómo desplegar en Railway

1. Ve a [railway.app](https://railway.app) e inicia sesión con GitHub
2. **New Project** → **Deploy from GitHub repo**
3. Selecciona `esencia-tienda-online`
4. Railway detectará el `Dockerfile` automáticamente
5. En **Variables** agrega:
   ```
   ADMIN_KEY=tu_clave_secreta_aqui
   ```
6. Despliega. Railway te dará una URL pública (ej: `https://esencia.up.railway.app`)

## Desarrollo local

```bash
# Instalar dependencias
pip install -r backend/requirements.txt

# Ejecutar
uvicorn backend.main:app --reload --port 8000
```

Luego abre:
- Tienda: http://localhost:8000
- Admin:  http://localhost:8000/panel-esencia-privado

Clave por defecto: `esencia2026`

## Qué puedes hacer en el Admin

1. Cambiar el número de WhatsApp (se aplica a todos los botones)
2. Editar el mensaje de WhatsApp (debe incluir `{nombre}` para el producto)
3. Agregar, editar y eliminar productos
4. Marcar agotados, stock, destacados y categorías
5. Reordenar productos arrastrando
6. Ver estadísticas y más consultados
7. Editar la página Sobre Nosotros

Todo se guarda en SQLite y persiste entre reinicios del servidor.
