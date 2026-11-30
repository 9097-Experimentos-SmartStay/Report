# Capítulo VIII: Experiment-Driven Development

Este capítulo aplica al producto SmartStay el enfoque de desarrollo guiado por experimentos. En lugar de decidir qué construir a partir de opiniones, el equipo formula preguntas sobre sus propias creencias, diseña experimentos acotados que puedan responderlas con datos y usa el pipeline descrito en el Capítulo VII para llevarlos a producción. La lógica del capítulo es: **primero se pregunta, después se diseña, luego se experimenta y al final se aprende**.

Para la entrega TB2, el capítulo recorre además el resto del ciclo: la experimentación (8.3), el análisis de resultados (8.4), el aprendizaje continuo (8.5), el pre-lanzamiento (8.6) y la evaluación ética y de impacto.

> **Estado de la ejecución:** los experimentos E-01, E-02 y E-03 **no se han ejecutado** y no hay datos. Ningún repositorio de código (`backend`, `frontend`, `landing-page` y `mobile`) tiene commits de las historias US-60 a US-67; el último cambio de código, del 10/11/2026, corresponde a pruebas y dependencias. Por eso las secciones siguientes documentan el procedimiento y la estructura de la evidencia, y marcan con `Por completar` todo dato que solo puede salir de la implementación, las sesiones o la medición.

## 8.1. Experiment Planning

### 8.1.1. As-Is Summary

El punto de partida es el estado actual del proyecto, descrito solo con lo que el equipo ha comprobado hasta el 09/11/2026.

**Qué existe.** SmartStay está desplegado en tres productos: una landing page (`https://smartstay-movildev-landing.vercel.app`), una aplicación web para staff y huéspedes (`https://smartstay-movildev-web.vercel.app`) y una API RESTful en Render. La aplicación móvil Flutter consume la misma API. El backend cubre inicio de sesión con doble factor para staff, configuración de hoteles y habitaciones, estados de habitación, reservas, pagos y solicitudes de demostración. El check-in digital quedó fuera del backlog actual, y el control del entorno de la habitación por IoT solo existe como un emulador (`IoTEmulator`) en la API.

**Qué sabemos de los usuarios (Capítulo II).**

| Segmento | Muestra | Hallazgo relevante para los experimentos |
| :--- | :---: | :--- |
| Administradores de hoteles boutique y pequeños | 3 | Hoteles de 12 a 19 habitaciones y equipos de 4 a 6 personas; el 66.7 % usa un sistema propio y el 33.3 % Excel y WhatsApp; el 100 % se muestra motivado a adoptar una herramienta y a pagar una suscripción si el costo se justifica. |
| Huéspedes de hoteles boutique | 4 | Edad promedio de 28 años; el 75 % señala las esperas largas en recepción como principal frustración. |

La muestra es pequeña: sirve para formular preguntas, no para afirmar lo que ocurre en toda la población.

**Qué mediciones técnicas existen hoy (Capítulos VI y VII).**

- Lighthouse del 09/11/2026: la landing page obtiene 81 en rendimiento móvil y 99 en escritorio; el login web, 80 y 98. La accesibilidad del login es 88 y su SEO, 83.
- 265 pruebas automatizadas del backend superadas en la última ejecución de CI sobre `develop`.
- Disponibilidad: 100 de las últimas 100 ejecuciones del scheduler terminaron con éxito.

**Qué no existe.** El equipo no tiene todavía analítica de uso en la landing page ni en la aplicación web, ni líneas base de conversión o de tiempo por tarea, ni entrevistas de validación con el producto desplegado (6.3). Esta carencia es precisamente la que el plan de este capítulo busca cerrar.

### 8.1.2. Raw Material: Assumptions, Knowledge Gaps, Ideas, Claims

El material bruto reúne lo que el equipo cree, ignora, propone o ha escuchado. El criterio es no probar la idea en sí, sino la premisa que la sostiene.

| Id | Tipo | Enunciado | Fuente |
| :-: | :--- | :--- | :--- |
| R-01 | Assumption | Una solicitud de demostración con menos campos obligatorios aumenta la cantidad de administradores que la completan. | El formulario actual de la landing exige ocho campos obligatorios (`firstName`, `lastName`, `hotelName`, `jobTitle`, `email`, `accommodationType`, `roomsRange`, `referralSource`) |
| R-02 | Assumption | Un huésped completa la reserva sin ayuda de recepción si ve claramente las noches y el total antes de confirmar. | Lean UX Assumption 3 (el acceso digital reduce las esperas) y entrevistas a huéspedes |
| R-03 | Assumption | El personal opera más rápido si ve el estado de todas las habitaciones y puede filtrarlas. | Lean UX Assumption 2 e Hypothesis H2 (mejora de 15 % en productividad) |
| R-04 | Assumption | Al huésped le importa más controlar el entorno de la habitación que otras funciones. | Lean UX Assumption 1 e Hypothesis H1 |
| R-05 | Assumption | El check-in digital reduce al menos 40 % el tiempo de check-in. | Lean UX Assumption 3 e Hypothesis H3 |
| R-06 | Claim | «Las esperas en recepción son la principal frustración del huésped.» | El 75 % de los huéspedes entrevistados |
| R-07 | Claim | «Pagaría una suscripción mensual si justifica la mejora operativa.» | El 100 % de los administradores entrevistados |
| R-08 | Idea | Mostrar el formulario de demostración dentro del hero, justo después de elegir el perfil «Administro un hotel». | Equipo, a partir de la landing segmentada (US-24) |
| R-09 | Idea | Añadir filtros por estado y cambio rápido de estado sobre el mapa de habitaciones. | Equipo, a partir del mapa de habitaciones del staff (US-06) |
| R-10 | Idea | Reducir el peso de imágenes y recursos que bloquean el render para bajar el LCP móvil. | Lighthouse del 09/11/2026 |
| R-11 | Knowledge Gap | No sabemos qué porcentaje de los visitantes de la landing page llega a enviar el formulario de demostración. | No hay analítica instalada |
| R-12 | Knowledge Gap | No sabemos cuánto tarda un huésped en completar una reserva ni cuántos la abandonan antes de confirmarla. | No hay analítica instalada |
| R-13 | Knowledge Gap | No sabemos cuánto tarda el staff en ubicar una habitación y cambiar su estado. | Sin mediciones; las entrevistas fueron cualitativas |
| R-14 | Knowledge Gap | No sabemos si un LCP móvil superior a 4 s hace que los visitantes abandonen la landing page. | Lighthouse mide el LCP, pero no el abandono |

Las suposiciones R-04 y R-05 no se pueden probar con el producto actual: el check-in digital está fuera del backlog y el control del entorno solo existe como emulador en la API. Se registran como pendientes para un ciclo posterior y no entran al backlog de preguntas de este ciclo.

### 8.1.3. Experiment-Ready Questions

Una pregunta lista para experimentar puede basarse en una creencia (*belief-led*) o ser exploratoria cuando todavía no hay creencia previa.

**Preguntas impulsadas por creencias.**

| Id | Pregunta | Creencia que prueba | Tipo |
| :-: | :--- | :--- | :--- |
| Q-01 | ¿Reducir los campos obligatorios del formulario de demostración aumenta la proporción de visitantes que lo envían? | R-01, R-08 | Belief-led |
| Q-02 | ¿Mostrar un resumen con las noches y el total antes de confirmar aumenta la proporción de reservas que el huésped completa? | R-02 | Belief-led |
| Q-03 | ¿Filtrar el mapa de habitaciones por estado y cambiarlo desde el propio mapa reduce el tiempo que tarda el staff en actualizar una habitación? | R-03, R-09 | Belief-led |
| Q-04 | ¿Reducir el LCP móvil de la landing page por debajo de 2.5 s aumenta la proporción de visitantes que navegan más allá del hero? | R-10, R-14 | Belief-led |

**Preguntas exploratorias.**

| Id | Pregunta | Brecha que atiende |
| :-: | :--- | :--- |
| Q-05 | ¿Qué porcentaje de los visitantes de la landing page envía el formulario de demostración hoy? | R-11 |
| Q-06 | ¿En qué paso del flujo de reserva abandonan los huéspedes? | R-12 |
| Q-07 | ¿Cuánto tardan el administrador y el personal de recepción en ubicar una habitación y cambiar su estado con la interfaz actual? | R-13 |

**Las cinco W y una H.** Para descubrir premisas ocultas detrás de Q-01 se aplicó la técnica con la pregunta «¿por qué abandona el formulario de demostración?».

| Pregunta | Resultado |
| :--- | :--- |
| ¿Quién? | Un administrador o gerente de un hotel boutique que llega desde la landing page |
| ¿Qué hace? | Abre el formulario, lo lee y decide si lo completa |
| ¿Dónde? | En la sección `#demo` de la landing page, desde celular o computadora |
| ¿Cuándo? | Después de elegir el perfil «Administro un hotel» y de revisar los beneficios |
| ¿Por qué? | Premisa oculta: el visitante todavía no está seguro de querer una demostración y los ocho campos obligatorios le piden demasiado esfuerzo para una decisión temprana |
| ¿Cómo? | Se mide con la proporción de formularios enviados frente a los formularios vistos |

La técnica generó una pregunta exploratoria adicional, ya incluida como Q-05, porque la premisa oculta no puede evaluarse mientras se ignore la tasa actual de envío.

### 8.1.4. Question Backlog

El Question Backlog ordena las preguntas por el valor de la respuesta, no por el costo de una solución. Cada pregunta lleva su **por qué**, que justifica el esfuerzo del experimento, y cuatro puntajes de 1 a 5:

- **Confianza (C):** cuánto cree el equipo que ya conoce la respuesta. Un valor alto resta prioridad.
- **Riesgo (R):** qué tan grave es equivocarse si la creencia es falsa.
- **Impacto (I):** cuánto cambia el negocio o el producto con la respuesta.
- **Interés (N):** cuánto le importa al equipo conocerla.

**Prioridad = (6 − C) + R + I + N.** En caso de empate prevalece la pregunta con mayor riesgo.

