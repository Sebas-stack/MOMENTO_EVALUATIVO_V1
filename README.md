# MOMENTO_EVALUATIVO_V1

## 👥 Integrantes
- Sebastián Gutierrez Londoño: Sebas-stack
- Angel Tamayo Zapata: angeltamayoz

---

## 📌 Descripción del Proyecto
Este proyecto implementa un sistema en **Python** que permite:
- Cargar compras desde archivos CSV (`cargar_compras`).
- Generar estadísticas de ingresos, productos más vendidos y clientes (`estadisticas`).
- Crear reportes en formato JSON con resumen de la información (`generar_reporte`).

El flujo de trabajo incluye prácticas de **colaboración en GitHub**, como issues, project board, releases, ramas protegidas y code reviews.

---

## 🚀 Instrucciones de Ejecución y Pruebas

### Requisitos
- Python 3.10 o superior
- No necesitas instalar librerías externas, solo se usan librerías estándar (`csv`, `datetime`, `json`).

### Ejecución del programa principal
1. Clona el repositorio:
   ```bash
   git clone https://github.com/usuario/proyecto-compras.git
   cd proyecto-compras
   ```
2. Ejecuta el programa principal:
   ```bash
   python main.py
   ```
   Esto procesará el archivo `data/compras.csv`, generará el reporte y mostrará el resumen en consola.

### Ejecución de pruebas (sin librerías externas)
1. Ubícate en la carpeta donde está el archivo de test.
2. Ejecuta el archivo de test directamente:
   ```bash
   python test_utils.py
   ```
   Esto mostrará en consola los resultados de las pruebas para las funciones principales.

---

## 🔖 Commits
Cada integrante realizó al menos un commit significativo, relacionado con:
- Ingesta de datos desde CSV
- Estadísticas de ventas
- Generación de reportes
- Documentación en README y pruebas
- Detalles finales para completar el proyecto

---

## 📝 Issues y Project Board
- Se crearon al menos 6 issues con etiquetas: enhancement, bug, docs, data.
- El Project Kanban cuenta con columnas: To do, In progress, Review, Done.
- Issues están vinculadas a PRs y se cierran automáticamente con `fixes #<id>`.

---

## 🚀 Releases
- Primera release: v0.1.0
- Incluye changelog breve con las funcionalidades iniciales:
  - Lectura de compras CSV
  - Estadísticas de ingresos
  - Reporte en JSON con bonificación
- Enlace a PRs cerrados relevantes agregado en la release.

---

## 🌱 Flujo de Ramas
El flujo de trabajo sigue el modelo Trunk-based con rama de desarrollo:
- `main`: Rama protegida (solo merge vía PR con al menos 1 review).
- `dev`: Rama de integración continua.
- `feature/*`: Ramas de desarrollo de funcionalidades:
  - `feature/ingesta-datos`
  - `feature/estadisticas`
  - `feature/reporte`

---

## 🔄 Pull Requests y Code Review
- Cada rama `feature/*` abre un PR hacia `dev`.
- Cada PR incluye un checklist de revisión:
  - Estilo de código (PEP8)
  - Pruebas pasadas
  - Documentación actualizada
- Los PR reciben al menos 1 code review no trivial de otro integrante.
- Issues se cierran automáticamente con `fixes #<id>`.

---

## ⚡ Conflictos y Resolución
- Se generó un conflicto en `utils.py` al editar el mismo bloque desde dos ramas diferentes.
- El conflicto fue resuelto con un merge commit claro describiendo la decisión tomada.
- Registro de uso de IA (cuando se usó) está en `docs/bitacora-IA.md`.

---