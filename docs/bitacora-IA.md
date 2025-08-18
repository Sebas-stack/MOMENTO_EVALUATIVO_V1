# Bitácora de Uso de IA

Este documento registra y evidencia el uso de asistentes de IA (GitHub Copilot) como apoyo en el desarrollo del proyecto. Se incluyen los prompts utilizados, la herramienta, el resumen crítico y los cambios realizados sobre las respuestas de IA.

---

## 🧑‍💻 Prompts utilizados para desarrollo en Python

### 1. Validación y mejora de funciones
**Prompt usado (copiado tal cual):**
> ¿Cómo puedo mejorar la función `cargar_compras` para que sea más robusta ante errores en el archivo CSV y valide correctamente los datos?

**Herramienta utilizada:** GitHub Copilot
**Resumen crítico:** Se tomaron sugerencias para agregar validaciones y manejo de errores, descartando automatismos que ocultaran la lógica. Se mantuvo la estructura básica y se adaptaron los mensajes de advertencia. Los cambios se integraron en los commits relacionados con la función de ingesta y validación.

---

### 2. Refactorización de código
**Prompt usado (copiado tal cual):**
> ¿Qué buenas prácticas puedo aplicar para dividir el código en módulos más claros, por ejemplo separando la ingesta de datos, estadísticas y generación de reportes?

**Herramienta utilizada:** GitHub Copilot
**Resumen crítico:** Se tomaron ideas para modularizar el código, descartando sugerencias de frameworks o librerías externas. Se mantuvo el uso de funciones simples y archivos separados. Los cambios se reflejan en los commits de modularización y organización del proyecto.

---

### 3. Creación de pruebas básicas
**Prompt usado (copiado tal cual):**
> ¿Cómo puedo crear un archivo de test sencillo para probar funciones sin usar librerías externas?

**Herramienta utilizada:** GitHub Copilot
**Resumen crítico:** Se tomaron ejemplos de cómo estructurar pruebas con prints y datos de ejemplo. Se descartaron sugerencias de unittest y pytest para mantener la simplicidad. Los cambios están en los commits de creación y mejora de los archivos de test.

---

### 4. Mejorar una clase o función existente
**Prompt usado (copiado tal cual):**
> ¿Qué recomendaciones hay para mejorar la legibilidad y eficiencia de la función `estadisticas` sin usar comprensiones de listas?

**Herramienta utilizada:** GitHub Copilot
**Resumen crítico:** Se tomaron sugerencias para usar ciclos y condicionales explícitos, descartando optimizaciones avanzadas para mantener el código accesible a principiantes. Los cambios se integraron en los commits de mejora de funciones y claridad de código.

---

## 📄 Prompts utilizados para documentación y flujo GitHub

### 5. Formateo profesional de README
**Prompt usado (copiado tal cual):**
> ¿Cómo puedo estructurar el README.md para que sea claro, profesional y útil para cualquier colaborador?

**Herramienta utilizada:** GitHub Copilot
**Resumen crítico:** Se tomaron recomendaciones de formato, se adaptaron secciones y se descartaron ejemplos demasiado extensos o genéricos. Se personalizó el contenido para el proyecto. Los cambios están en los commits de documentación y formato del README.

---

### 6. Instrucciones de ejecución y pruebas
**Prompt usado (copiado tal cual):**
> ¿Cuál es la mejor forma de explicar cómo se ejecuta el proyecto y cómo se corren los tests sin librerías externas?

**Herramienta utilizada:** GitHub Copilot
**Resumen crítico:** Se tomaron ejemplos de instrucciones claras y paso a paso, descartando automatizaciones o scripts complejos. Se priorizó la claridad para usuarios principiantes. Los cambios se reflejan en los commits de documentación y ejemplos de uso.

---

### 7. Ayuda puntual para detalles y mejoras
**Prompt usado (copiado tal cual):**
> ¿Cómo puedo mejorar la legibilidad de los mensajes de advertencia en la validación de datos?
> ¿Cómo puedo agregar una condición de negocio en la función de estadísticas?
> ¿Cómo puedo documentar el flujo de ramas y PRs en el README?

**Herramienta utilizada:** GitHub Copilot
**Resumen crítico:** Se tomaron sugerencias para mejorar mensajes, agregar condiciones y documentar procesos, descartando automatismos y manteniendo la lógica manual. Los cambios están en los commits de detalles finales y documentación.

---

## 📝 Cambios realizados sobre respuestas de IA
- Se ajustaron todos los ejemplos y sugerencias para mantener la lógica y claridad del código.
- Se descartaron automatismos, frameworks y librerías externas para cumplir con los requisitos del examen.
- Los commits relevantes incluyen mejoras, modularización y documentación adaptada a las necesidades del equipo.
- Todas las pruebas pasan y la integración se realizó de forma responsable, justificando cada decisión en los mensajes de commit y en la documentación.