| Orden | Id | Por qué | C | R | I | N | Prioridad |
| :-: | :-: | :--- | :-: | :-: | :-: | :-: | :-: |
| 1 | Q-05 | Sin esta línea base no se puede interpretar ningún experimento sobre la landing page | 1 | 4 | 5 | 4 | 18 |
| 2 | Q-01 | El formulario de demostración es el único canal de captación comercial de la landing page | 3 | 4 | 5 | 5 | 17 |
| 3 | Q-06 | La reserva es la función central del huésped y no sabemos dónde se pierde | 2 | 4 | 5 | 4 | 17 |
| 4 | Q-02 | Un resumen claro es un cambio barato con posible efecto directo en la reserva | 3 | 3 | 5 | 4 | 15 |
| 5 | Q-03 | La productividad del staff es la promesa central frente a los hoteles | 3 | 3 | 4 | 5 | 15 |
| 6 | Q-07 | Sin tiempos actuales no se puede afirmar una mejora | 2 | 3 | 4 | 3 | 14 |
| 7 | Q-04 | El LCP móvil es alto, pero no se sabe si afecta a los visitantes | 3 | 2 | 3 | 4 | 12 |

Los empates en 17 y en 15 no se pudieron resolver por riesgo, porque los pares tienen el mismo riesgo. Q-01 quedó antes que Q-06 por su mayor interés, y Q-02 antes que Q-03 por su menor costo de implementación.

**Backlog amplio y profundo.** El backlog *broad* contiene las siete preguntas, para ver el panorama. El backlog *deep* se limita a las tres preguntas con una variable manipulable y una métrica del dominio ya definida (8.2.2): Q-01, Q-02 y Q-03. Las demás se resuelven con medición, sin cambiar el producto: Q-05, Q-06 y Q-07 son líneas base que se obtienen con el mismo seguimiento que habilita los experimentos, y Q-04 se pospone hasta contar con esa medición.

### 8.1.5. Experiment Cards

Cada tarjeta resume el experimento antes de ejecutarlo. El **frente** contiene la pregunta, el por qué, la hipótesis y el Simplest Useful Thing. El **reverso** contiene las medidas, las condiciones y la escala, que se justifican en 8.2.

#### Experiment Card E-01: Formulario de demostración corto

| **Frente** | |
| :--- | :--- |
| Pregunta | Q-01: ¿reducir los campos obligatorios del formulario de demostración aumenta la proporción de visitantes que lo envían? |
| Por qué | El formulario es el único canal de captación comercial. Ocho campos obligatorios pueden frenar una decisión que todavía es temprana. |
| Hipótesis | Creemos que si el formulario de demostración solo exige nombre, apellido, correo y nombre del hotel, más administradores lo enviarán. Sabremos que es cierto si la tasa de envío del formulario corto llega al 20 % o más. |
| Qué (Simplest Useful Thing) | Una variante del formulario que marca como opcionales `jobTitle`, `accommodationType`, `roomsRange` y `referralSource`, sin cambiar el diseño visual. |

| **Reverso** | |
| :--- | :--- |
| Medidas | M-01 Tasa de envío del formulario de demostración (principal); M-02 tasa de visitantes que llegan a la sección `#demo` (secundaria); M-07 porcentaje de solicitudes con todos los campos completos (de control) |
| Condiciones | Control: formulario actual. Experimental: formulario corto. Asignación aleatoria 50/50 por visitante |
| Escala | 199 visitantes por grupo (398 en total), nivel de significancia 5 %, potencia 80 %, MDE de 10 puntos porcentuales sobre una línea base supuesta de 10 % |

#### Experiment Card E-02: Resumen de reserva antes de confirmar

| **Frente** | |
| :--- | :--- |
| Pregunta | Q-02: ¿mostrar un resumen con las noches y el total antes de confirmar aumenta la proporción de reservas que el huésped completa? |
| Por qué | La reserva es la función central del huésped. Un huésped que duda del total abandona sin pedir ayuda. La política de cancelación ya se muestra en el detalle de la habitación (revisión del 09/11/2026), por lo que el resumen se concentra en las fechas, las noches y el total. |
| Hipótesis | Creemos que si el huésped ve un resumen con las fechas, las noches, el precio por noche y el total antes de confirmar, completará más reservas. Sabremos que es cierto si la tasa de reservas completadas llega al 75 % o más. |
| Qué (Simplest Useful Thing) | Un paso de resumen entre la selección de habitación y el botón de confirmar, con datos que la API ya entrega. |

| **Reverso** | |
| :--- | :--- |
| Medidas | M-03 Tasa de finalización de la reserva (principal); M-04 tiempo hasta completar la reserva (secundaria); M-08 tasa de cancelación de reservas sin pago (de control) |
| Condiciones | Control: flujo actual. Experimental: flujo con paso de resumen. Asignación aleatoria 50/50 por huésped autenticado |
| Escala | 152 huéspedes por grupo (304 en total), nivel de significancia 5 %, potencia 80 %, MDE de 15 puntos porcentuales sobre una línea base supuesta de 60 % |

#### Experiment Card E-03: Filtros y cambio rápido de estado en el mapa de habitaciones

| **Frente** | |
| :--- | :--- |
| Pregunta | Q-03: ¿filtrar el mapa de habitaciones por estado y cambiarlo desde el propio mapa reduce el tiempo que tarda el staff en actualizar una habitación? |
| Por qué | La promesa central frente a los hoteles es la visibilidad en tiempo real y la productividad del personal (Hypothesis H2). |
| Hipótesis | Creemos que si el staff puede filtrar el mapa por estado y cambiarlo desde el propio mapa, actualizará las habitaciones más rápido. Sabremos que es cierto si el tiempo medio para localizar y actualizar una habitación es al menos 15 segundos menor que con el mapa actual. |
| Qué (Simplest Useful Thing) | Un filtro por estado y un menú de cambio de estado sobre cada habitación del mapa existente. |

| **Reverso** | |
| :--- | :--- |
| Medidas | M-05 Tiempo para localizar y actualizar el estado de una habitación (principal); M-06 errores de transición de estado rechazados por el sistema (de control) |
| Condiciones | Control: mapa actual y cambio de estado desde la pantalla de la habitación. Experimental: mapa con filtros y cambio rápido. Diseño cruzado: cada participante usa ambas versiones en orden alterno |
| Escala | 63 tareas por condición, nivel de significancia 5 %, potencia 80 %, MDE de 15 segundos sobre una desviación estándar supuesta de 30 segundos |

---

<div style="page-break-after: always;"></div>

## 8.2. Experiment Design

### 8.2.1. Hypotheses

Cada hipótesis de trabajo (H1) se empareja con su hipótesis nula (H0), que afirma que el cambio no produce diferencia o que cualquier diferencia se debe al azar. Las hipótesis son falsificables, comprobables y especifican su medida. El objetivo es **probarlas**, y no demostrar que son verdaderas.

| Experimento | Hipótesis nula (H0) | Hipótesis de trabajo (H1) |
| :--- | :--- | :--- |
| E-01 | La tasa de envío del formulario corto es igual a la del formulario actual: p<sub>B</sub> = p<sub>A</sub>. | La tasa de envío del formulario corto es mayor que la del formulario actual: p<sub>B</sub> − p<sub>A</sub> ≥ 10 puntos porcentuales. |
| E-02 | La tasa de reservas completadas con el paso de resumen es igual a la del flujo actual: p<sub>B</sub> = p<sub>A</sub>. | La tasa de reservas completadas con el paso de resumen es mayor: p<sub>B</sub> − p<sub>A</sub> ≥ 15 puntos porcentuales. |
| E-03 | El tiempo medio para actualizar una habitación con filtros y cambio rápido es igual al del mapa actual: μ<sub>B</sub> = μ<sub>A</sub>. | El tiempo medio con filtros y cambio rápido es menor: μ<sub>A</sub> − μ<sub>B</sub> ≥ 15 segundos. |

Las pruebas se plantean a dos colas con α = 0.05. Para E-01 y E-02 se usa la comparación de dos proporciones y para E-03, la comparación de medias pareadas.

### 8.2.2. Domain Business Metrics

Todas las Experiment Cards solo pueden citar las métricas de esta sección. Cada una tiene su fórmula, su técnica de recolección y su meta.

| Id | Métrica | Fórmula | Técnica de recolección | Meta |
| :-: | :--- | :--- | :--- | :--- |
| M-01 | Tasa de envío del formulario de demostración | Solicitudes de demostración creadas ÷ visitantes únicos que vieron el formulario | Evento `demo_form_viewed` en la landing page y registros de `POST /api/v1/demo-requests` en el backend | ≥ 20 % |
| M-02 | Alcance de la sección de demostración | Visitantes únicos que llegan a `#demo` ÷ visitantes únicos de la landing page | Eventos `landing_viewed` y `demo_section_reached` | ≥ 40 % |
| M-03 | Tasa de finalización de la reserva | Reservas creadas ÷ flujos de reserva iniciados | Evento `booking_flow_started` y registros de la tabla de reservas | ≥ 75 % |
| M-04 | Tiempo hasta completar la reserva | Mediana de (instante de creación de la reserva − instante de `booking_flow_started`) | Marcas de tiempo de los eventos y de la reserva | ≤ 120 s |
| M-05 | Tiempo para actualizar una habitación | Mediana de (cambio de estado confirmado − inicio de la tarea) | Cronometraje en la sesión de prueba y evento `room_status_changed` | ≤ 15 s |
| M-06 | Transiciones de estado rechazadas | Cambios de estado rechazados ÷ cambios de estado intentados | Respuestas de error de la API al cambiar el estado | ≤ 5 % |
| M-07 | Solicitudes de demostración completas | Solicitudes con los ocho campos informados ÷ solicitudes creadas | Registros de solicitudes de demostración en el backend | Solo seguimiento |
| M-08 | Cancelación de reservas sin pago | Reservas expiradas o canceladas sin pago ÷ reservas creadas | Estados de la reserva en el backend y proceso de expiración de `scheduler.yml` | ≤ 30 % |

Las metas son valores de trabajo que el equipo ajustará cuando se obtengan las líneas base de Q-05, Q-06 y Q-07. No son resultados observados.

### 8.2.3. Measures

