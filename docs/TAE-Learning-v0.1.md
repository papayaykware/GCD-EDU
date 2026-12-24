# GCD-EDU – TAE-Learning v0.1
## Aprendizaje adaptativo mediante detección de excepciones y reconfiguración conceptual

**Estado:** prototipo experimental inicial  
**Versión:** 0.1.0  
**Integración:** GCD-EDU v1.0 / CPEA–TAE  
**Naturaleza:** módulo de apoyo a decisiones didácticas; no diagnóstico ni evaluación clínica.

## 1. Propósito

TAE-Learning explora si un sistema educativo puede distinguir entre novedad, sorpresa, error y excepción significativa, y utilizar esa distinción para recomendar experiencias de contraste, reconstrucción y recuperación.

La premisa operativa es que una respuesta incorrecta no basta para concluir que existe una excepción conceptual. La relevancia de la tarea, sus consecuencias educativas y la calidad de la observación también importan.

## 2. Definiciones operativas

- **Novedad:** contenido o situación poco familiar. No implica por sí sola aprendizaje.
- **Sorpresa:** discrepancia entre una expectativa y una observación.
- **Error:** respuesta que no satisface un criterio previamente definido.
- **Excepción significativa:** discrepancia que, además de existir, es relevante y puede justificar revisar una regla o representación.
- **Reconfiguración conceptual:** revisión explícita de una regla o representación, registrada con trazabilidad y aprobación docente.

Estas categorías son funcionales. No se equiparan a estados neuronales ni a mecanismos dendríticos.

## 3. Arquitectura funcional

1. **Modelo de conocimiento:** registro por concepto de regla actual, evidencias, recuperaciones y dificultades no resueltas.
2. **Detector de excepciones:** estima discrepancia y significación mediante reglas explícitas.
3. **Generador de experiencias:** v0.1 recomienda contraste, aclaración, reconstrucción o recuperación; no genera automáticamente contenido libre.
4. **Motor de retroalimentación:** recomienda acciones no punitivas y explicables.
5. **Memoria adaptativa:** conserva señales, decisiones, razones y cambios antes/después.
6. **Consolidación espaciada:** programa comprobaciones diferidas configurables (por defecto 1, 3 y 7 días).

## 4. Regla de significación

La implementación inicial utiliza:

`S = 0.40D + 0.25R + 0.20C + 0.15Q`

Donde:

- `D`: discrepancia textual aproximada entre criterio esperado y respuesta.
- `R`: relevancia pedagógica (0–1).
- `C`: consecuencia educativa (0–1).
- `Q`: confianza en la observación (0–1).

Una excepción se marca como significativa cuando `S >= 0.62` y `D >= 0.35`.

**Advertencia:** estos pesos y umbrales son decisiones heurísticas de ingeniería, no parámetros derivados de un estudio neurobiológico ni calibrados con alumnado. La distancia por conjuntos de palabras es un marcador provisional y no debe utilizarse como calificación automática. En una aplicación real debe sustituirse por rúbricas específicas de cada competencia, revisadas por docentes.

## 5. Política de intervención

| Señal | Acción recomendada |
|---|---|
| Novedad | Recuperación guiada o exploración inicial |
| Error | Aclaración y ejemplo alternativo |
| Sorpresa | Reconstrucción guiada de la regla |
| Excepción significativa | Contraste entre casos y revisión conceptual |
| Evidencia ambigua | Revisión humana |
| Reconfiguración aprobada | Recuperación diferida y transferencia |

El sistema no sustituye la regla conceptual automáticamente. El docente debe aprobar cualquier actualización del registro mediante `confirm_reconfiguration`.

## 6. Ejemplo didáctico

**Competencia:** analizar ofertas de empleo.

- Criterio inicial: revisar experiencia y disponibilidad.
- Caso nuevo: una oferta exige una acreditación específica.
- Respuesta del alumno: se fija únicamente en salario y ubicación.
- Intervención: comparar dos ofertas y localizar qué requisito cambia.
- Reconstrucción: incorporar la comprobación de acreditaciones al criterio de selección.
- Consolidación: resolver un caso nuevo después de un intervalo.

El ejemplo es ilustrativo; no representa resultados de una intervención real.

## 7. Accesibilidad y diseño inclusivo

