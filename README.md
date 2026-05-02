# Pruebas para el parámetro firstName al crear un/a usuario/a en Urban Grocers API

Este proyecto contiene pruebas automatizadas para validar el campo firstName al crear usuarios.

## Requisitos
- Necesitas tener instalados los paquetes pytest y requests para ejecutar las pruebas.

## Cómo ejecutar las pruebas
- Ejecuta todas las pruebas con el comando: `pytest`

## Archivos del proyecto
- `test_create_user.py` - Contiene las 10 pruebas para firstName
- `sender_stand_request.py` - Funciones para enviar solicitudes HTTP
- `data.py` - Datos de prueba
- `configuration.py` - Configuración del servidor

## Tipos de pruebas
- **Pruebas positivas**: Verifican casos válidos (2-15 caracteres latinos)
- **Pruebas negativas**: Verifican casos inválidos (muy corto, muy largo, caracteres especiales, etc.)