Las medidas son la evidencia que responde la pregunta principal y detecta efectos secundarios. Se eligen solo las necesarias, durante el tiempo justo, para reducir costo y riesgo.

| Experimento | Medida principal | Medidas secundarias | Medida de control (*guardrail*) |
| :--- | :--- | :--- | :--- |
| E-01 | M-01 Tasa de envío | M-02 Alcance de la sección de demostración | M-07 Solicitudes completas: se vigila que el formulario corto no entregue solicitudes demasiado pobres para el equipo comercial |
| E-02 | M-03 Tasa de finalización | M-04 Tiempo hasta completar | M-08 Cancelación sin pago: se vigila que el resumen no atraiga reservas que luego no se pagan |
| E-03 | M-05 Tiempo para actualizar | Número de clics por tarea | M-06 Transiciones rechazadas: se vigila que el cambio rápido no provoque errores operativos |

### 8.2.4. Conditions

| Experimento | Condición de control (H0 es cierta) | Condición experimental (evidencia a favor de H1) | Asignación |
| :--- | :--- | :--- | :--- |
| E-01 | Formulario con ocho campos obligatorios | Formulario con cuatro campos obligatorios (nombre, apellido, correo y nombre del hotel) | Aleatoria 50/50 por visitante; el grupo se guarda en el navegador para que el mismo visitante vea siempre la misma versión |
| E-02 | Flujo de reserva actual | Flujo con paso de resumen antes de confirmar | Aleatoria 50/50 por huésped autenticado, a partir del identificador de usuario |
| E-03 | Mapa de habitaciones actual | Mapa con filtros por estado y cambio rápido | Diseño cruzado: cada participante realiza las mismas tareas con las dos versiones, alternando el orden |

**Población.** E-01 se aplica a los visitantes de la landing page que eligen el perfil «Administro un hotel». E-02, a los huéspedes con cuenta que inician una reserva en la aplicación web. E-03, al personal con rol de administrador o recepción, en sesiones de prueba moderadas.

### 8.2.5. Scale Calculations and Decisions

La escala responde a dos preguntas: con qué certeza se quiere decidir y qué tan pequeño es el cambio que vale la pena detectar.

**Parámetros comunes.**

- **Nivel de significancia (α):** 5 %, prueba a dos colas, lo que da z<sub>α/2</sub> = 1.96. Controla el error Tipo I.
- **Potencia estadística (1 − β):** 80 %, lo que da z<sub>β</sub> = 0.84. Controla el error Tipo II. Se eligió el extremo inferior del rango habitual de 80 % a 95 % por el tamaño del tráfico que puede esperar un producto en etapa temprana.
- **Efecto mínimo detectable (MDE):** el cambio mínimo que justificaría el costo de mantener la variante.

**Fórmulas.**

Para comparar dos proporciones con tamaños iguales:

n = [ z<sub>α/2</sub> · √(2 p̄ (1 − p̄)) + z<sub>β</sub> · √(p<sub>1</sub>(1 − p<sub>1</sub>) + p<sub>2</sub>(1 − p<sub>2</sub>)) ]² ÷ (p<sub>2</sub> − p<sub>1</sub>)², con p̄ = (p<sub>1</sub> + p<sub>2</sub>) ÷ 2

Para comparar medias:

n = 2 (z<sub>α/2</sub> + z<sub>β</sub>)² σ² ÷ δ²

**Resultados.**

| Experimento | Línea base supuesta | MDE | Tamaño de muestra por grupo | Total |
| :--- | :--- | :--- | :---: | :---: |
| E-01 | p<sub>1</sub> = 10 % de envío | +10 puntos porcentuales (p<sub>2</sub> = 20 %) | 199 | 398 visitantes |
| E-02 | p<sub>1</sub> = 60 % de finalización | +15 puntos porcentuales (p<sub>2</sub> = 75 %) | 152 | 304 huéspedes |
| E-03 | σ = 30 s de desviación estándar | δ = 15 s | 63 | 126 tareas |

**Sensibilidad.** Si el equipo quisiera detectar un efecto menor, la muestra crece rápidamente, por lo que el MDE es la decisión de escala más costosa:

| Experimento | MDE alternativo | Muestra por grupo con 80 % de potencia | Con 90 % de potencia (MDE original) |
| :--- | :--- | :---: | :---: |
| E-01 | +5 puntos porcentuales | 686 | 266 |
| E-02 | +10 puntos porcentuales | 356 | 203 |
| E-03 | δ = 10 s | 142 | 85 |

**Decisiones de escala.**

1. Las líneas base (10 %, 60 % y σ = 30 s) son **supuestos de partida**, no mediciones. Se reemplazarán por los valores observados en las líneas base de Q-05, Q-06 y Q-07, y se recalculará la muestra antes de iniciar cada experimento.
2. El experimento se ejecuta hasta alcanzar la muestra calculada. No se detiene al ver un resultado favorable en el camino, porque mirar los datos antes de tiempo aumenta el error Tipo I.
3. Si el tráfico de la landing page no alcanza los 398 visitantes en un plazo razonable, el equipo prefiere mantener el MDE de 10 puntos y extender el plazo, y no aceptar un MDE mayor que haría el resultado poco útil.
4. Los datos de E-01 y E-02 provienen de usuarios reales del producto desplegado. Los de E-03 provienen de participantes de los segmentos objetivo en sesiones moderadas, no de integrantes del equipo.

### 8.2.6. Methods Selection

El método es la técnica; la pregunta es el objeto de investigación. El criterio es elegir **la cosa más simple y útil** que alcance la escala y las condiciones necesarias.

| Experimento | Método elegido | Por qué es suficiente | Alternativa descartada |
| :--- | :--- | :--- | :--- |
| E-01 | Prueba A/B en la landing page, con asignación por navegador | Mide el comportamiento real de visitantes y no requiere cuentas | Entrevistas: no entregan una tasa y la muestra es muy pequeña |
| E-02 | Prueba A/B en la aplicación web, con asignación por usuario | El identificador de usuario ya existe y permite una asignación estable | Prueba de usabilidad moderada: cuesta más por participante y no alcanza 304 huéspedes |
| E-03 | Prueba de usabilidad moderada con diseño cruzado | La muestra es pequeña (63 tareas por condición, es decir, unas 10 a 15 personas con varias tareas cada una) y el tiempo por tarea se mide con precisión | A/B en producción: los hoteles son pocos y las tareas, poco frecuentes |

**Reglas éticas y de integridad.**

- **Un solo experimento por persona y por tema.** E-01 (landing), E-02 (reserva del huésped) y E-03 (mapa de habitaciones del staff) actúan sobre pantallas y poblaciones distintas. Un mismo visitante no es expuesto a dos experimentos sobre el mismo tema.
- **No causar daño.** Ninguna variante oculta un precio, una condición o una advertencia. En E-02, la variante agrega información y nunca la quita. En E-03, el cambio rápido no omite las reglas de transición de estado del backend.
- **Datos mínimos.** Solo se registran los eventos necesarios para las métricas de 8.2.2, con un identificador anónimo y sin datos personales en los eventos de la landing page, en línea con la Ley N.º 29733, de Protección de Datos Personales.
- **Transparencia.** La landing page y la aplicación incluirán un aviso de qué se mide y con qué fin en los términos y condiciones.

### 8.2.7. Data Analytics: Goals, KPIs and Metrics Selection

La selección analítica busca economía de rastreo: se mide lo imprescindible para detectar el cambio buscado, y nada más.

| Meta del negocio | KPI | Métrica de 8.2.2 | Experimento | Decisión que habilita |
| :--- | :--- | :--- | :---: | :--- |
| Captar más hoteles interesados | Conversión de visitante a solicitud de demostración | M-01, M-02 | E-01 | Adoptar o descartar el formulario corto |
| Facilitar que el huésped reserve sin ayuda | Reservas completadas por flujo iniciado | M-03, M-04, M-08 | E-02 | Adoptar o descartar el paso de resumen |
| Mejorar la productividad del staff | Tiempo por tarea de gestión de habitaciones | M-05, M-06 | E-03 | Adoptar o descartar los filtros y el cambio rápido |

**Métricas que se decidió no medir.** Páginas vistas totales, tiempo en la página y clics sin relación con las tres decisiones anteriores: son métricas de vanidad que no cambian ninguna decisión del producto.

### 8.2.8. Web and Mobile Tracking Plan

El plan de seguimiento define qué eventos se registran, dónde y con qué propiedades. **Estado:** el backend ya conserva las solicitudes de demostración y las reservas con sus estados; los eventos de cliente aún no están implementados y corresponden a las historias de usuario de 8.3.1.

| Evento | Producto | Se dispara cuando | Propiedades | Métrica | Estado |
| :--- | :--- | :--- | :--- | :-: | :--- |
| `landing_viewed` | Landing page | Se carga la página | `variant`, `profile`, `locale`, `device` | M-02 | Por implementar |
| `demo_section_reached` | Landing page | La sección `#demo` entra en pantalla | `variant`, `profile` | M-02 | Por implementar |
| `demo_form_viewed` | Landing page | El formulario es visible por primera vez | `variant` | M-01 | Por implementar |
| `demo_request_submitted` | Landing page | El backend responde 201 a `POST /api/v1/demo-requests` | `variant`, `fields_completed` | M-01, M-07 | El registro en el backend existe; falta el evento con `variant` |
| `booking_flow_started` | Web y móvil | El huésped abre el detalle de una habitación y pulsa reservar | `variant`, `room_id`, `nights` | M-03, M-04 | Por implementar |
| `booking_summary_viewed` | Web | Se muestra el paso de resumen | `variant`, `total` | M-03 | Por implementar |
| `booking_created` | Web y móvil | La API crea la reserva | `variant`, `booking_id` | M-03, M-04 | La reserva existe en el backend; falta el evento con `variant` |
| `booking_cancelled_unpaid` | Backend | Una reserva expira o se cancela sin pago | `booking_id` | M-08 | Dato existente en el backend |
| `room_status_filter_used` | Web | El staff aplica un filtro de estado | `variant`, `status` | M-05 | Por implementar |
| `room_status_changed` | Web | El backend confirma un cambio de estado | `variant`, `from`, `to`, `duration_ms` | M-05, M-06 | Por implementar |
| `room_status_change_rejected` | Web | El backend rechaza una transición | `from`, `to`, `error_code` | M-06 | Por implementar |