Para alumnado con discapacidad intelectual o necesidades de apoyo:

- Lectura fácil y frases breves.
- Una instrucción principal por pantalla o actividad.
- Pictogramas consistentes y apoyos visuales pertinentes.
- Ejemplos cotidianos y situaciones funcionales.
- Contrastes graduales, evitando sorpresas innecesarias.
- Tiempo de respuesta flexible y posibilidad de ayuda.
- Retroalimentación descriptiva, no punitiva.
- Opción de detener o repetir la actividad.
- Revisión docente de la adecuación del lenguaje y los apoyos.

La excepción pedagógica debe ser comprensible y segura; no se busca maximizar la sorpresa ni la carga cognitiva.

## 8. Memoria y trazabilidad

Cada evento conserva:

- concepto implicado;
- señal detectada;
- acción recomendada;
- justificación;
- regla anterior y posterior;
- fecha;
- resultado diferido, cuando exista;
- nota de evidencia no identificativa.

La memoria no debe almacenar datos personales innecesarios. Para pilotos, utilizar identificadores seudónimos, acceso restringido y plazos de conservación definidos.

## 9. Evaluación y falsabilidad

### Hipótesis de trabajo

- **H1:** una secuencia de contraste y reconstrucción puede mejorar la transferencia frente a práctica equivalente sin contraste.
- **H2:** distinguir excepciones significativas de errores ordinarios puede reducir intervenciones pedagógicas innecesarias.
- **H3:** registrar reconfiguraciones y comprobarlas de forma diferida puede mejorar la trazabilidad de la retención y transferencia.

### Diseño piloto

Comparar dos condiciones con objetivos, contenidos, tiempo y apoyos equivalentes:

- **Control:** explicación, práctica y recuperación espaciada.
- **Intervención:** explicación, contraste de casos, reconstrucción guiada, retroalimentación y recuperación espaciada.

Medidas: adquisición inicial, retención a 24 horas y 7 días, transferencia a casos nuevos, explicación del criterio, tasa de ayuda y carga percibida.

Predefinir criterios de inclusión, instrumentos, análisis y exclusiones antes de recoger datos. No inferir causalidad a partir de una demostración sintética.

### Criterios de refutación o revisión

Revisar o descartar la política si:
- no mejora la transferencia frente al control;
- incrementa errores, frustración o carga;
- clasifica como excepciones demasiadas discrepancias irrelevantes;
- sus recomendaciones no son reproducibles;
- las decisiones del sistema no pueden explicarse o auditarse.

## 10. Relación con la neurobiología

Yaeger et al. (2026), *Dendritic plateau potentials drive rapid plasticity and learning in the neocortex*, Nature. DOI: 10.1038/s41586-026-11327-4.

El estudio en ratones aporta evidencia de mecanismos de plasticidad cortical rápida asociados a potenciales de meseta dendrítica. Su resultado inspira preguntas sobre ventanas de aprendizaje focalizado, pero no valida el detector de excepciones, sus umbrales ni una intervención educativa humana.

**Separación de niveles:** mecanismo electrofisiológico ≠ categoría cognitiva TAE ≠ regla de software ≠ eficacia educativa.

## 11. Limitaciones de v0.1

- Detector textual elemental, sensible a sinónimos, negación y formulaciones alternativas.
- Umbrales fijados por diseño, no aprendidos ni calibrados.
- No existe modelo validado del estado cognitivo.
- No hay generación automática de actividades ni conexión con LMS.
- La agenda 1/3/7 días es una configuración inicial, no una prescripción universal.
- No se ha probado con alumnado real.

## 12. Próximos hitos

1. Revisar la rúbrica de discrepancia por competencia.
2. Incorporar un conjunto de casos etiquetados por docentes.
3. Medir precisión, sensibilidad y falsos positivos del detector.
4. Comparar políticas en simulación con escenarios y supuestos publicados.
5. Diseñar un piloto accesible con consentimiento y supervisión institucional.
6. Integrar resultados validados en el motor general de GCD-EDU.

## Referencia conceptual

Yaeger, C. E., Mojica Soto-Albors, R., Liu, W. et al. (2026). *Dendritic plateau potentials drive rapid plasticity and learning in the neocortex*. Nature. https://doi.org/10.1038/s41586-026-11327-4