**Principios del plan.**

- **Identificador anónimo.** La landing page usa un identificador aleatorio guardado en el navegador. La aplicación usa el identificador de usuario existente, sin enviarlo a terceros.
- **Una fuente de verdad.** Los eventos que ya existen como datos del backend (reservas, solicitudes de demostración) se leen del backend y no se duplican en el cliente.
- **Variante en todos los eventos.** Toda medida de un experimento incluye `variant` (`A` o `B`), para que el análisis separe los grupos.
- **Retención limitada.** Los eventos se conservan solo durante el experimento y su análisis.

---

<div style="page-break-after: always;"></div>

## 8.3. Experimentation

### 8.3.1. To-Be User Stories

Las historias To-Be se derivan del diseño de 8.2: cada una habilita una variante, un evento del plan de seguimiento o la lectura de resultados. Siguen el formato del Capítulo III y su numeración continúa desde US-60, para no coincidir con las historias existentes (US-01 a US-53).

<table>
  <tr>
    <th>Story ID</th>
    <th>Title</th>
    <th>Description</th>
    <th>Acceptance Criteria</th>
    <th>Related to (Epic ID)</th>
  </tr>

  <tr>
    <td>US-60</td>
    <td>Short demo request form variant</td>
    <td class="user-story-desc"><strong>As an</strong> interested visitor, <strong>I want</strong> to request a demo by filling only my name, email and hotel name <strong>so that</strong> I can start the conversation without a long form.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Required fields</strong><br>
      <strong>Given that</strong> I am assigned to variant B, <strong>when</strong> I open the demo form, <strong>then</strong> only first name, last name, email and hotel name are required and the remaining fields are marked optional.<br>
      <strong>Scenario 2: Successful submission</strong><br>
      <strong>Given that</strong> I filled the required fields, <strong>when</strong> I submit the form, <strong>then</strong> the request is registered with the same validations as variant A and I receive the immediate confirmation.<br>
      <strong>Scenario 3: Same variant for the same visitor</strong><br>
      <strong>Given that</strong> I was assigned to a variant, <strong>when</strong> I return to the landing page from the same browser, <strong>then</strong> I see the same form.
    </td>
    <td>EP-06</td>
  </tr>

  <tr>
    <td>US-61</td>
    <td>Landing page event tracking</td>
    <td class="user-story-desc"><strong>As a</strong> product owner, <strong>I want</strong> the landing page to record anonymous view and form events with their variant <strong>so that</strong> I can calculate the demo conversion.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Events recorded</strong><br>
      <strong>Given that</strong> a visitor loads the page, reaches the demo section and views the form, <strong>when</strong> each of these happens, <strong>then</strong> the events <code>landing_viewed</code>, <code>demo_section_reached</code> and <code>demo_form_viewed</code> are recorded once per visit with the variant.<br>
      <strong>Scenario 2: No personal data</strong><br>
      <strong>Given that</strong> an event is recorded, <strong>when</strong> I inspect its content, <strong>then</strong> it contains an anonymous identifier and no name, email or phone.<br>
      <strong>Scenario 3: Failure does not affect the visitor</strong><br>
      <strong>Given that</strong> the event service is unavailable, <strong>when</strong> the visitor uses the page, <strong>then</strong> the page keeps working and the form can still be submitted.
    </td>
    <td>EP-04</td>
  </tr>

  <tr>
    <td>US-62</td>
    <td>Variant assignment service</td>
    <td class="user-story-desc"><strong>As a</strong> product owner, <strong>I want</strong> users to be assigned to a variant randomly and consistently <strong>so that</strong> the groups of each experiment are comparable.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Balanced assignment</strong><br>
      <strong>Given that</strong> an experiment is active, <strong>when</strong> new users arrive, <strong>then</strong> they are assigned to variant A or B with a 50/50 split.<br>
      <strong>Scenario 2: Stable assignment</strong><br>
      <strong>Given that</strong> a user has a variant, <strong>when</strong> the user returns, <strong>then</strong> the same variant is shown.<br>
      <strong>Scenario 3: Experiment switch</strong><br>
      <strong>Given that</strong> an experiment is not active, <strong>when</strong> a user arrives, <strong>then</strong> the control version is shown and no variant is recorded.
    </td>
    <td>EP-04</td>
  </tr>

  <tr>
    <td>US-63</td>
    <td>Booking summary before confirmation</td>
    <td class="user-story-desc"><strong>As a</strong> guest, <strong>I want</strong> to see the dates, nights, nightly price and total before I confirm <strong>so that</strong> I book with confidence.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Summary shown</strong><br>
      <strong>Given that</strong> I selected a room and dates and I am in variant B, <strong>when</strong> I continue, <strong>then</strong> I see a summary with the dates, number of nights, price per night and total.<br>
      <strong>Scenario 2: Total matches the booking</strong><br>
      <strong>Given that</strong> I confirm from the summary, <strong>when</strong> the booking is created, <strong>then</strong> the booking total equals the total shown in the summary.<br>
      <strong>Scenario 3: Back without losing data</strong><br>
      <strong>Given that</strong> I am in the summary, <strong>when</strong> I go back to change the dates, <strong>then</strong> my previous selection is kept.
    </td>
    <td>EP-03</td>
  </tr>

  <tr>
    <td>US-64</td>
    <td>Booking flow event tracking</td>
    <td class="user-story-desc"><strong>As a</strong> product owner, <strong>I want</strong> to record when a guest starts and completes a booking <strong>so that</strong> I can calculate the completion rate and the time to book.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Start and completion</strong><br>
      <strong>Given that</strong> a guest starts a booking, <strong>when</strong> the booking is created, <strong>then</strong> <code>booking_flow_started</code> and <code>booking_created</code> are recorded with their timestamps and the variant.<br>
      <strong>Scenario 2: Abandonment</strong><br>
      <strong>Given that</strong> a guest starts a booking, <strong>when</strong> the guest leaves without confirming, <strong>then</strong> only <code>booking_flow_started</code> exists for that flow.<br>
      <strong>Scenario 3: Mobile and web</strong><br>
      <strong>Given that</strong> a guest books from the mobile app or from the web, <strong>when</strong> the flow finishes, <strong>then</strong> the same events are recorded with the product that originated them.
    </td>
    <td>EP-04</td>
  </tr>

  <tr>
    <td>US-65</td>
    <td>Room status filter and quick change</td>
    <td class="user-story-desc"><strong>As a</strong> hotel staff member, <strong>I want</strong> to filter the room map by status and change a room's status from the map <strong>so that</strong> I update rooms faster.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Filter by status</strong><br>
      <strong>Given that</strong> I am in the room map in variant B, <strong>when</strong> I select a status, <strong>then</strong> only the rooms with that status are shown and the counts per status stay visible.<br>
      <strong>Scenario 2: Quick change</strong><br>
      <strong>Given that</strong> I selected a room, <strong>when</strong> I choose a new status from the room menu, <strong>then</strong> the change is applied with the same transition rules as in the room screen.<br>
      <strong>Scenario 3: Invalid transition</strong><br>
      <strong>Given that</strong> a transition is not allowed, <strong>when</strong> I attempt it from the map, <strong>then</strong> the system rejects it and explains why.
    </td>
    <td>EP-02</td>
  </tr>

  <tr>
    <td>US-66</td>
    <td>Room task timing instrumentation</td>
    <td class="user-story-desc"><strong>As a</strong> product owner, <strong>I want</strong> to record the duration and result of room status changes <strong>so that</strong> I can measure the time to update a room.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Duration recorded</strong><br>
      <strong>Given that</strong> a staff member changes a room's status, <strong>when</strong> the backend confirms it, <strong>then</strong> <code>room_status_changed</code> is recorded with the origin and destination status, the duration and the variant.<br>
      <strong>Scenario 2: Rejection recorded</strong><br>
      <strong>Given that</strong> the backend rejects a transition, <strong>when</strong> the response is received, <strong>then</strong> <code>room_status_change_rejected</code> is recorded with the error code.
    </td>
    <td>EP-04</td>
  </tr>

  <tr>
    <td>US-67</td>
    <td>Experiment metrics report</td>
    <td class="user-story-desc"><strong>As a</strong> product owner, <strong>I want</strong> a report of each domain metric split by variant <strong>so that</strong> I can analyze the result of an experiment.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Metrics by variant</strong><br>
      <strong>Given that</strong> an experiment has recorded events, <strong>when</strong> I request its report, <strong>then</strong> I get the sample size, the main metric and the guardrail metrics for variant A and variant B.<br>
      <strong>Scenario 2: Sample not reached</strong><br>
      <strong>Given that</strong> the planned sample size was not reached, <strong>when</strong> I request the report, <strong>then</strong> the report states that the result is not conclusive yet.<br>
      <strong>Scenario 3: Authorized access</strong><br>
      <strong>Given that</strong> I am not an administrator, <strong>when</strong> I request the report, <strong>then</strong> access is denied.
    </td>
    <td>EP-04</td>
  </tr>
</table>

### 8.3.2. To-Be Product Backlog

El backlog To-Be ordena las historias de 8.3.1 según su dependencia con los experimentos: primero el seguimiento y la asignación, que habilitan todas las medidas, y después las variantes. Los puntos de historia siguen la escala 1 / 2 / 3 / 5 / 8 del Capítulo III.

<table border="1" cellpadding="8" cellspacing="0">
  <thead>
    <tr>
      <th>Order</th>
      <th>User Story Id</th>
      <th>Title</th>
      <th>Description</th>
      <th>Experiment</th>
      <th>Story Points (1 / 2 / 3 / 5 / 8)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <td>US-62</td>
      <td>Variant assignment service</td>
      <td><strong>As a</strong> product owner, <strong>I want</strong> users to be assigned to a variant randomly and consistently <strong>to</strong> compare comparable groups.</td>
      <td>E-01, E-02, E-03</td>
      <td>3</td>
    </tr>
    <tr>
      <td>2</td>
      <td>US-61</td>
      <td>Landing page event tracking</td>
      <td><strong>As a</strong> product owner, <strong>I want</strong> the landing page to record anonymous view and form events <strong>to</strong> calculate the demo conversion.</td>
      <td>E-01</td>
      <td>3</td>
    </tr>
    <tr>
      <td>3</td>
      <td>US-64</td>
      <td>Booking flow event tracking</td>
      <td><strong>As a</strong> product owner, <strong>I want</strong> to record when a guest starts and completes a booking <strong>to</strong> calculate the completion rate.</td>
      <td>E-02</td>
      <td>3</td>
    </tr>
    <tr>
      <td>4</td>
      <td>US-66</td>
      <td>Room task timing instrumentation</td>
      <td><strong>As a</strong> product owner, <strong>I want</strong> to record the duration and result of room status changes <strong>to</strong> measure the time to update a room.</td>
      <td>E-03</td>
      <td>2</td>
    </tr>
    <tr>
      <td>5</td>
      <td>US-60</td>
      <td>Short demo request form variant</td>
      <td><strong>As an</strong> interested visitor, <strong>I want</strong> to request a demo by filling only my name, email and hotel name <strong>to</strong> start the conversation without a long form.</td>
      <td>E-01</td>
      <td>2</td>
    </tr>
    <tr>
      <td>6</td>
      <td>US-63</td>
      <td>Booking summary before confirmation</td>
      <td><strong>As a</strong> guest, <strong>I want</strong> to see the dates, nights, price and total before I confirm <strong>to</strong> book with confidence.</td>
      <td>E-02</td>
      <td>3</td>
    </tr>
    <tr>
      <td>7</td>
      <td>US-65</td>
      <td>Room status filter and quick change</td>
      <td><strong>As a</strong> hotel staff member, <strong>I want</strong> to filter the room map by status and change a room's status from the map <strong>to</strong> update rooms faster.</td>
      <td>E-03</td>
      <td>5</td>
    </tr>
    <tr>
      <td>8</td>
      <td>US-67</td>
      <td>Experiment metrics report</td>
      <td><strong>As a</strong> product owner, <strong>I want</strong> a report of each domain metric split by variant <strong>to</strong> analyze the result of an experiment.</td>
      <td>E-01, E-02, E-03</td>
      <td>5</td>
    </tr>
  </tbody>
</table>

**Total de puntos del backlog To-Be:** 26.

**Criterio de orden.** Las historias 1 a 4 son prerrequisitos de medición: sin asignación de variantes ni eventos, ninguna variante produce evidencia utilizable. Las historias 5 a 7 son las variantes de los tres experimentos, y la historia 8 cierra el ciclo con el análisis.

---

<div style="page-break-after: always;"></div>

### 8.3.3. Pipeline-supported, Experiment-Driven To-Be Software Platform Lifecycle

Cada variante de un experimento es un incremento de software y recorre el mismo pipeline que describe el Capítulo VII. El experimento solo empieza cuando la variante está en producción y la asignación de US-62 la activa.

| Paso | Qué ocurre | Herramienta o workflow (Capítulos VI y VII) | Estado para US-60 a US-67 |
| :-: | :--- | :--- | :--- |
| 1 | Se crea una rama `feature/*` desde `develop` para la historia | GitFlow (7.2.2) | Pendiente |
| 2 | Se abre un *pull request* hacia `develop`. El backend exige una aprobación y los *checks* en verde | *Ruleset* «Protect main and develop» del repositorio `backend` (6.2.2) | Pendiente |
| 3 | Integración continua de la API: *Lint*, *Dependency audit*, *Build & test* y, en cada *push*, *Package API* | GitHub Actions, `ci-backend.yml` (7.1.2) | Pendiente |
| 4 | Integración de la landing page y la aplicación web: Vercel construye una vista previa por cada *pull request* | Vercel *Preview* (7.2.1). El workflow `ci.yml` (compilación y, en la web, ESLint) está propuesto y todavía no está integrado (7.1) | Pendiente |
| 5 | Se libera de `develop` a `main`. La API se despliega en Render solo con los *checks* en verde; la imagen Docker se publica y se firma | `render.yaml` (`autoDeployTrigger: checksPass`) y `docker-publish.yml` (7.3) | Pendiente |
| 6 | La landing page y la aplicación web se publican en producción | Vercel, *push* a `main` (7.3.2) | Pendiente |
| 7 | Se activa el experimento: la asignación de US-62 reparte las variantes A y B; con el experimento inactivo se muestra el control | US-62 | Pendiente; hoy no existen banderas de funcionalidad (7.3.1) |
| 8 | Se vigilan la disponibilidad y las métricas de control durante el experimento | `scheduler.yml`, Render, Vercel (7.4) y el reporte de US-67 | Pendiente para US-67 |

La aplicación móvil no tiene un pipeline integrado: su compilación y distribución son manuales (7.3.2), por lo que sus eventos llegan a los usuarios cuando se distribuye un APK nuevo.

#### 8.3.3.1. To-Be Sprint Backlogs

El backlog de 8.3.2 se reparte en dos Sprints propuestos, que continúan la numeración del Capítulo V: el Sprint 4 reúne los prerrequisitos de medición (órdenes 1 a 4, 11 puntos) y el Sprint 5, las variantes y el reporte (órdenes 5 a 8, 15 puntos). Las horas son una estimación inicial que el equipo debe confirmar en cada *Sprint Planning*.

**URL del tablero:** `Por completar`

| Sprint # | User Story Id | User Story Title | Task Id | Task Title | Description | Estimation (Hours) | Assigned To | Status |
| :-: | :-: | :--- | :-: | :--- | :--- | :-: | :--- | :-: |
| 4 | US-62 | Variant assignment service | T-62.1 | Configurar experimentos | Registrar en la API cada experimento con su estado activo o inactivo y el reparto 50/50 | 4 | `Por completar` | To-do |
| 4 | US-62 | Variant assignment service | T-62.2 | Asignar variante estable | Asignar y conservar la variante por visitante (landing) y por usuario (web) | 5 | `Por completar` | To-do |
| 4 | US-62 | Variant assignment service | T-62.3 | Probar la asignación | Probar el reparto, la estabilidad y el experimento inactivo | 3 | `Por completar` | To-do |
| 4 | US-61 | Landing page event tracking | T-61.1 | Recibir eventos | Crear el servicio que registra eventos anónimos con su variante | 5 | `Por completar` | To-do |
| 4 | US-61 | Landing page event tracking | T-61.2 | Instrumentar la landing | Emitir `landing_viewed`, `demo_section_reached`, `demo_form_viewed` y `demo_request_submitted` una vez por visita | 4 | `Por completar` | To-do |
| 4 | US-61 | Landing page event tracking | T-61.3 | Verificar privacidad y fallos | Comprobar que no se envían datos personales y que la página funciona si el servicio de eventos falla | 2 | `Por completar` | To-do |
| 4 | US-64 | Booking flow event tracking | T-64.1 | Instrumentar la reserva web | Emitir `booking_flow_started` y `booking_created` con variante, producto y marca de tiempo | 4 | `Por completar` | To-do |
| 4 | US-64 | Booking flow event tracking | T-64.2 | Instrumentar la reserva móvil | Emitir los mismos eventos desde la aplicación Flutter | 4 | `Por completar` | To-do |
| 4 | US-64 | Booking flow event tracking | T-64.3 | Probar finalización y abandono | Verificar que un flujo abandonado solo registra el inicio | 2 | `Por completar` | To-do |
| 4 | US-66 | Room task timing instrumentation | T-66.1 | Medir el cambio de estado | Emitir `room_status_changed` con origen, destino, duración y variante | 3 | `Por completar` | To-do |
| 4 | US-66 | Room task timing instrumentation | T-66.2 | Registrar rechazos | Emitir `room_status_change_rejected` con el código de error | 2 | `Por completar` | To-do |
| 5 | US-60 | Short demo request form variant | T-60.1 | Aceptar el formulario corto | Hacer opcionales en la API los cuatro campos de la variante B, sin cambiar las demás validaciones | 3 | `Por completar` | To-do |
| 5 | US-60 | Short demo request form variant | T-60.2 | Crear la variante en la landing | Marcar los campos opcionales y mostrar el formulario según la variante asignada | 3 | `Por completar` | To-do |
| 5 | US-63 | Booking summary before confirmation | T-63.1 | Crear el paso de resumen | Mostrar fechas, noches, precio por noche y total antes de confirmar, y emitir `booking_summary_viewed` | 6 | `Por completar` | To-do |
| 5 | US-63 | Booking summary before confirmation | T-63.2 | Validar total y regreso | Comprobar que el total coincide con la reserva creada y que al volver se conserva la selección | 3 | `Por completar` | To-do |
| 5 | US-65 | Room status filter and quick change | T-65.1 | Filtrar el mapa | Añadir el filtro por estado con conteos visibles y emitir `room_status_filter_used` | 5 | `Por completar` | To-do |
| 5 | US-65 | Room status filter and quick change | T-65.2 | Cambiar estado desde el mapa | Crear el menú de cambio rápido con las reglas de transición del backend | 6 | `Por completar` | To-do |
| 5 | US-65 | Room status filter and quick change | T-65.3 | Probar transiciones inválidas | Verificar el rechazo y el mensaje explicativo | 3 | `Por completar` | To-do |
| 5 | US-67 | Experiment metrics report | T-67.1 | Calcular métricas por variante | Entregar tamaño de muestra, métrica principal y de control, y avisar si no se alcanzó la muestra | 6 | `Por completar` | To-do |
| 5 | US-67 | Experiment metrics report | T-67.2 | Restringir el acceso | Permitir el reporte solo a administradores y probar el acceso denegado | 2 | `Por completar` | To-do |

#### 8.3.3.2. Implemented To-Be Landing Page Evidence

La landing page aloja el experimento E-01: la variante corta del formulario de demostración (US-60) y el seguimiento anónimo de visitas, alcance de la sección `#demo` y envíos (US-61). A la fecha, ninguna de las dos historias tiene commits.

| Repository | Branch | Commit Id | Commit Message | Committed on |
| :--- | :--- | :-: | :--- | :-: |
| `landing-page` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |

> **Por completar (captura):** formulario de demostración, variante A (ocho campos obligatorios) frente a variante B (cuatro campos obligatorios).

> **Por completar (captura):** eventos `landing_viewed`, `demo_section_reached`, `demo_form_viewed` y `demo_request_submitted` registrados con `variant`.

#### 8.3.3.3. Implemented To-Be Frontend-Web Application Evidence

La aplicación web aloja E-02 (paso de resumen de la reserva, US-63, con sus eventos, US-64) y E-03 (filtro y cambio rápido en el mapa de habitaciones, US-65, con la medición de tiempos y rechazos, US-66). A la fecha, ninguna de estas historias tiene commits.

| Repository | Branch | Commit Id | Commit Message | Committed on |
| :--- | :--- | :-: | :--- | :-: |
| `frontend` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |

> **Por completar (captura):** flujo de reserva, variante A (sin resumen) frente a variante B (con resumen de fechas, noches, precio y total).

> **Por completar (captura):** mapa de habitaciones, variante A (actual) frente a variante B (filtros y cambio rápido).

> **Por completar (captura):** eventos `booking_flow_started`, `booking_summary_viewed`, `booking_created`, `room_status_filter_used`, `room_status_changed` y `room_status_change_rejected` registrados.

#### 8.3.3.4. Implemented To-Be Native-Mobile Application Evidence

La aplicación móvil Flutter no tiene una variante experimental. Su aporte es registrar `booking_flow_started` y `booking_created` (US-64), identificando el producto de origen, para conocer la línea base de la reserva en móvil. Estos eventos no entran en la comparación A/B de E-02, que se limita a la aplicación web. A la fecha, no hay commits de esta historia.

| Repository | Branch | Commit Id | Commit Message | Committed on |
| :--- | :--- | :-: | :--- | :-: |
| `mobile` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |

> **Por completar (captura):** flujo de reserva en la aplicación móvil.

> **Por completar (captura):** eventos `booking_flow_started` y `booking_created` registrados con su producto de origen.

#### 8.3.3.5. Implemented To-Be RESTful API and/or Serverless Backend Evidence

La API habilita los experimentos con la asignación de variantes (US-62) y cierra el ciclo con el reporte de métricas por variante (US-67). También debe recibir los eventos y aceptar el formulario corto. Hoy ya conserva las solicitudes de demostración (`POST /api/v1/demo-requests`) y las reservas con sus estados; la asignación, la recepción de eventos y el reporte todavía no se han implementado.

| Repository | Branch | Commit Id | Commit Message | Committed on |
| :--- | :--- | :-: | :--- | :-: |
| `backend` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |

> **Por completar (captura):** endpoints de asignación de variantes (US-62) en Scalar, con una petición y su respuesta de ejemplo.

> **Por completar (captura):** endpoint del reporte de métricas (US-67) en Scalar, con la respuesta autorizada y el acceso denegado.

#### 8.3.3.6. Team Collaboration Insights

La primera tabla cuenta los commits de código desde el 09/11/2026 en todas las ramas de los repositorios del producto, sin commits de fusión. La correspondencia entre autor de Git e integrante usa el nombre de usuario o el correo, como en la sección Project Report Collaboration Insights.

| Integrante | Autor en Git | `backend` | `frontend` | `mobile` | `landing-page` | Total |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| Bonifacio Jaramillo, Samuel Jesus | `Samuel`, `samuelbonifacio015` | 0 | 0 | 0 | 0 | 0 |
| Galindo Manuel, Alejandro Manuel | `Alejandro` | 0 | 0 | 0 | 0 | 0 |
| Ponce Perales, Alberto Alejandro | `Alberto Alejandro Ponce Perales` | 0 | 0 | 0 | 0 | 0 |
| Sulca Sanchez, Piero Angel | `psulca` | 6 | 3 | 2 | 0 | 11 |
| Verona Flores, Ítalo Sebastián | `okami`, `Italo Verona`, `Italo Sebastian Verona Flores` | 0 | 0 | 0 | 0 | 0 |

| Repository | Branch | Commit Id | Commit Message | Committed on |
| :--- | :--- | :-: | :--- | :-: |
| `backend` | `develop`, `main` | `abbd1c8` | fix(deps): pin patched MySqlConnector and cryptography packages | 10/11/2026 |
| `backend` | `develop`, `main` | `f7f5e74` | refactor(tests): trim redundant comments in test helpers | 09/11/2026 |
| `backend` | `develop`, `main` | `87c74df` | ci(backend): run tests against a MySQL 8.0.36 service container | 09/11/2026 |
| `backend` | `develop`, `main` | `ffaeb6b` | test(profiles): skip or fail the MySQL concurrency test instead of passing silently | 09/11/2026 |
| `backend` | `develop`, `main` | `e3e23ed` | test(bdd): add scenario rejecting a booking whose check-in is in the past | 09/11/2026 |
| `backend` | `develop`, `main` | `1355158` | test(bdd): use dates relative to today in booking scenarios | 09/11/2026 |
| `frontend` | `develop` | `6973360` | refactor(tests): trim redundant comments in integration test setup | 09/11/2026 |
| `frontend` | `develop` | `f35f8cc` | test: add guest account flow integration test against the real backend | 09/11/2026 |
| `frontend` | `develop` | `94a390e` | build: add vitest and jsdom for integration tests against a local backend | 09/11/2026 |
| `mobile` | `main` | `3d91728` | refactor(tests): trim redundant comments in integration test | 09/11/2026 |
| `mobile` | `main` | `ae08187` | test: add guest account flow integration test against the real backend | 09/11/2026 |

**Interpretación.**

1. Los 11 commits del periodo son de pruebas, integración continua y dependencias. Ninguno implementa una historia To-Be, así que todavía no hay evidencia de experimentación en el código.
2. Todos los commits de código del periodo pertenecen a un solo integrante. No se cumple el requisito de que todos participen en la implementación de cada producto; las tareas de 8.3.3.1 deben repartirse de modo que cada integrante tenga commits propios.
3. En el backend, estos cambios llegaron a `main` mediante los *pull requests* #14 y #15, y la ejecución de CI sobre `main` del 10/11/2026 terminó con éxito.

> **Por completar (captura):** *Insights → Contributors* de `backend`, `frontend`, `mobile` y `landing-page` para el periodo de TB2.

### 8.3.4. To-Be Validation Interviews

Las entrevistas de validación To-Be observan a usuarios de los segmentos objetivo usando las variantes. Complementan las mediciones de 8.4: ayudan a explicar por qué ocurre un comportamiento, pero su muestra no permite decidir por sí sola un experimento.

#### 8.3.4.1. Diseño de Entrevistas

El diseño parte de 6.3.1 y se concentra en las tareas que cambian con las variantes. Las sesiones requieren que US-63, US-64, US-65 y US-66 estén desplegadas.

**Condiciones comunes.**

- **Participantes:** de 3 a 5 por segmento, ajenos al equipo.
- **Duración:** 30 minutos por sesión.
- **Herramientas:** aplicación web en un entorno de prueba con cuentas y datos de prueba (para no crear reservas reales), grabación de pantalla y voz, Microsoft Stream para publicar el video, cronómetro como respaldo de los eventos y una ficha de observación.
- **Consentimiento y grabación:** antes de grabar se explica qué se registra, para qué se usa, quién lo verá y que la persona puede detener la sesión o retirar su consentimiento. Sin consentimiento expreso no se graba. El tratamiento sigue la Ley N.º 29733: datos mínimos, enlace privado y uso exclusivo para el proyecto académico.
- **Orden:** para reducir el efecto de aprendizaje, la mitad de las personas empieza por la variante A y la otra mitad, por la B.
- **Conducción:** quien entrevista no revela cuál variante es la nueva ni ayuda salvo bloqueo total; se pide pensar en voz alta.

**Segmento 1: Staff operativo y administradores (valida E-03).**

- **Objetivo:** comprobar si localizar y cambiar el estado de una habitación es más rápido y con menos errores usando filtros y cambio rápido.
- **Variantes:** A, mapa actual y cambio desde la pantalla de la habitación; B, mapa con filtros por estado y cambio rápido (US-65). Diseño cruzado: cada persona usa las dos.

| # | Tarea guionada (en A y en B, con habitaciones equivalentes) | Se registra |
| :-: | :--- | :--- |
| 1 | «Encuentra una habitación en mantenimiento y márcala como disponible» | M-05, M-06, clics |
| 2 | «Una habitación disponible tiene una avería: cámbiala a mantenimiento» | M-05, M-06, clics |
| 3 | «Di cuántas habitaciones están disponibles y cambia el estado de una de ellas» | M-05, M-06, clics |
| 4 | «Intenta un cambio de estado que el sistema no permite y explica qué entendiste» | M-06, comprensión del mensaje |

Las tareas 1 a 3 se realizan dos veces por variante (seis mediciones por condición y persona). Con 3 a 5 personas no se alcanzan las 63 tareas por condición de 8.2.5: estas sesiones son las primeras de las 10 a 15 personas previstas en 8.2.6.

**Preguntas de cierre:** ¿cuál versión te resultó más rápida y por qué?, ¿en qué momento dudaste?, ¿te preocupa cambiar un estado por error?, ¿cuál usarías en un turno con muchos huéspedes?

**Segmento 2: Huéspedes de hoteles boutique (valida E-02).**

- **Objetivo:** comprobar si el resumen de fechas, noches, precio y total ayuda a completar la reserva sin pedir ayuda.
- **Variantes:** A, flujo actual; B, flujo con paso de resumen (US-63). Cada persona prueba ambas en orden alterno. Esta comparación es cualitativa y no suma a los 304 huéspedes de la prueba A/B, que asigna una sola variante a cada huésped.

| # | Tarea guionada | Se registra |
| :-: | :--- | :--- |
| 1 | «Reserva una habitación para dos noches en las fechas indicadas» (primera variante) | M-03, M-04, errores |
| 2 | «Antes de confirmar, di cuánto vas a pagar y por cuántas noches» (en cada variante) | Respuesta correcta o incorrecta |
| 3 | «Antes de confirmar, cambia las fechas y continúa» | M-03, conservación de la selección |
| 4 | «Reserva una habitación en otras fechas» (segunda variante) | M-03, M-04, errores |

**Preguntas de cierre:** ¿qué dato te faltó antes de confirmar?, ¿en qué versión confiaste más en el total?, ¿qué te haría abandonar la reserva?

#### 8.3.4.2. Registro de Entrevistas

Las entrevistas no se han realizado. Se completa una ficha por persona (de 3 a 5 por segmento); las filas 4 y 5 se eliminan si no se usan.

| # | Segmento | Apellidos y nombres | Edad | Distrito | Captura del video | URL en Microsoft Stream | Minuto de inicio | Duración | Resumen |
| :-: | :--- | :--- | :-: | :--- | :--- | :--- | :-: | :-: | :--- |
| S1 | Staff operativo | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| S2 | Staff operativo | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| S3 | Staff operativo | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| S4 | Staff operativo | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| S5 | Staff operativo | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| H1 | Huésped | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| H2 | Huésped | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| H3 | Huésped | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| H4 | Huésped | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| H5 | Huésped | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |

---

<div style="page-break-after: always;"></div>

## 8.4. Experiment Aftermath & Analysis

### 8.4.1. Analysis and Interpretation of Results

Esta sección fija el plan de análisis **antes** de ver los datos, para que la decisión no se acomode al resultado. Los resultados están pendientes porque los experimentos no se han ejecutado.

**Reglas comunes.**

- α = 0.05, prueba a dos colas (8.2.1). Se informa la diferencia observada, su intervalo de confianza (IC) del 95 % y el p-valor, no solo si es «significativa» (Kohavi et al., 2020).
- No se decide antes de alcanzar la muestra planificada (8.2.5). Si no se alcanza, el resultado es **no concluyente**.
- Antes de comparar se comprueba que el reparto observado sea compatible con 50/50; un desbalance inesperado obliga a revisar la asignación (Kohavi et al., 2020).
- Una métrica de control (*guardrail*) deteriorada impide adoptar la variante aunque la métrica principal mejore.

**E-01: formulario de demostración corto.**

1. Unidad: visitante único que vio el formulario; cuenta una sola vez.
2. Calcular p<sub>A</sub> y p<sub>B</sub> (M-01: solicitudes creadas ÷ visitantes que vieron el formulario).
3. Prueba z de dos proporciones: z = (p<sub>B</sub> − p<sub>A</sub>) ÷ √(p̄ (1 − p̄) (1/n<sub>A</sub> + 1/n<sub>B</sub>)), con p̄ = proporción combinada.
4. IC 95 %: (p<sub>B</sub> − p<sub>A</sub>) ± 1.96 √(p<sub>A</sub>(1 − p<sub>A</sub>)/n<sub>A</sub> + p<sub>B</sub>(1 − p<sub>B</sub>)/n<sub>B</sub>).
5. Control: M-07 por variante; M-02 como métrica secundaria. M-07 no tiene meta en 8.2.2, así que el equipo debe fijar antes del inicio la caída tolerable: `Por completar`.

**E-02: resumen de reserva antes de confirmar.**

1. Unidad: huésped autenticado; se analiza su primer flujo de reserva, porque la asignación es por usuario.
2. Calcular M-03 por variante y aplicar la misma prueba z de dos proporciones y el mismo IC.
3. Secundaria: mediana de M-04 por variante.
4. Control: M-08 de la variante B no debe superar el 30 % (8.2.2) ni empeorar de forma relevante respecto de A.

**E-03: filtros y cambio rápido en el mapa de habitaciones.**

1. Unidad: par de tareas equivalentes (A y B) de la misma persona. Diferencia d = tiempo<sub>A</sub> − tiempo<sub>B</sub>.
2. Prueba t pareada (Student, 1908): t = d̄ ÷ (s<sub>d</sub> ÷ √n), con n − 1 grados de libertad. IC 95 %: d̄ ± t<sub>0.975, n−1</sub> · s<sub>d</sub> ÷ √n.
3. Se informa además la mediana de M-05 por variante. Como varias tareas provienen de la misma persona, se repite la prueba con el promedio por persona; si las diferencias son muy asimétricas, se contrasta con la prueba de rangos con signo (Wilcoxon, 1945).
4. Control: M-06 de la variante B no debe superar el 5 % (8.2.2).

**Regla de decisión.** Se aplica la primera fila que describa el caso, de arriba abajo.

| Resultado observado | E-01 y E-02 | E-03 | Decisión |
| :--- | :--- | :--- | :--- |
| Muestra no alcanzada | n<sub>A</sub> o n<sub>B</sub> menor que el objetivo | Menos de 63 pares | **No concluyente**: extender el plazo |
| Métrica de control fuera del límite | M-07 cae más de lo tolerado o M-08 > 30 % | M-06 > 5 % | **No adoptar** y corregir la causa |
| p ≥ 0.05 | No se rechaza H0 | No se rechaza H0 | **Mantener A**, sin concluir que ambas versiones son iguales |
| p < 0.05 en contra de B | B convierte menos | B es más lenta | **Descartar B** |
| p < 0.05 a favor de B, bajo la meta de la tarjeta | E-01: p<sub>B</sub> < 20 % o diferencia < 10 puntos. E-02: p<sub>B</sub> < 75 % o diferencia < 15 puntos | d̄ < 15 s | **No adoptar todavía**: valorar el costo de mantenerla o iterar el diseño |
| p < 0.05 a favor de B y meta alcanzada | E-01: p<sub>B</sub> ≥ 20 % y diferencia ≥ 10 puntos. E-02: p<sub>B</sub> ≥ 75 % y diferencia ≥ 15 puntos | d̄ ≥ 15 s | **Adoptar B** como versión por defecto |

**Resultados.** La diferencia, el IC, el p-valor y la decisión son por experimento (B − A) y se anotan en la fila B.

| Experimento | Grupo | n objetivo | n alcanzado | Métrica principal | Métrica de control | Diferencia | IC 95 % | p-valor | Decisión |
| :-: | :-: | :-: | :-: | :--- | :--- | :-: | :-: | :-: | :--- |
| E-01 | A | 199 | `Por completar` | M-01: `Por completar` | M-07: `Por completar` | — | — | — | — |
| E-01 | B | 199 | `Por completar` | M-01: `Por completar` | M-07: `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| E-02 | A | 152 | `Por completar` | M-03: `Por completar` | M-08: `Por completar` | — | — | — | — |
| E-02 | B | 152 | `Por completar` | M-03: `Por completar` | M-08: `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| E-03 | A | 63 | `Por completar` | M-05: `Por completar` | M-06: `Por completar` | — | — | — | — |
| E-03 | B | 63 | `Por completar` | M-05: `Por completar` | M-06: `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |

**Interpretación de cada experimento:** `Por completar` cuando existan resultados.

***Threats to validity* (amenazas a la validez).**

- **Tráfico bajo:** SmartStay es un producto en etapa temprana; alcanzar 398 visitantes y 304 huéspedes puede tomar mucho tiempo, y una ventana larga expone el experimento a cambios de temporada o de campaña.
- **Efecto de novedad y aprendizaje:** una pantalla nueva puede atraer más atención al inicio; en E-03, la segunda variante se beneficia de la práctica, lo que se mitiga alternando el orden.
- **Muestra pequeña y no independiente:** E-03 repite tareas en las mismas 10 a 15 personas; 63 tareas no equivalen a 63 personas.
- **Representatividad:** quienes participen en sesiones moderadas pueden no comportarse como el personal y los huéspedes en su trabajo o viaje real.
- **Instrumentación:** el identificador guardado en el navegador se pierde al cambiar de dispositivo o borrar datos, y un evento perdido sesga la tasa.
- **Disponibilidad:** el arranque en frío de Render (7.4) puede inflar M-04 y M-05 o provocar abandonos ajenos a la variante.

### 8.4.2. Re-scored and Re-prioritized Question Backlog

Después de cada experimento se vuelven a puntuar las preguntas con la escala de 8.1.4 y la fórmula **Prioridad = (6 − C) + R + I + N**.

**Regla de re-puntuación.**

| Resultado | Confianza (C) | Riesgo (R) | Impacto (I) e interés (N) |
| :--- | :--- | :--- | :--- |
| Hipótesis confirmada | Sube (hasta 5) | Baja | N baja; I se mantiene hasta implementar la decisión |
| Hipótesis no confirmada con la muestra completa | Sube: ya se sabe que el efecto esperado no apareció | Baja para esa creencia; se registra una pregunta nueva sobre la causa | Se revisan según la alternativa que se abra |
| No concluyente o no ejecutado | Sin cambio | Sin cambio | Sin cambio |
| Línea base medida (Q-05, Q-06, Q-07) | Sube a 4 o 5 | Baja | N baja; vuelve a subir si el valor sorprende |

Como los experimentos no se han ejecutado, hoy rige la tercera fila: el backlog conserva los puntajes y el orden de 8.1.4.

| Id | C / R / I / N originales | Prioridad original | C / R / I / N nuevos | Prioridad nueva | Cambio y motivo |
| :-: | :-: | :-: | :-: | :-: | :--- |
| Q-01 | 3 / 4 / 5 / 5 | 17 | `Por completar` | `Por completar` | `Por completar` según el resultado de E-01 |
| Q-02 | 3 / 3 / 5 / 4 | 15 | `Por completar` | `Por completar` | `Por completar` según el resultado de E-02 |
| Q-03 | 3 / 3 / 4 / 5 | 15 | `Por completar` | `Por completar` | `Por completar` según el resultado de E-03 |
| Q-04 | 3 / 2 / 3 / 4 | 12 | `Por completar` | `Por completar` | `Por completar`; pospuesta hasta tener la medición |
| Q-05 | 1 / 4 / 5 / 4 | 18 | `Por completar` | `Por completar` | `Por completar` con la línea base de la landing page |
| Q-06 | 2 / 4 / 5 / 4 | 17 | `Por completar` | `Por completar` | `Por completar` con la línea base de la reserva |
| Q-07 | 2 / 3 / 4 / 3 | 14 | `Por completar` | `Por completar` | `Por completar` con la línea base del mapa |

**Preguntas pospuestas que volverían a entrar.**

| Pendiente | Condición para volver al backlog |
| :--- | :--- |
| Q-04 (LCP móvil menor que 2.5 s) | Cuando exista el seguimiento de la landing page (US-61) y el plan de 8.2.8 añada un evento de navegación más allá del hero |
| R-04 (control del entorno de la habitación) | Cuando exista un control o un prototipo utilizable por huéspedes, y no solo el emulador `IoTEmulator` |
| R-05 (check-in digital reduce 40 % el tiempo) | Cuando el check-in digital vuelva al backlog y se mida el tiempo actual de check-in |

---

<div style="page-break-after: always;"></div>

## 8.5. Continuous Learning

### 8.5.1. Shareback Session Artifacts: Learning Workflow

El aprendizaje se comparte en una sesión de *shareback* al cerrar cada experimento. Cada resultado se convierte en un aprendizaje, una decisión y la siguiente pregunta; los dos escenarios se redactan antes de medir y no son resultados observados.

| Experimento | Escenario | Resultado | Aprendizaje | Decisión | Siguiente pregunta |
| :-: | :--- | :--- | :--- | :--- | :--- |
| E-01 | Si se confirma | El formulario corto alcanza la meta sin deteriorar M-07 más de lo tolerado | La cantidad de campos obligatorios frenaba el envío | Adoptar el formulario corto | ¿Las solicitudes cortas avanzan igual en el seguimiento comercial? |
| E-01 | Si no | No hay mejora suficiente o las solicitudes pierden calidad | La fricción principal no está en los campos, o no compensa el dato perdido | Mantener el formulario actual | ¿Cuántos visitantes llegan a `#demo` (M-02) y qué los detiene? |
| E-02 | Si se confirma | El resumen alcanza la meta sin superar el límite de M-08 | Ver las noches y el total reduce la duda antes de confirmar | Adoptar el resumen y evaluarlo para móvil | ¿El resumen también mejora la reserva móvil? |
| E-02 | Si no | No hay mejora suficiente o sube la cancelación sin pago | El abandono ocurre en otro paso o por otra causa | Mantener el flujo actual | ¿En qué paso abandonan (Q-06)? ¿Falta indicar la habitación elegida (6.3.3, problema 3)? |
| E-03 | Si se confirma | El ahorro es de al menos 15 s y M-06 no supera el límite | Filtrar y actuar desde el mapa acelera la operación | Adoptar los filtros y el cambio rápido | ¿El ahorro se mantiene durante un turno real? |
| E-03 | Si no | El ahorro es menor o aumentan los rechazos | La demora está en otra parte o el cambio rápido induce errores | Mantener el mapa actual o conservar solo la parte que ayudó | ¿Qué paso de la tarea consume más tiempo (Q-07)? |

```mermaid
flowchart LR
    Q[Pregunta priorizada] --> D[Diseño del experimento]
    D --> E[Ejecución en producción o en sesión]
    E --> R[Resultado]
    R --> A[Aprendizaje compartido]
    A --> C{Decisión: adoptar, descartar o iterar}
    C --> N[Siguiente pregunta]
    N --> B[Re-puntuar el Question Backlog]
    B --> Q
```

**Acta de la sesión de *shareback*.**

| Campo | E-01 | E-02 | E-03 |
| :--- | :--- | :--- | :--- |
| Fecha | `Por completar` | `Por completar` | `Por completar` |
| Asistentes | `Por completar` | `Por completar` | `Por completar` |
| Evidencia presentada (reporte, capturas, video) | `Por completar` | `Por completar` | `Por completar` |
| Resultado | `Por completar` | `Por completar` | `Por completar` |
| Aprendizaje | `Por completar` | `Por completar` | `Por completar` |
| Decisión y responsable | `Por completar` | `Por completar` | `Por completar` |
| Siguiente pregunta | `Por completar` | `Por completar` | `Por completar` |

---

<div style="page-break-after: always;"></div>

## 8.6. To-Be Software Platform Pre-launch

### 8.6.1. About-the-Product Intro Video

El video *About-the-Product* presenta SmartStay a quienes visitan la landing page y a quienes usarán las aplicaciones. La versión existente (5.3) muestra una demostración funcional del producto: inicio de sesión, panel del administrador y gestión de habitaciones y reservas. No incluye las variantes To-Be, que todavía no están implementadas.

| Campo | Contenido |
| :--- | :--- |
| Captura del video | `Por completar` |
| URL en OneDrive | `Por completar` |
| URL en YouTube | https://youtu.be/34tPgoDW-wY |
| Duración | 07:18 |
| Testimonio positivo de una persona entrevistada | `Por completar` |

> **Pendiente:** el Anexo C del enunciado pide un video de 1 a 3 minutos, con al menos una opinión por segmento objetivo. La versión publicada dura 07:18, por lo que debe editarse antes del lanzamiento.

### 8.6.2. Resumen usando Gees FrameWork

> **Por completar:** confirmar con el docente qué marco corresponde a «Gees». El enunciado solo nombra la sección y no define el marco.

---

<div style="page-break-after: always;"></div>

## Matriz de Evaluación Ética y de Impacto

La matriz evalúa SmartStay y sus experimentos. La magnitud (alta, media o baja) es una valoración cualitativa a partir de lo documentado en el informe; no es una medición. Los signos (+) y (−) distinguen impactos positivos de riesgos.

| Dimensión | Identificación de Riesgos e Impactos (+ y −) | Evaluación del Impacto (a quién afecta y magnitud) | Estrategias de Mitigación y Acciones de Diseño |
| :--- | :--- | :--- | :--- |
| Salud pública y seguridad | (+) El personal usa un segundo factor de autenticación y la cuenta se bloquea 15 minutos tras 5 intentos fallidos (US-02).<br>(−) Un acceso indebido o un estado de habitación erróneo puede exponer datos o asignar una habitación que no está lista.<br>(−) El análisis estático dejó pendiente retirar una contraseña de respaldo en `AppDbContextFactory` (6.2.1). | Huéspedes, personal y hoteles. Magnitud alta. | Mantener el doble factor y el bloqueo; conservar las reglas de transición de estado en el cambio rápido (US-65) y vigilar M-06; retirar la contraseña de respaldo. |
| Inclusión y accesibilidad | (+) La landing page obtiene 97 en accesibilidad en Lighthouse (09/11/2026).<br>(−) El login web obtiene 88: contraste insuficiente, atributos `aria-*` que no coinciden con sus roles y falta del elemento `main` (7.4.2 y 6.3.3). | Personas con baja visión o que usan tecnologías de apoyo, en ambos segmentos. Magnitud media: afecta la puerta de entrada a la aplicación. | Corregir el contraste a 4.5:1, los roles ARIA y el elemento `main`; exigir al menos 90 (umbral propuesto en 7.4.1); revisar la accesibilidad de cada variante antes de activarla. |
| Impacto social y cultural | (+) Reservar sin ayuda puede reducir esperas: el 75 % de los 4 huéspedes entrevistados señaló las esperas en recepción como principal frustración (Capítulo II).<br>(−) Experimentar con personas reales sin informarlas puede dañar la confianza.<br>(−) Medir tiempos por tarea puede percibirse como vigilancia del personal. | Huéspedes y personal. Magnitud media. | Ninguna variante oculta precios, condiciones ni advertencias, y ninguna persona entra en dos experimentos sobre el mismo tema (8.2.6); informar la medición en los términos y condiciones; medir E-03 en sesiones con consentimiento para evaluar la interfaz y no a las personas. |
| Impacto económico | (+) Una mayor conversión de demostraciones y reservas, y una operación más ágil, beneficiarían a hoteles pequeños.<br>(−) Un falso positivo haría adoptar un cambio que no mejora, y un falso negativo, descartar una mejora útil (8.2.5).<br>(−) Un cobro o un reembolso incorrecto afecta al huésped y al hotel. | Hoteles, huéspedes y el equipo. Magnitud alta para los pagos y media para las decisiones de producto. | α = 0.05, potencia de 80 % y sin detener antes de alcanzar la muestra (8.2.5); métricas de control M-06, M-07 y M-08; pruebas automatizadas de reservas y pagos (6.1). |
| Impacto ambiental (antrópico) | (+) El plan gratuito de Render suspende la API cuando no se usa.<br>(−) `scheduler.yml` la despierta cada hora y cada arranque en frío consume cómputo y tarda unos 26 s (7.4).<br>(−) El LCP móvil de 4.7 s (landing) y 4.4 s (login) y los recursos sin uso implican transferir y procesar más de lo necesario. | Entorno y personas con equipos o datos móviles limitados. Magnitud baja por la escala actual; el consumo energético no se ha medido. | Reducir imágenes, JavaScript y CSS sin uso (R-10, Q-04); revisar la frecuencia de las tareas programadas; registrar solo los eventos necesarios y borrarlos tras el análisis (8.2.8). |
| Enfoque global | (+) Un servicio web y móvil, con textos en español e inglés en la web, puede atender a viajeros de distintos países.<br>(−) La landing page, la aplicación web y la API se alojan en proveedores extranjeros (Vercel y Render, con la API en la región de Oregon), lo que implica tratar datos fuera del Perú.<br>(−) Otros países aplican reglas de privacidad distintas. | Huéspedes nacionales y extranjeros. Magnitud media. | Cumplir la Ley N.º 29733 con datos mínimos y eventos anónimos, sin datos personales en la landing page; declarar proveedores y ubicación en los términos y condiciones; revisar la normativa antes de operar en otro país. |
| Revelación de peligros y responsabilidad | (+) La auditoría de dependencias del CI detectó paquetes vulnerables en el backend, que se corrigieron (`f875916` y `abbd1c8`, este último tras bloquear el *pull request* #14).<br>(−) `npm audit` encontró vulnerabilidades altas en el frontend y la landing page el 09/11/2026 y la corrección no estaba integrada (6.2.1).<br>(−) Los términos y condiciones están redactados, pero pendientes de revisión y publicación (5.2.4). | Hoteles y huéspedes. Magnitud alta. | Integrar `npm audit fix` y automatizar la auditoría en los repositorios web; publicar los términos antes de experimentar; comunicar las limitaciones conocidas y no presentar supuestos como resultados, en línea con los códigos de ética de ACM/IEEE-CS y del CIP. |
