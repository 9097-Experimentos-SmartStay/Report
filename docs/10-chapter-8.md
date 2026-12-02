# Capítulo VIII: Experiment-Driven Development

Este capítulo aplica al producto SmartStay el enfoque de desarrollo guiado por experimentos. En lugar de afirmar que una versión es mejor a partir de opiniones, el equipo formula preguntas sobre sus propias creencias, diseña experimentos acotados que puedan responderlas con datos y usa el pipeline descrito en el Capítulo VII para llevar cada versión a un entorno medible. La lógica del capítulo es: **primero se pregunta, después se diseña, luego se experimenta y al final se aprende**.

Para la entrega TB2, el capítulo recorre además el resto del ciclo: la experimentación (8.3), el análisis de resultados (8.4), el aprendizaje continuo (8.5), el pre-lanzamiento (8.6) y la evaluación ética y de impacto.

> **Enfoque de los experimentos.** SmartStay no se construyó desde cero en este ciclo. El equipo partió de una plataforma existente, la **versión As-Is (A)**, y durante el ciclo la reconstruyó y mejoró hasta la **versión To-Be (B)**, que es la que hoy está desplegada. Cada experimento compara una mejora concreta de B contra su equivalente en A: la condición de control es la versión original y la condición experimental es la versión mejorada. Así, las dos condiciones existen, se pueden ejecutar y se pueden medir.

| Producto | Versión As-Is (A, control) | Versión To-Be (B, experimental) |
| :--- | :--- | :--- |
| Landing page | Repositorio `Edgerunners-Aplicaciones-Web/landing-page` (HTML con Tailwind cargado desde CDN), publicado en `https://edgerunners-aplicaciones-web.github.io/landing-page/` | Repositorio `9097-Experimentos-SmartStay/landing-page` (Vite), publicado en `https://smartstay-movildev-landing.vercel.app` |
| Aplicación web | Repositorio `Edgerunners-Aplicaciones-Web/frontend-smartstay` (Vue 3) | Repositorio `9097-Experimentos-SmartStay/frontend` (Vue 3, reescrito en el ciclo), publicado en `https://smartstay-movildev-web.vercel.app` |
| API RESTful | Repositorio `Edgerunners-Aplicaciones-Web/Smart-Backend` (.NET) | Repositorio `9097-Experimentos-SmartStay/backend` (.NET, reescrito en el ciclo) |
| Aplicación móvil | Repositorio `Movil-dev-Aplicaciones-Moviles/smartstay-application-mobile-flutter` | Repositorio `9097-Experimentos-SmartStay/mobile` (continuación del anterior) |

## 8.1. Experiment Planning

### 8.1.1. As-Is Summary

El punto de partida es la versión As-Is (A) que el equipo recibió, comparada con lo que el equipo comprobó en el código de ambos repositorios.

**Qué existía en la versión A.**

| Producto | Estado en A | Qué cambió en B |
| :--- | :--- | :--- |
| Landing page | Una sola página HTML que carga Tailwind desde `cdn.tailwindcss.com` (compila los estilos en el navegador) y la librería completa de íconos desde `unpkg.com/lucide@latest`. El formulario de contacto tiene siete campos y su botón redirige a la página de registro con `window.location.href`, **por lo que los datos del formulario no se envían a ningún sistema**. | Build optimizado con Vite, imágenes en WebP, landing segmentada por perfil y formulario de demostración que envía la solicitud a `POST /api/v1/demo-requests`, donde queda registrada. |
| Reserva del huésped | Pantalla `GuestCreateBooking` que muestra el identificador de la habitación y pide la llegada y la salida en campos de fecha y hora escritos a mano. **No muestra las noches, el precio por noche ni el total antes de confirmar.** | El huésped busca habitaciones libres por fechas, ve el total por estadía en cada resultado y confirma en un diálogo de resumen con hotel, habitación, fechas, precio × noches y total (`GuestSearchRooms`). |
| Estados de habitación (staff) | Una tabla de habitaciones (`StaffRooms`). Para cambiar un estado, el staff abre la pantalla de edición de la habitación, cambia el estado en una lista desplegable y guarda (`StaffEditRoom`). No hay vista de conjunto por estado. | Mapa de habitaciones con colores por estado, tiempo en el estado actual, filtro por estado y cambio de estado desde el propio mapa, limitado a las transiciones que permite la API (`StaffRoomMap`). |

**Qué sabemos de los usuarios (Capítulo II).**

| Segmento | Muestra | Hallazgo relevante para los experimentos |
| :--- | :---: | :--- |
| Administradores de hoteles boutique y pequeños | 3 | Hoteles de 12 a 19 habitaciones y equipos de 4 a 6 personas; el 66.7 % usa un sistema propio y el 33.3 % Excel y WhatsApp; el 100 % se muestra motivado a adoptar una herramienta y a pagar una suscripción si el costo se justifica. |
| Huéspedes de hoteles boutique | 4 | Edad promedio de 28 años; el 75 % señala las esperas largas en recepción como principal frustración. |

La muestra es pequeña: sirve para formular preguntas, no para afirmar lo que ocurre en toda la población.

**Qué no existe.** Ninguna de las dos versiones tiene mediciones comparativas: no se sabe cuánto más rápido carga B, ni cuánto tiempo ahorra al huésped o al staff. Afirmar que B es mejor sin medirlo sería una opinión. Esta carencia es la que el plan de este capítulo busca cerrar.

### 8.1.2. Raw Material: Assumptions, Knowledge Gaps, Ideas, Claims

El material bruto reúne lo que el equipo cree, ignora, propone o ha escuchado. El criterio es no probar la idea en sí, sino la premisa que la sostiene.

| Id | Tipo | Enunciado | Fuente |
| :-: | :--- | :--- | :--- |
| R-01 | Claim | «La nueva landing page es más rápida que la anterior.» | Afirmación del equipo tras migrar a Vite; nunca se midió contra la versión A |
| R-02 | Assumption | Una landing page que carga más rápido en celular retiene a más administradores de hotel, que suelen revisarla desde el teléfono. | Entrevistas a administradores (Capítulo II) y criterios de Core Web Vitals |
| R-03 | Knowledge Gap | No sabemos cuántas solicitudes de contacto se perdieron con el formulario de la versión A. | El botón de A redirige sin enviar los datos |
| R-04 | Assumption | Un huésped reserva más rápido si busca por fechas y ve el total, que si escribe las fechas a mano sin conocer el precio final. | Lean UX Assumption 3 y entrevistas a huéspedes |
| R-05 | Claim | «Las esperas en recepción son la principal frustración del huésped.» | El 75 % de los huéspedes entrevistados |
| R-06 | Assumption | El personal actualiza el estado de una habitación más rápido desde un mapa con filtros que desde una tabla y una pantalla de edición. | Lean UX Assumption 2 e Hypothesis H2 (mejora de 15 % en productividad) |
| R-07 | Idea | Mostrar el total de la estadía antes de confirmar para evitar reservas con fechas o precios equivocados. | Equipo, a partir de la revisión de la pantalla de reserva de A |
| R-08 | Idea | Filtrar el mapa por estado para encontrar en un clic las habitaciones en limpieza o mantenimiento. | Equipo, a partir del mapa de habitaciones (US-06) |
| R-09 | Knowledge Gap | No sabemos cuánto tarda un huésped en completar una reserva en cada versión. | Sin mediciones |
| R-10 | Knowledge Gap | No sabemos cuánto tarda el staff en ubicar una habitación y cambiar su estado en cada versión. | Sin mediciones; las entrevistas fueron cualitativas |
| R-11 | Assumption | Al huésped le importa más controlar el entorno de la habitación que otras funciones. | Lean UX Assumption 1 e Hypothesis H1 |

La suposición R-11 no se puede probar con el producto actual, porque el control del entorno solo existe como un emulador (`IoTEmulator`) en la API. Se registra como pendiente para un ciclo posterior.

### 8.1.3. Experiment-Ready Questions

Una pregunta lista para experimentar puede basarse en una creencia (*belief-led*) o ser exploratoria cuando todavía no hay creencia previa.

**Preguntas impulsadas por creencias.**

| Id | Pregunta | Creencia que prueba | Tipo |
| :-: | :--- | :--- | :--- |
| Q-01 | ¿La landing page de la versión B carga más rápido en celular que la de la versión A? | R-01, R-02 | Belief-led |
| Q-02 | ¿El flujo de reserva de la versión B permite al huésped completar una reserva en menos tiempo que el de la versión A? | R-04, R-07 | Belief-led |
| Q-03 | ¿El mapa de habitaciones de la versión B permite al staff ubicar una habitación y cambiar su estado en menos tiempo que la tabla de la versión A? | R-06, R-08 | Belief-led |

**Preguntas exploratorias.**

| Id | Pregunta | Brecha que atiende |
| :-: | :--- | :--- |
| Q-04 | ¿Llegan al equipo comercial las solicitudes enviadas desde el formulario de cada versión? | R-03 |
| Q-05 | ¿En qué paso de la reserva pierde más tiempo el huésped? | R-09 |
| Q-06 | ¿Qué parte de la tarea de cambiar un estado consume más tiempo al staff? | R-10 |

**Las cinco W y una H.** Para descubrir premisas ocultas detrás de Q-01 se aplicó la técnica con la pregunta «¿por qué un administrador abandona la landing page?».

| Pregunta | Resultado |
| :--- | :--- |
| ¿Quién? | Un administrador o gerente de un hotel boutique que llega desde una búsqueda o un enlace |
| ¿Qué hace? | Abre la landing page y espera a ver la propuesta de valor |
| ¿Dónde? | Principalmente desde el celular, con una conexión móvil |
| ¿Cuándo? | Entre otras tareas del hotel, con poco tiempo disponible |
| ¿Por qué? | Premisa oculta: si el contenido principal tarda en aparecer, el visitante abandona antes de conocer el producto |
| ¿Cómo? | Se mide con el tiempo hasta que aparece el contenido principal (LCP) en condiciones móviles |

La técnica generó la pregunta exploratoria Q-04: una landing más rápida no sirve si el formulario no entrega la solicitud.

### 8.1.4. Question Backlog

El Question Backlog ordena las preguntas por el valor de la respuesta, no por el costo de una solución. Cada pregunta lleva su **por qué**, que justifica el esfuerzo del experimento, y cuatro puntajes de 1 a 5:

- **Confianza (C):** cuánto cree el equipo que ya conoce la respuesta. Un valor alto resta prioridad.
- **Riesgo (R):** qué tan grave es equivocarse si la creencia es falsa.
- **Impacto (I):** cuánto cambia el negocio o el producto con la respuesta.
- **Interés (N):** cuánto le importa al equipo conocerla.

**Prioridad = (6 − C) + R + I + N.** En caso de empate prevalece la pregunta con mayor riesgo.

| Orden | Id | Por qué | C | R | I | N | Prioridad |
| :-: | :-: | :--- | :-: | :-: | :-: | :-: | :-: |
| 1 | Q-03 | La productividad del staff es la promesa central frente a los hoteles | 2 | 5 | 5 | 5 | 19 |
| 2 | Q-02 | La reserva es la función central del huésped | 2 | 4 | 5 | 5 | 18 |
| 3 | Q-01 | La landing page es la puerta de entrada comercial y se visita desde el celular | 3 | 4 | 4 | 5 | 16 |
| 4 | Q-04 | Un formulario que no entrega solicitudes anula cualquier mejora de la landing | 4 | 5 | 4 | 3 | 16 |
| 5 | Q-05 | Explica dónde está el ahorro de tiempo de la reserva | 1 | 2 | 3 | 4 | 14 |
| 6 | Q-06 | Explica dónde está el ahorro de tiempo del staff | 1 | 2 | 3 | 4 | 14 |

El empate en 16 se resolvió por riesgo a favor de Q-04, pero Q-01 se mantiene antes porque Q-04 se responde con una verificación funcional, sin experimento. El empate en 14 no se resuelve por riesgo; Q-05 va primero porque se observa en las mismas sesiones de E-02, que se ejecutan antes.

**Backlog amplio y profundo.** El backlog *broad* contiene las seis preguntas, para ver el panorama. El backlog *deep* se limita a las tres preguntas que comparan una mejora medible entre A y B: Q-01, Q-02 y Q-03. Q-04 se responde con una verificación funcional de ambos formularios, y Q-05 y Q-06 se observan dentro de las sesiones de E-02 y E-03, sin experimentos propios.

### 8.1.5. Experiment Cards

Cada tarjeta resume el experimento antes de ejecutarlo. El **frente** contiene la pregunta, el por qué, la hipótesis y el Simplest Useful Thing. El **reverso** contiene las medidas, las condiciones y la escala, que se justifican en 8.2. En todas las tarjetas, la hipótesis indica **cuánto** debe mejorar la versión B **frente a la versión A**.

#### Experiment Card E-01: Tiempo de carga móvil de la landing page

| **Frente** | |
| :--- | :--- |
| Pregunta | Q-01: ¿la landing page de la versión B carga más rápido en celular que la de la versión A? |
| Por qué | El administrador conoce SmartStay desde el celular y con poco tiempo. Si el contenido principal tarda en aparecer, abandona antes de ver la propuesta de valor. La versión A compila sus estilos en el navegador y descarga la librería completa de íconos. |
| Hipótesis | Creemos que la landing page reconstruida con Vite (B) muestra su contenido principal más rápido que la landing original (A). Sabremos que es cierto si el **LCP móvil de B es al menos 30 % menor que el de A**. |
| Qué (Simplest Useful Thing) | Medir ambas versiones con Lighthouse en modo móvil, con la misma máquina y la misma limitación de red y CPU, alternando A y B en cada ejecución. |

| **Reverso** | |
| :--- | :--- |
| Medidas | M-01 LCP móvil (principal); M-02 Tiempo total de bloqueo, TBT (secundaria); M-03 Desplazamiento acumulado del diseño, CLS (de control) |
| Condiciones | Control: landing de la versión A. Experimental: landing de la versión B. Ejecuciones alternadas A, B, A, B… |
| Escala | 15 ejecuciones por versión (30 en total), nivel de significancia 5 %, potencia 80 %, MDE de 30 % del LCP de A |

#### Experiment Card E-02: Tiempo para completar una reserva

| **Frente** | |
| :--- | :--- |
| Pregunta | Q-02: ¿el flujo de reserva de la versión B permite al huésped completar una reserva en menos tiempo que el de la versión A? |
| Por qué | La reserva es la función central del huésped. En A escribe las fechas a mano y confirma sin ver el total; en B busca por fechas, ve el total y confirma sobre un resumen. Un huésped que duda o se equivoca termina pidiendo ayuda a recepción. |
| Hipótesis | Creemos que la búsqueda por fechas con resumen del total (B) permite reservar más rápido que la pantalla de reserva original (A). Sabremos que es cierto si el **tiempo medio para completar una reserva en B es al menos 30 % menor que en A**, sin más reservas con datos equivocados que en A. |
| Qué (Simplest Useful Thing) | Una prueba de usabilidad moderada en la que cada participante hace la misma reserva en las dos versiones, con un cronómetro y la grabación de la pantalla. |

| **Reverso** | |
| :--- | :--- |
| Medidas | M-04 Tiempo para completar una reserva (principal); M-05 Huéspedes que conocen el total antes de confirmar (secundaria); M-06 Reservas con datos equivocados (de control) |
| Condiciones | Control: flujo de reserva de A. Experimental: flujo de reserva de B. Diseño cruzado: cada participante usa ambas versiones, en orden alterno |
| Escala | 10 participantes con las dos versiones, nivel de significancia 5 %, potencia 80 %, MDE de 30 % sobre un tiempo supuesto de 120 s en A |

#### Experiment Card E-03: Tiempo para cambiar el estado de una habitación

| **Frente** | |
| :--- | :--- |
| Pregunta | Q-03: ¿el mapa de habitaciones de la versión B permite al staff ubicar una habitación y cambiar su estado en menos tiempo que la tabla de la versión A? |
| Por qué | La promesa central frente a los hoteles es la visibilidad en tiempo real y la productividad del personal (Hypothesis H2). En A, cada cambio de estado exige buscar la habitación en una tabla, abrir otra pantalla, elegir el estado y guardar. |
| Hipótesis | Creemos que el mapa con filtro por estado y cambio rápido (B) permite actualizar habitaciones más rápido que la tabla con pantalla de edición (A). Sabremos que es cierto si el **tiempo medio para ubicar una habitación y cambiar su estado en B es al menos 40 % menor que en A**, sin más errores de transición que en A. |
| Qué (Simplest Useful Thing) | Una prueba de usabilidad moderada con cuatro tareas de cambio de estado por versión, cronometradas, sobre un hotel de prueba con los mismos datos en A y en B. |

| **Reverso** | |
| :--- | :--- |
| Medidas | M-07 Tiempo para ubicar y actualizar una habitación (principal); M-08 Clics por tarea (secundaria); M-09 Cambios de estado equivocados o rechazados (de control) |
| Condiciones | Control: tabla y pantalla de edición de A. Experimental: mapa con filtro y cambio rápido de B. Diseño cruzado: cada participante usa ambas versiones, en orden alterno |
| Escala | 10 participantes con las dos versiones (cuatro tareas cada una), nivel de significancia 5 %, potencia 80 %, MDE de 40 % sobre un tiempo supuesto de 40 s en A |

---

<div style="page-break-after: always;"></div>

## 8.2. Experiment Design

### 8.2.1. Hypotheses

Cada hipótesis de trabajo (H1) se empareja con su hipótesis nula (H0), que afirma que la versión B no mejora a la versión A o que cualquier diferencia se debe al azar. Las hipótesis son falsificables, comprobables y especifican su medida y su meta. El objetivo es **probarlas**, y no demostrar que son verdaderas.

| Experimento | Hipótesis nula (H0) | Hipótesis de trabajo (H1) | Meta para dar por cumplida la mejora |
| :--- | :--- | :--- | :--- |
| E-01 | El LCP móvil de B no es menor que el de A: μ<sub>B</sub> ≥ μ<sub>A</sub>. | El LCP móvil de B es menor que el de A: μ<sub>B</sub> < μ<sub>A</sub>. | (μ<sub>A</sub> − μ<sub>B</sub>) ÷ μ<sub>A</sub> ≥ 30 % |
| E-02 | El tiempo medio para reservar en B no es menor que en A: μ<sub>B</sub> ≥ μ<sub>A</sub>. | El tiempo medio para reservar en B es menor: μ<sub>B</sub> < μ<sub>A</sub>. | (μ<sub>A</sub> − μ<sub>B</sub>) ÷ μ<sub>A</sub> ≥ 30 % |
| E-03 | El tiempo medio para actualizar una habitación en B no es menor que en A: μ<sub>B</sub> ≥ μ<sub>A</sub>. | El tiempo medio en B es menor: μ<sub>B</sub> < μ<sub>A</sub>. | (μ<sub>A</sub> − μ<sub>B</sub>) ÷ μ<sub>A</sub> ≥ 40 % |

Las hipótesis tienen dirección (B mejora a A), por lo que las pruebas son **a una cola** con α = 0.05. Se rechaza H0 cuando el valor p es menor que 0.05, y la mejora se da por cumplida cuando, además, la reducción observada alcanza la meta. Para E-01 se usa la prueba t de Welch para dos muestras independientes, y para E-02 y E-03 la prueba t para muestras pareadas, porque cada participante usa ambas versiones. Si los datos no son aproximadamente normales, se usan sus equivalentes no paramétricos: Mann-Whitney U y Wilcoxon de rangos con signo.

### 8.2.2. Domain Business Metrics

Todas las Experiment Cards solo pueden citar las métricas de esta sección. Cada una tiene su fórmula, su técnica de recolección y su meta.

| Id | Métrica | Fórmula | Técnica de recolección | Meta |
| :-: | :--- | :--- | :--- | :--- |
| M-01 | LCP móvil de la landing page | Media del Largest Contentful Paint de las ejecuciones de una versión | Lighthouse 12 en modo móvil (limitación simulada de red y CPU), informe JSON por ejecución | B al menos 30 % menor que A |
| M-02 | Tiempo total de bloqueo (TBT) | Media del Total Blocking Time de las ejecuciones de una versión | Mismo informe de Lighthouse | B menor que A |
| M-03 | Desplazamiento acumulado del diseño (CLS) | Media del Cumulative Layout Shift | Mismo informe de Lighthouse | B ≤ 0.1 |
| M-04 | Tiempo para completar una reserva | Media por versión de (instante en que se confirma la reserva − instante en que el participante empieza la tarea) | Cronómetro del moderador y grabación de pantalla | B al menos 30 % menor que A |
| M-05 | Huéspedes que conocen el total antes de confirmar | Participantes que dicen el total correcto antes de confirmar ÷ participantes | Pregunta del moderador justo antes de confirmar | B ≥ 90 % |
| M-06 | Reservas con datos equivocados | Reservas con fechas o habitación distintas a las pedidas ÷ reservas completadas | Revisión de la reserva creada contra la consigna | B no mayor que A |
| M-07 | Tiempo para ubicar y actualizar una habitación | Media por versión de (instante en que se confirma el cambio de estado − instante en que se lee la tarea) | Cronómetro del moderador y grabación de pantalla | B al menos 40 % menor que A |
| M-08 | Clics por tarea | Clics desde que se lee la tarea hasta que se confirma el cambio | Grabación de pantalla | B menor que A |
| M-09 | Cambios de estado equivocados o rechazados | Cambios a una habitación o estado distinto al pedido, más cambios rechazados por la API, ÷ cambios intentados | Grabación y respuestas de la API | B ≤ 5 % |
| M-10 | Solicitudes de contacto registradas | Solicitudes que quedan guardadas en un sistema ÷ formularios enviados | Envío de formularios de prueba y revisión del registro en el backend | B = 100 % |

### 8.2.3. Measures

Las medidas son la evidencia que responde la pregunta principal y detecta efectos secundarios. Se eligen solo las necesarias, durante el tiempo justo, para reducir costo y riesgo.

| Experimento | Medida principal | Medida secundaria | Medida de control (*guardrail*) |
| :--- | :--- | :--- | :--- |
| E-01 | M-01 LCP móvil | M-02 TBT | M-03 CLS: se vigila que la carga más rápida no mueva el contenido mientras el visitante lee |
| E-02 | M-04 Tiempo para completar una reserva | M-05 Huéspedes que conocen el total | M-06 Reservas con datos equivocados: se vigila que ir más rápido no produzca reservas incorrectas |
| E-03 | M-07 Tiempo para ubicar y actualizar | M-08 Clics por tarea | M-09 Cambios equivocados o rechazados: se vigila que el cambio rápido no provoque errores operativos |

La pregunta exploratoria Q-04 se responde con M-10, enviando diez formularios de prueba en cada versión.

### 8.2.4. Conditions

| Experimento | Condición de control (A, H0 es cierta) | Condición experimental (B, evidencia a favor de H1) | Asignación |
| :--- | :--- | :--- | :--- |
| E-01 | Landing page original (HTML con Tailwind desde CDN) | Landing page reconstruida con Vite | Ejecuciones alternadas A, B, A, B… en la misma máquina, para repartir por igual cualquier variación del equipo o de la red |
| E-02 | Pantalla de reserva original: fechas escritas a mano, sin total | Búsqueda por fechas con el total por estadía y resumen antes de confirmar | Diseño cruzado: la mitad de los participantes empieza con A y la otra mitad con B; en la segunda versión se piden otras fechas para no repetir la misma reserva |
| E-03 | Tabla de habitaciones y pantalla de edición | Mapa de habitaciones con filtro por estado y cambio rápido | Diseño cruzado: la mitad empieza con A y la otra mitad con B; las cuatro tareas cambian de habitación entre versiones |

**Población.** E-01 no requiere personas: mide el producto. E-02 se aplica a personas que reservan hoteles para sus viajes, del segmento de huéspedes del Capítulo II. E-03 se aplica a personas del segmento de staff y administradores o, cuando no estén disponibles, a participantes que asumen ese rol con una consigna. En ningún caso participan integrantes del equipo.

**Datos de prueba.** Las versiones A y B se ejecutan con un hotel de prueba con las mismas habitaciones, tipos y precios, para que la diferencia medida se deba a la interfaz y no a los datos.

### 8.2.5. Scale Calculations and Decisions

La escala responde a dos preguntas: con qué certeza se quiere decidir y qué tan pequeño es el cambio que vale la pena detectar.

**Parámetros comunes.**

- **Nivel de significancia (α):** 5 %, prueba a una cola, lo que da z<sub>α</sub> = 1.645. Controla el error Tipo I.
- **Potencia estadística (1 − β):** 80 %, lo que da z<sub>β</sub> = 0.84. Controla el error Tipo II.
- **Efecto mínimo detectable (MDE):** la mejora mínima que justifica afirmar que B es mejor que A. Se expresa como porcentaje del valor de A, porque así se comunica la mejora al negocio.

**Fórmulas.**

Para comparar dos medias independientes (E-01):

n = 2 (z<sub>α</sub> + z<sub>β</sub>)² σ² ÷ δ²

Para comparar medias pareadas (E-02 y E-03), donde σ<sub>d</sub> es la desviación estándar de la diferencia entre A y B de cada participante:

n = (z<sub>α</sub> + z<sub>β</sub>)² σ<sub>d</sub>² ÷ δ²

con (z<sub>α</sub> + z<sub>β</sub>)² = (1.645 + 0.84)² = 6.18.

**Resultados.**

| Experimento | Valor supuesto en A | Variabilidad supuesta | MDE (δ) | Tamaño calculado | Decisión |
| :--- | :--- | :--- | :--- | :---: | :---: |
| E-01 | LCP de 6 s | σ = 0.8 s | 30 % = 1.8 s | 2.4 → 3 por versión | 15 por versión |
| E-02 | 120 s por reserva | σ<sub>d</sub> = 45 s | 30 % = 36 s | 9.7 → 10 participantes | 10 participantes |
| E-03 | 40 s por tarea | σ<sub>d</sub> = 20 s | 40 % = 16 s | 9.7 → 10 participantes | 10 participantes |

**Sensibilidad.** Si el equipo quisiera detectar una mejora menor, la muestra crece rápidamente, por lo que el MDE es la decisión de escala más costosa:

| Experimento | MDE alternativo | Tamaño con 80 % de potencia | Tamaño con 90 % de potencia (MDE original) |
| :--- | :--- | :---: | :---: |
| E-01 | 15 % (0.9 s) | 10 por versión | 4 por versión |
| E-02 | 20 % (24 s) | 22 participantes | 14 participantes |
| E-03 | 25 % (10 s) | 25 participantes | 14 participantes |

**Decisiones de escala.**

1. Los valores de A y su variabilidad son **supuestos de partida**. Al terminar cada experimento se recalcula la potencia con la variabilidad observada y se informa en 8.4.
2. En E-01 se ejecutan 15 mediciones por versión, por encima de las 3 calculadas, porque Lighthouse varía entre ejecuciones y una mediana de al menos 5 ejecuciones es la práctica recomendada; el costo de cada ejecución adicional es de segundos.
3. En E-02 y E-03 se usa diseño cruzado porque reduce la muestra: cada participante es su propio control y se elimina la diferencia de habilidad entre personas.
4. El experimento se ejecuta hasta alcanzar la muestra calculada. No se detiene al ver un resultado favorable en el camino, porque mirar los datos antes de tiempo aumenta el error Tipo I.

### 8.2.6. Methods Selection

El método es la técnica; la pregunta es el objeto de investigación. El criterio es elegir **la cosa más simple y útil** que alcance la escala y las condiciones necesarias.

| Experimento | Método elegido | Por qué es suficiente | Alternativa descartada |
| :--- | :--- | :--- | :--- |
| E-01 | Medición de laboratorio con Lighthouse en modo móvil, alternando versiones | Mide la misma página en condiciones idénticas y repetibles, sin depender del tráfico | A/B con visitantes reales: la landing no tiene tráfico suficiente y el LCP de campo depende del dispositivo de cada visitante |
| E-02 | Prueba de usabilidad moderada con diseño cruzado | Diez participantes alcanzan la potencia buscada y el tiempo por tarea se mide con precisión | A/B en producción: la versión A no comparte la base de datos de B y no hay tráfico suficiente de huéspedes |
| E-03 | Prueba de usabilidad moderada con diseño cruzado | Las tareas del staff son cortas, repetibles y se cronometran con precisión | A/B en producción: los hoteles son pocos y las tareas, poco frecuentes |

**Reglas éticas y de integridad.**

- **Un solo experimento por persona y por tema.** E-02 (reserva del huésped) y E-03 (mapa del staff) usan pantallas y participantes distintos. E-01 no involucra personas.
- **No causar daño.** Las pruebas usan un hotel de prueba: ninguna reserva ni cambio de estado afecta a un hotel o a un huésped real.
- **Consentimiento y datos mínimos.** Cada participante firma un consentimiento para la grabación de su pantalla. Las grabaciones se identifican con un código, no con el nombre, y se eliminan al terminar el análisis, en línea con la Ley N.º 29733, de Protección de Datos Personales.
- **Transparencia.** El informe publica los datos crudos de las mediciones y los tiempos por participante, para que cualquiera pueda repetir el análisis.

### 8.2.7. Data Analytics: Goals, KPIs and Metrics Selection

La selección analítica busca economía de rastreo: se mide lo imprescindible para detectar el cambio buscado, y nada más.

| Meta del negocio | KPI | Métrica de 8.2.2 | Experimento | Decisión que habilita |
| :--- | :--- | :--- | :---: | :--- |
| Captar más hoteles interesados | Velocidad de carga móvil de la landing page | M-01, M-02, M-03 | E-01 | Confirmar la migración a Vite como base de la landing |
| No perder solicitudes comerciales | Solicitudes de contacto registradas | M-10 | Q-04 | Confirmar el formulario conectado al backend |
| Facilitar que el huésped reserve sin ayuda | Tiempo para completar una reserva | M-04, M-05, M-06 | E-02 | Mantener la búsqueda por fechas con resumen del total |
| Mejorar la productividad del staff | Tiempo por tarea de gestión de habitaciones | M-07, M-08, M-09 | E-03 | Mantener el mapa con filtro y cambio rápido |

**Métricas que se decidió no medir.** Páginas vistas totales, tiempo en la página y la puntuación global de Lighthouse: no cambian ninguna de las decisiones anteriores. La puntuación global se reporta solo como contexto, porque combina varias métricas con pesos que no responden a la pregunta.

### 8.2.8. Web and Mobile Tracking Plan

El plan de seguimiento define qué se registra, dónde y con qué propiedades. Como los experimentos comparan dos versiones completas en sesiones controladas, la recolección no depende de analítica instalada en producción.

| Dato | Producto | Se registra cuando | Propiedades | Métrica |
| :--- | :--- | :--- | :--- | :-: |
| Informe JSON de Lighthouse | Landing page A y B | Termina cada ejecución | `version`, `run`, `largest-contentful-paint`, `total-blocking-time`, `cumulative-layout-shift` | M-01, M-02, M-03 |
| Registro de la tarea de reserva | Web A y B | El participante empieza la tarea y confirma la reserva | `participant`, `version`, `order`, `start`, `end`, `total_known`, `booking_correct` | M-04, M-05, M-06 |
| Registro de la tarea de estado | Web A y B | El participante lee la tarea y se confirma el cambio de estado | `participant`, `version`, `task`, `start`, `end`, `clicks`, `status_correct` | M-07, M-08, M-09 |
| Historial de cambios de estado | API B | El backend confirma un cambio de estado | `room_id`, `from`, `to`, `changed_at`, `changed_by` | M-09 |
| Solicitud de demostración | API B | El backend responde 201 a `POST /api/v1/demo-requests` | `id`, `created_at` | M-10 |

**Principios del plan.**

- **Variante en todos los registros.** Todo dato incluye `version` (`A` o `B`), para que el análisis separe los grupos.
- **Una fuente de verdad.** Los datos que ya existen en el backend (historial de estados, solicitudes de demostración) se leen del backend y no se duplican.
- **Identificador anónimo.** Los participantes se registran con un código (`P01`, `P02`…), nunca con su nombre.
- **Datos abiertos al análisis.** Las planillas de registro y los informes JSON se publican en el repositorio del informe junto con el análisis de 8.4.

---

<div style="page-break-after: always;"></div>

## 8.3. Experimentation

### 8.3.1. To-Be User Stories

Las historias To-Be describen las mejoras de la versión B que los experimentos ponen a prueba frente a la versión A. Cada historia indica el experimento que la evalúa y su criterio de aceptación incluye la meta de la hipótesis, de modo que la historia solo se da por validada cuando el experimento la confirma. Siguen el formato del Capítulo III y su numeración continúa desde US-60, para no coincidir con las historias existentes (US-01 a US-53).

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
    <td>Fast mobile landing page (E-01)</td>
    <td class="user-story-desc"><strong>As a</strong> hotel administrator browsing on my phone, <strong>I want</strong> the landing page to show its main content quickly <strong>so that</strong> I see the value proposition before I give up.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Main content loads faster than version A</strong><br>
      <strong>Given that</strong> versions A and B are measured with Lighthouse 12 in mobile mode on the same machine, <strong>when</strong> 15 alternating runs per version finish, <strong>then</strong> the mean mobile LCP of B is at least 30 % lower than that of A, with p &lt; 0.05 in a one-tailed Welch t-test.<br>
      <strong>Scenario 2: Content does not move while loading</strong><br>
      <strong>Given that</strong> the landing page loads on a phone, <strong>when</strong> the hero image and the fonts arrive, <strong>then</strong> the mean CLS stays at or below 0.1.<br>
      <strong>Scenario 3: No dependency on other origins for the first view</strong><br>
      <strong>Given that</strong> the landing page is requested, <strong>when</strong> the browser renders the hero, <strong>then</strong> the hero image and the fonts are served by the landing page itself, and the image is sized for the screen.
    </td>
    <td>EP-06</td>
  </tr>

  <tr>
    <td>US-61</td>
    <td>Booking by dates with total summary (E-02)</td>
    <td class="user-story-desc"><strong>As a</strong> guest, <strong>I want</strong> to search free rooms by dates and see the nights and the total before I confirm <strong>so that</strong> I can book on my own, quickly and without mistakes.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Search by dates</strong><br>
      <strong>Given that</strong> I pick a check-in and a check-out date, <strong>when</strong> I search, <strong>then</strong> I only see rooms free for the whole stay, with the price per night and the total.<br>
      <strong>Scenario 2: Summary before confirming</strong><br>
      <strong>Given that</strong> I chose a room, <strong>when</strong> I am about to confirm, <strong>then</strong> I see the dates, the number of nights, the price per night and the total.<br>
      <strong>Scenario 3: Faster than version A</strong><br>
      <strong>Given that</strong> 10 participants make the same kind of booking in A and in B, in alternating order, <strong>when</strong> the times are compared, <strong>then</strong> the mean time in B is at least 30 % lower than in A (p &lt; 0.05, one-tailed paired t-test) and B has no more bookings with wrong data than A.
    </td>
    <td>EP-03</td>
  </tr>

  <tr>
    <td>US-62</td>
    <td>Room map with status filter and quick change (E-03)</td>
    <td class="user-story-desc"><strong>As a</strong> member of the hotel staff, <strong>I want</strong> to filter the room map by status and change a room's status from the map <strong>so that</strong> I update rooms without searching a table and opening another screen.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Filter by status</strong><br>
      <strong>Given that</strong> I am on the room map, <strong>when</strong> I select a status in the legend, <strong>then</strong> only the rooms in that status are shown, and selecting it again or «All» shows every room.<br>
      <strong>Scenario 2: Empty filter</strong><br>
      <strong>Given that</strong> no room is in the selected status, <strong>when</strong> I apply the filter, <strong>then</strong> I see a message that names the status instead of an empty grid.<br>
      <strong>Scenario 3: Quick change</strong><br>
      <strong>Given that</strong> I open a room from the map, <strong>when</strong> I choose an allowed status, <strong>then</strong> the change is saved and the map shows it; a status the backend does not allow is not offered.<br>
      <strong>Scenario 4: Faster than version A</strong><br>
      <strong>Given that</strong> 10 participants perform four status-change tasks in A and in B, in alternating order, <strong>when</strong> the times are compared, <strong>then</strong> the mean time in B is at least 40 % lower than in A (p &lt; 0.05, one-tailed paired t-test) and wrong or rejected changes in B stay at or below 5 %.
    </td>
    <td>EP-02</td>
  </tr>

  <tr>
    <td>US-63</td>
    <td>Demo requests stored by the backend (Q-04)</td>
    <td class="user-story-desc"><strong>As a</strong> member of the sales team, <strong>I want</strong> every demo request sent from the landing page to be stored and e-mailed <strong>so that</strong> no interested hotel is lost.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Request stored</strong><br>
      <strong>Given that</strong> a visitor sends a valid demo request, <strong>when</strong> the API answers, <strong>then</strong> the request is stored and the sales team receives an e-mail.<br>
      <strong>Scenario 2: Verification against version A</strong><br>
      <strong>Given that</strong> ten test requests are sent from each version, <strong>when</strong> the records are checked, <strong>then</strong> B stores 10 of 10 (M-10 = 100 %).
    </td>
    <td>EP-06</td>
  </tr>
</table>

### 8.3.2. To-Be Product Backlog

El backlog To-Be ordena las historias según la prioridad de su pregunta en 8.1.4. Las historias US-61 y US-63 ya estaban implementadas en la versión B al iniciar TB2; en este periodo se completaron US-60 y el filtro de US-62, y se ejecutó la medición de E-01.

| Orden | User Story Id | Título | Descripción | Story Points (1 / 2 / 3 / 5 / 8) | Estado |
| :-: | :-: | :--- | :--- | :-: | :--- |
| 1 | US-62 | Room map with status filter and quick change | Mapa con filtro por estado y cambio rápido; evaluado por E-03 (Q-03, prioridad 19) | 5 | Implementada; sesiones de E-03 pendientes |
| 2 | US-61 | Booking by dates with total summary | Búsqueda por fechas con total y resumen; evaluada por E-02 (Q-02, prioridad 18) | 5 | Implementada; sesiones de E-02 pendientes |
| 3 | US-60 | Fast mobile landing page | Imagen del hero optimizada y fuentes propias; evaluada por E-01 (Q-01, prioridad 16) | 3 | Implementada y medida (8.4.1) |
| 4 | US-63 | Demo requests stored by the backend | Formulario de demostración conectado a la API; verificado con M-10 (Q-04, prioridad 16) | 2 | Implementada y verificada: M-10 = 100 % (8.4.1) |

### 8.3.3. Pipeline-supported, Experiment-Driven To-Be Software Platform Lifecycle

Cada mejora de la versión B es un incremento de software y recorre el mismo pipeline del Capítulo VII. Un experimento solo se ejecuta sobre la versión que está en producción, para que lo medido sea lo que reciben los usuarios.

| Paso | Qué ocurre | Herramienta o workflow (Capítulos VI y VII) |
| :-: | :--- | :--- |
| 1 | Se crea una rama `feature/*` o `perf/*` desde `develop` para la historia | GitFlow (7.2.2) |
| 2 | Se abre un *pull request* hacia `develop`; el backend exige una aprobación y los *checks* en verde | *Ruleset* «Protect main and develop» (6.2.2) |
| 3 | Integración continua: *Lint*, *Dependency audit* y *Build & test* en la API; compilación y pruebas unitarias en la web | GitHub Actions (7.1.2) |
| 4 | Vercel construye una vista previa de la landing page o de la web por cada *pull request* | Vercel *Preview* (7.2.1) |
| 5 | Se libera de `develop` a `main` y se despliega en producción | Vercel y Render (7.3) |
| 6 | Se ejecuta el experimento sobre la versión de producción y se guardan los datos crudos | Lighthouse (E-01); sesiones moderadas (E-02 y E-03) |
| 7 | Se analiza el resultado (8.4), se comparte (8.5) y se re-puntúa el backlog (8.4.2) | Shareback del equipo |

#### 8.3.3.1. To-Be Sprint Backlogs

**URL del tablero:** `Por completar`

| Sprint # | User Story Id | User Story Title | Task Id | Task Title | Description | Estimation (Hours) | Assigned To | Status |
| :-: | :-: | :--- | :-: | :--- | :--- | :-: | :--- | :-: |
| 4 | US-60 | Fast mobile landing page | T-60.1 | Medir la línea base | Medir A y B con Lighthouse móvil, 15 ejecuciones alternadas por versión | 2 | Sulca Sanchez, Piero Angel | Done |
| 4 | US-60 | Fast mobile landing page | T-60.2 | Optimizar la imagen del hero | Servir la foto del hero desde la landing en WebP, en cuatro tamaños (640 a 1600 px), como `<img>` con `srcset` y `fetchpriority="high"` | 3 | Sulca Sanchez, Piero Angel | Done |
| 4 | US-60 | Fast mobile landing page | T-60.3 | Alojar las fuentes | Servir Montserrat y Open Sans desde la landing (subconjunto latino, WOFF2) con `preload`, sin la hoja de estilos bloqueante de Google Fonts | 2 | Sulca Sanchez, Piero Angel | Done |
| 4 | US-60 | Fast mobile landing page | T-60.4 | Volver a medir | Repetir las 15 ejecuciones alternadas con el mismo script y analizar | 2 | Sulca Sanchez, Piero Angel | Done |
| 4 | US-62 | Room map with status filter and quick change | T-62.1 | Filtrar el mapa por estado | Convertir la leyenda en filtros con conteo, opción «Todas» y mensaje cuando no hay habitaciones en ese estado | 4 | Sulca Sanchez, Piero Angel | Done |
| 4 | US-62 | Room map with status filter and quick change | T-62.2 | Probar el filtro | Pruebas unitarias de `RoomMap.roomsWithStatus` | 1 | Sulca Sanchez, Piero Angel | Done |
| 4 | US-62 | Room map with status filter and quick change | T-62.3 | Sesiones de E-03 | Diez sesiones cruzadas con cuatro tareas por versión | 10 | `Por completar` | To-do |
| 4 | US-61 | Booking by dates with total summary | T-61.1 | Sesiones de E-02 | Diez sesiones cruzadas con una reserva por versión | 10 | `Por completar` | To-do |
| 4 | US-63 | Demo requests stored by the backend | T-63.1 | Verificar M-10 | Enviar diez solicitudes de prueba en cada versión y revisar el registro | 1 | Sulca Sanchez, Piero Angel | Done |

#### 8.3.3.2. Implemented To-Be Landing Page Evidence

La landing page aloja E-01 (US-60) y la verificación de Q-04 (US-63).

| Repository | Branch | Commit Id | Commit Message | Committed on |
| :--- | :--- | :-: | :--- | :-: |
| `landing-page` | `perf/landing-lcp`, `develop`, `main` | `2a45973` | perf: serve the hero image and fonts from the landing to cut mobile LCP | 01/12/2026 |
| `landing-page` | `main` | `a0df51b` | build: migrate the landing to Vite and a compiled Tailwind CSS build | 18/09/2026 |
| `landing-page` | `main` | `f2a1657` | feat(us-27): add demo request form with validation, api submit and cal.com scheduling | 18/09/2026 |

Métricas de Lighthouse en modo móvil de la ejecución mediana de cada versión (ronda 2 de E-01). Los informes completos están en `assets/chapter-8/e-01/lighthouse-report-A.html` y `lighthouse-report-B.html`.

![Lighthouse móvil, versión A (LCP 4.8 s)](../assets/chapter-8/e-01/lighthouse-metrics-A.png)

![Lighthouse móvil, versión B (LCP 2.3 s)](../assets/chapter-8/e-01/lighthouse-metrics-B.png)

#### 8.3.3.3. Implemented To-Be Frontend-Web Application Evidence

La aplicación web aloja E-02 (US-61) y E-03 (US-62).

| Repository | Branch | Commit Id | Commit Message | Committed on |
| :--- | :--- | :-: | :--- | :-: |
| `frontend` | `develop`, `main` | `141b370` | feat(accommodations): filter the room map by status | 01/12/2026 |
| `frontend` | `develop`, `main` | `fb13fb7` | fix(iam): bring the login to full accessibility and SEO scores | 01/12/2026 |
| `frontend` | `develop`, `main` | `921da78` | fix(guest): address the heuristic findings and reach full Lighthouse scores in the guest portal | 01/12/2026 |
| `frontend` | `develop`, `main` | `2159f7a` | feat(guest): show a reference photo for each room type | 01/12/2026 |
| `frontend` | `develop`, `main` | `87ec51f` | fix(ui): make forms full width and stop stretching photos | 01/12/2026 |
| `frontend` | `develop`, `main` | `8dfea66` | fix(ui): lay out input groups with their addon inline | 01/12/2026 |
| `frontend` | `develop` | `dab92d7` | feat(accommodations): room map with status colors, quick status changes and history | 18/09/2026 |
| `frontend` | `develop` | `f6af423` | feat(bookings): let guests search free rooms, book them and follow payment and cancellation | 18/09/2026 |

Mapa de habitaciones de la versión B con el filtro «Limpieza» aplicado: la leyenda muestra el conteo por estado y el mapa deja solo la habitación 202. Captura del 01/12/2026 en el entorno de prueba local, con los datos de demostración del backend y una cuenta de recepción.

![Mapa de habitaciones filtrado por «Limpieza»](../assets/chapter-8/e-03/room-map-cleaning-filter.png)

#### 8.3.3.4. Implemented To-Be Native-Mobile Application Evidence

Los experimentos de TB2 se ejecutan en la landing page y en la aplicación web. La aplicación móvil no tiene una mejora en evaluación en este periodo; su último cambio relacionado es la corrección del flujo de reserva del huésped.

| Repository | Branch | Commit Id | Commit Message | Committed on |
| :--- | :--- | :-: | :--- | :-: |
| `mobile` | `main` | `cda9496` | feat: add MFA sign-in, staff reception app and fix guest booking flow | 06/10/2026 |

El APK de esta versión se publicó como *release* `v1.0.0` del repositorio `mobile` (compilado desde `ff6ab68`), y el botón «Descargar la app» de la landing page lo descarga: https://github.com/9097-Experimentos-SmartStay/mobile/releases/tag/v1.0.0

#### 8.3.3.5. Implemented To-Be RESTful API and/or Serverless Backend Evidence

La API sostiene el mapa de habitaciones (E-03), las reservas (E-02) y el registro de solicitudes de demostración (Q-04). En TB2, la API pasó a responder 204 cuando el usuario no tiene foto de perfil, para que la aplicación web no registre un error en cada página (*pull requests* #16 y #17).

| Repository | Branch | Commit Id | Commit Message | Committed on |
| :--- | :--- | :-: | :--- | :-: |
| `backend` | `develop`, `main` | `66991c5` | feat(accommodations): room status history, hotel room map, staff notifications and overdue maintenance alerts | 18/09/2026 |
| `backend` | `develop`, `main` | `5968a99` | feat(marketing): link the demo e-mails straight to the prefilled scheduling page | 18/09/2026 |
| `backend` | `develop`, `main` | `0b4d0cc` | fix(iam): answer 204 when the user has no profile picture | 01/12/2026 |

#### 8.3.3.6. Team Collaboration Insights

La primera tabla cuenta los commits de código desde el 09/11/2026 en todas las ramas de los repositorios del producto, sin commits de fusión. La correspondencia entre autor de Git e integrante usa el nombre de usuario o el correo, como en la sección Project Report Collaboration Insights.

| Integrante | Autor en Git | `backend` | `frontend` | `mobile` | `landing-page` | Total |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| Bonifacio Jaramillo, Samuel Jesus | `Samuel`, `samuelbonifacio015` | 0 | 0 | 0 | 0 | 0 |
| Galindo Manuel, Alejandro Manuel | `Alejandro` | 0 | 0 | 0 | 0 | 0 |
| Ponce Perales, Alberto Alejandro | `Alberto Alejandro Ponce Perales` | 0 | 0 | 0 | 0 | 0 |
| Sulca Sanchez, Piero Angel | `psulca` | 7 | 9 | 2 | 2 | 20 |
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
| `landing-page` | `develop`, `main` | `2a45973` | perf: serve the hero image and fonts from the landing to cut mobile LCP | 01/12/2026 |
| `landing-page` | `develop`, `main` | `e552953` | fix: address the UX audit findings on the landing page | 01/12/2026 |
| `frontend` | `develop`, `main` | `141b370` | feat(accommodations): filter the room map by status | 01/12/2026 |
| `frontend` | `develop`, `main` | `fb13fb7`, `921da78`, `2159f7a`, `87ec51f`, `8dfea66` | Correcciones de la evaluación heurística, accesibilidad y SEO (6.3.3) | 01/12/2026 |
| `backend` | `develop`, `main` | `0b4d0cc` | fix(iam): answer 204 when the user has no profile picture | 01/12/2026 |

**Interpretación.**

1. De los 20 commits del periodo, 11 son de pruebas, integración continua y dependencias, y 9 implementan mejoras To-Be: la optimización de la landing (US-60), las correcciones de la auditoría de 6.4.2, el filtro del mapa de habitaciones (US-62) y las correcciones de la evaluación heurística de 6.3.3 en el portal del huésped, el login y los formularios. Todos llegaron a `main` y están desplegados.
2. Todos los commits de código del periodo pertenecen a un solo integrante. No se cumple el requisito de que todos participen en la implementación de cada producto; las tareas de 8.3.3.1 deben repartirse de modo que cada integrante tenga commits propios.
3. En el backend, estos cambios llegaron a `main` mediante los *pull requests* #14 y #15, y la ejecución de CI sobre `main` del 10/11/2026 terminó con éxito.

*Insights → Contributors* de GitHub para el periodo de TB2 (09/11/2026 al 01/12/2026). GitHub cuenta solo los commits que llegaron a `main`, sin fusiones; la tabla anterior cuenta todas las ramas, por eso los totales pueden diferir.

![Contributors de backend](../assets/chapter-8/insights/contributors-backend.jpg)

![Contributors de frontend](../assets/chapter-8/insights/contributors-frontend.jpg)

![Contributors de mobile](../assets/chapter-8/insights/contributors-mobile.jpg)

![Contributors de landing-page](../assets/chapter-8/insights/contributors-landing-page.jpg)

### 8.3.4. To-Be Validation Interviews

Las entrevistas de validación To-Be son las mismas sesiones moderadas de E-02 y E-03: cada persona usa la versión A y la versión B, se cronometran sus tareas y, al final, se le pregunta por qué una versión le resultó más fácil. Los tiempos deciden el experimento (8.4.1); las respuestas explican el resultado.

#### 8.3.4.1. Diseño de Entrevistas

**Condiciones comunes.**

- **Participantes:** 10 por experimento (8.2.5), ajenos al equipo. Una persona participa en un solo experimento.
- **Duración:** 20 a 30 minutos por sesión.
- **Entorno:** las dos versiones corren con el mismo hotel de prueba (mismas habitaciones, tipos y precios), para que la diferencia se deba a la interfaz. Ninguna reserva ni cambio de estado afecta a un hotel real.
- **Herramientas:** grabación de pantalla y voz, cronómetro del moderador como respaldo, ficha de observación y Microsoft Stream para publicar el video.
- **Orden cruzado:** los participantes impares empiezan con A y los pares con B. En la segunda versión cambian las fechas o las habitaciones de la consigna, para que no repitan la misma tarea.
- **Cronometraje:** el tiempo empieza cuando el moderador termina de leer la consigna y termina cuando la aplicación confirma la reserva o el cambio de estado.
- **Consentimiento y grabación:** antes de grabar se explica qué se registra, para qué se usa, quién lo verá y que la persona puede detener la sesión o retirar su consentimiento. Sin consentimiento expreso no se graba. El tratamiento sigue la Ley N.º 29733: datos mínimos, enlace privado y uso exclusivo para el proyecto académico.
- **Conducción:** el moderador no revela cuál versión es la nueva ni ayuda salvo bloqueo total; se pide pensar en voz alta.

**Segmento 1: Staff operativo y administradores (E-03).**

| # | Tarea guionada (en A y en B, con habitaciones distintas) | Se registra |
| :-: | :--- | :--- |
| 1 | «La habitación indicada en la consigna ya fue limpiada: márcala como disponible» | M-07, M-08, M-09 |
| 2 | «Una habitación disponible tiene una avería: cámbiala a mantenimiento» | M-07, M-08, M-09 |
| 3 | «Encuentra una habitación en limpieza y márcala como disponible» | M-07, M-08, M-09 |
| 4 | «Di cuántas habitaciones están en mantenimiento y pasa una de ellas a disponible» | M-07, M-08, M-09 |

**Preguntas de cierre:** ¿cuál versión te resultó más rápida y por qué?, ¿en qué momento dudaste?, ¿cuál usarías en un turno con muchos huéspedes?

**Segmento 2: Huéspedes de hoteles boutique (E-02).**

| # | Tarea guionada | Se registra |
| :-: | :--- | :--- |
| 1 | «Reserva una habitación doble para dos noches en las fechas indicadas» (primera versión) | M-04, M-06 |
| 2 | Justo antes de confirmar: «¿cuánto vas a pagar y por cuántas noches?» | M-05 |
| 3 | «Reserva una habitación doble para tres noches en estas otras fechas» (segunda versión) | M-04, M-06 |
| 4 | Justo antes de confirmar: «¿cuánto vas a pagar y por cuántas noches?» | M-05 |

**Preguntas de cierre:** ¿qué dato te faltó antes de confirmar?, ¿en qué versión confiaste más en el total?, ¿qué te haría abandonar la reserva?

#### 8.3.4.2. Registro de Entrevistas

Las sesiones no se han realizado. Se completa una fila por persona; los tiempos por tarea van en la hoja de datos de 8.4.1.

| # | Segmento | Apellidos y nombres | Edad | Distrito | Orden | Captura del video | URL en Microsoft Stream | Minuto de inicio | Duración | Resumen |
| :-: | :--- | :--- | :-: | :--- | :-: | :--- | :--- | :-: | :-: | :--- |
| S1 | Staff operativo | `Por completar` | `Por completar` | `Por completar` | A → B | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| S2 | Staff operativo | `Por completar` | `Por completar` | `Por completar` | B → A | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| … | … | … | … | … | … | … | … | … | … | … |
| S10 | Staff operativo | `Por completar` | `Por completar` | `Por completar` | B → A | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| H1 | Huésped | `Por completar` | `Por completar` | `Por completar` | A → B | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| H2 | Huésped | `Por completar` | `Por completar` | `Por completar` | B → A | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |
| … | … | … | … | … | … | … | … | … | … | … |
| H10 | Huésped | `Por completar` | `Por completar` | `Por completar` | B → A | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |

---

<div style="page-break-after: always;"></div>

## 8.4. Experiment Aftermath & Analysis

### 8.4.1. Analysis and Interpretation of Results

**Reglas comunes, fijadas antes de medir.**

- Pruebas a una cola con α = 0.05 (8.2.1). Se informa la diferencia observada, su intervalo de confianza (IC) del 95 % y el valor p, no solo si es «significativa».
- Una mejora se da por **cumplida** cuando se rechaza H0 **y** la reducción observada alcanza la meta de la tarjeta. Para que la meta no dependa del azar, se prueba además H1': μ<sub>B</sub> < (1 − meta) · μ<sub>A</sub>.
- No se decide antes de alcanzar la muestra planificada (8.2.5).
- Si la métrica de control (*guardrail*) supera su límite, la mejora no se adopta aunque la métrica principal mejore.
- La hipótesis y la meta no se cambian después de ver los datos. Si una versión no alcanza la meta, se mejora la versión B y se vuelve a medir con el mismo protocolo, y se informan **todas** las rondas.

**Regla de decisión.**

| Resultado observado | Decisión |
| :--- | :--- |
| Muestra no alcanzada | **No concluyente**: completar la muestra |
| Métrica de control fuera del límite | **No adoptar** y corregir la causa |
| p ≥ 0.05 | **No se rechaza H0**: B no demuestra ser mejor que A |
| p < 0.05, pero la reducción no alcanza la meta | **Mejora parcial**: B es mejor que A, pero no cumple la hipótesis; se itera sobre B |
| p < 0.05 y la reducción alcanza la meta | **Hipótesis confirmada**: se adopta B |

#### E-01: tiempo de carga móvil de la landing page

**Protocolo.** Lighthouse 12 en modo móvil (limitación simulada de red y CPU), 15 ejecuciones por versión alternando A y B en la misma máquina. A se sirve desde una copia del repositorio original y B desde la compilación de producción de Vite. Los datos crudos de las 60 ejecuciones, el script de medición y el de análisis están en `assets/chapter-8/e-01/`.

**Ronda 1: versión B tal como estaba al iniciar TB2.**

| Métrica (media de 15) | A | B | Reducción |
| :--- | :-: | :-: | :-: |
| M-01 LCP móvil (principal) | 4.43 s (σ = 0.12) | 3.92 s (σ = 0.05) | **11.4 %** |
| M-02 TBT (secundaria) | 25 ms | 0 ms | 100 % |
| M-03 CLS (control, ≤ 0.1) | 0.000 | 0.034 | Dentro del límite |
| FCP (contexto) | 3.96 s | 1.66 s | 58.2 % |
| Puntaje de rendimiento (contexto) | 75 | 87 | +12 puntos |

- Prueba t de Welch, H1: μ<sub>B</sub> < μ<sub>A</sub>: t = 14.37, gl = 19.2, p < 0.001. Diferencia 0.50 s, IC 95 % [0.43; 0.58] s.
- Prueba frente a la meta, H1': μ<sub>B</sub> < 0.7 μ<sub>A</sub>: p ≈ 1. No se alcanza.
- **Decisión: mejora parcial.** B carga más rápido que A, pero la reducción de 11.4 % no cumple la meta de 30 %.

**Diagnóstico.** El informe de Lighthouse de B señaló como elemento LCP la foto de fondo del hero. Se descargaba desde Unsplash por CSS, en 1600 px y para todas las pantallas, por lo que el navegador la descubría tarde y tardaba unos 2.1 s en cargarla. Además, la hoja de estilos de Google Fonts bloqueaba el primer renderizado. La evidencia de Lighthouse y las 60 ejecuciones están en el anexo «Datos del experimento E-01». La migración a Vite había reducido el peso de la página de 3.7 MB a 0.5 MB, pero no había tocado el elemento que define el LCP.

**Iteración sobre B (US-60).** La foto del hero se sirve desde la propia landing como `<img>` en WebP, en cuatro tamaños (640 a 1600 px) con `srcset` y `fetchpriority="high"`, y las fuentes se alojan en la landing con `preload`. El contenido y el diseño de la página no cambiaron.

**Ronda 2: versión B después de la iteración.** Se repitió el mismo protocolo, con A medida de nuevo en la misma sesión.

| Métrica (media de 15) | A | B | Reducción |
| :--- | :-: | :-: | :-: |
| M-01 LCP móvil (principal) | 4.80 s (σ = 0.23) | 2.33 s (σ = 0.08) | **51.6 %** |
| M-02 TBT (secundaria) | 51 ms | 0 ms | 100 % |
| M-03 CLS (control, ≤ 0.1) | 0.009 | 0.006 | Dentro del límite |
| FCP (contexto) | 4.15 s | 1.22 s | 70.6 % |
| Peso total de la página (contexto) | 3.80 MB | 0.21 MB | 94.6 % |
| Puntaje de rendimiento (contexto) | 69 | 98 | +29 puntos |

- Prueba t de Welch, H1: μ<sub>B</sub> < μ<sub>A</sub>: t = 39.71, gl = 17.1, p < 0.001. Diferencia 2.48 s, IC 95 % [2.35; 2.61] s.
- Prueba frente a la meta, H1': μ<sub>B</sub> < 0.7 μ<sub>A</sub>: t = 22.58, gl = 20.0, p < 0.001.
- Con 95 % de confianza, la reducción del LCP es de al menos 49 %.
- **Decisión: hipótesis confirmada.** El LCP móvil de B es 51.6 % menor que el de A, por encima de la meta de 30 %, sin deterioro del CLS. Además, el LCP de B (2.33 s) queda por debajo del umbral de 2.5 s que Google considera «bueno».

**Recálculo de la escala.** 8.2.5 supuso un LCP de 6 s en A con σ = 0.8 s. Lo observado fue menor y mucho más estable: A entre 4.43 s y 4.80 s, con σ entre 0.12 s y 0.23 s. Con la variabilidad observada bastaría una ejecución por versión para detectar una reducción de 30 %, de modo que las 15 ejecuciones dan una potencia muy superior al 80 % planificado.

**Por qué la media de A cambió entre rondas.** A no se modificó; su LCP subió de 4.43 s a 4.80 s por la carga de la máquina en cada sesión. Por eso cada ronda compara A y B medidas en la misma sesión y de forma alternada, y no B contra una línea base antigua.

#### E-02: tiempo para completar una reserva

Los tiempos se anotan durante las sesiones en `assets/chapter-8/sessions/e-02-booking-sessions.csv` y se analizan con `python3 analyze_sessions.py e-02 e-02-booking-sessions.csv`, que aplica las pruebas y la regla de decisión de esta sección.

Pendiente de las 10 sesiones cruzadas de 8.3.4. Análisis previsto: prueba t pareada a una cola sobre d = tiempo<sub>A</sub> − tiempo<sub>B</sub> de cada participante; H1: μ<sub>d</sub> > 0 y H1': μ<sub>B</sub> < 0.7 μ<sub>A</sub>. Si las diferencias son muy asimétricas, prueba de rangos con signo de Wilcoxon. Control: M-06 de B no mayor que el de A.

| Participante | Orden | Tiempo A (s) | Tiempo B (s) | d = A − B (s) | Conoce el total en A | Conoce el total en B | Reserva correcta A / B |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| H1 a H10 | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |

#### E-03: tiempo para cambiar el estado de una habitación

Los tiempos de las cuatro tareas por versión se anotan en `assets/chapter-8/sessions/e-03-room-status-sessions.csv` y se analizan con `python3 analyze_sessions.py e-03 e-03-room-status-sessions.csv`.

Pendiente de las 10 sesiones cruzadas de 8.3.4. Se promedian las cuatro tareas de cada participante por versión y se aplica la prueba t pareada a una cola con H1: μ<sub>d</sub> > 0 y H1': μ<sub>B</sub> < 0.6 μ<sub>A</sub>. Control: M-09 de B ≤ 5 %.

| Participante | Orden | Tiempo medio A (s) | Tiempo medio B (s) | d = A − B (s) | Clics medios A | Clics medios B | Cambios equivocados o rechazados A / B |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| S1 a S10 | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` | `Por completar` |

#### Q-04: solicitudes de contacto registradas

Verificación funcional, sin prueba estadística: M-10 = solicitudes guardadas ÷ formularios enviados.

- **Versión A (0 %).** El formulario de la landing original llama a `handleNeedHelpSubmit`, una función que no está definida en el código, y su botón redirige a la página de registro de la aplicación. Los datos que escribe el visitante no se envían a ningún servicio.
- **Versión B (100 %).** El 01/12/2026 se enviaron 10 solicitudes de prueba, con datos ficticios, a través del formulario de la landing B, en un entorno de prueba local (API y MySQL locales, sin proveedor de correo: los correos solo quedan en el registro de la API). Se respetó el límite del formulario público (5 envíos cada 5 minutos): se enviaron 5, se esperó 5 minutos y se enviaron otras 5. Las 10 recibieron HTTP 201, la página mostró la confirmación y la tabla `demo_requests` quedó con 10 filas.

| Versión | Formularios enviados | Solicitudes guardadas | M-10 | Meta |
| :-: | :-: | :-: | :-: | :-: |
| A | 10 | 0 | 0 % | — |
| B | 10 | 10 | **100 %** | B = 100 % ✅ |

El script de envío, el registro de la ejecución y las 10 filas guardadas están en `assets/chapter-8/q-04/`.

**Resumen.**

| Experimento | Meta | Resultado | Decisión |
| :-: | :--- | :--- | :--- |
| E-01 | LCP móvil de B al menos 30 % menor que el de A | Ronda 1: −11.4 %. Ronda 2: **−51.6 %** (p < 0.001) | Hipótesis confirmada; se adopta B |
| E-02 | Tiempo de reserva de B al menos 30 % menor que el de A | `Por completar` | `Por completar` |
| E-03 | Tiempo de cambio de estado de B al menos 40 % menor que el de A | `Por completar` | `Por completar` |
| Q-04 | M-10 de B = 100 % | A: 0 %. B: **100 %** (10 de 10) | Cumplida; se mantiene el formulario conectado a la API |

***Threats to validity* (amenazas a la validez).**

- **Laboratorio frente a campo (E-01):** Lighthouse simula un celular de gama media con red lenta; los visitantes reales tienen dispositivos y redes distintos. La comparación es válida entre versiones, pero el valor absoluto del LCP de campo puede diferir.
- **Medición local (E-01):** ambas versiones se sirvieron desde la misma máquina, sin la red ni la caché de Vercel. Se recomienda confirmar el resultado con PageSpeed Insights sobre las URL publicadas.
- **Muestra pequeña y no independiente (E-02 y E-03):** 10 personas por experimento; las cuatro tareas de E-03 de una misma persona se promedian para no contarlas como observaciones independientes.
- **Efecto de aprendizaje (E-02 y E-03):** la segunda versión se beneficia de la práctica; se mitiga con el orden cruzado y con consignas distintas en cada versión.
- **Representatividad:** quienes participan en una sesión moderada pueden no comportarse como el personal o los huéspedes en su trabajo o viaje real.

### 8.4.2. Re-scored and Re-prioritized Question Backlog

Después de cada experimento se vuelven a puntuar las preguntas con la escala de 8.1.4 y la fórmula **Prioridad = (6 − C) + R + I + N**.

| Resultado | Confianza (C) | Riesgo (R) | Impacto (I) e interés (N) |
| :--- | :--- | :--- | :--- |
| Hipótesis confirmada | Sube a 5 | Baja | N baja; I se mantiene hasta desplegar la decisión |
| Hipótesis no confirmada con la muestra completa | Sube | Baja para esa creencia; se registra una pregunta nueva sobre la causa | Se revisan según la alternativa |
| No ejecutado | Sin cambio | Sin cambio | Sin cambio |

| Id | C / R / I / N originales | Prioridad original | C / R / I / N nuevos | Prioridad nueva | Cambio y motivo |
| :-: | :-: | :-: | :-: | :-: | :--- |
| Q-03 | 2 / 5 / 5 / 5 | 19 | 2 / 5 / 5 / 5 | 19 | Sin cambio: E-03 no se ha ejecutado; sigue primera |
| Q-02 | 2 / 4 / 5 / 5 | 18 | 2 / 4 / 5 / 5 | 18 | Sin cambio: E-02 no se ha ejecutado |
| Q-04 | 4 / 5 / 4 / 3 | 16 | 4 / 5 / 4 / 3 | 16 | Sin cambio hasta verificar B; sube un puesto porque Q-01 baja |
| Q-07 | — | — | 2 / 3 / 4 / 4 | 15 | **Nueva**, surgida de E-01: ¿el LCP de campo de los visitantes reales (PageSpeed Insights o Vercel Speed Insights) también es menor que 2.5 s? |
| Q-05 | 1 / 2 / 3 / 4 | 14 | 1 / 2 / 3 / 4 | 14 | Sin cambio: se observa en las sesiones de E-02 |
| Q-06 | 1 / 2 / 3 / 4 | 14 | 1 / 2 / 3 / 4 | 14 | Sin cambio: se observa en las sesiones de E-03 |
| Q-01 | 3 / 4 / 4 / 5 | 16 | 5 / 2 / 4 / 2 | 9 | E-01 confirmó la hipótesis (−51.6 %): se conoce la respuesta y el riesgo de equivocarse es bajo |

---

<div style="page-break-after: always;"></div>

## 8.5. Continuous Learning

### 8.5.1. Shareback Session Artifacts: Learning Workflow

El aprendizaje se comparte en una sesión de *shareback* al cerrar cada experimento. Cada resultado se convierte en un aprendizaje, una decisión y la siguiente pregunta. Para E-02 y E-03 los dos escenarios se redactan antes de medir y no son resultados observados.

| Experimento | Escenario | Resultado | Aprendizaje | Decisión | Siguiente pregunta |
| :-: | :--- | :--- | :--- | :--- | :--- |
| E-01 | **Observado, ronda 1** | −11.4 % de LCP, por debajo de la meta | Cambiar la herramienta de compilación no basta: el LCP lo define un solo elemento, la foto del hero, que seguía llegando tarde desde otro dominio | Iterar sobre B: optimizar la imagen y las fuentes, y volver a medir | ¿Cuánto baja el LCP si el hero se sirve desde la landing? |
| E-01 | **Observado, ronda 2** | −51.6 % de LCP (p < 0.001), CLS dentro del límite | Identificar el elemento LCP con Lighthouse y atacarlo directamente dio más mejora que toda la migración | Adoptar B y publicarla en producción | Q-07: ¿se confirma con visitantes reales? |
| E-02 | Si se confirma | El tiempo baja al menos 30 % sin más reservas equivocadas | Ver fechas, noches y total reduce la duda antes de confirmar | Mantener el flujo de B y llevar el resumen a la app móvil | ¿El resumen también acelera la reserva móvil? |
| E-02 | Si no | El tiempo baja menos de 30 % o aumentan los errores | La demora está en otro paso | Mantener B y estudiar el paso más lento | Q-05: ¿qué paso de la reserva consume más tiempo? |
| E-03 | Si se confirma | El tiempo baja al menos 40 % y M-09 ≤ 5 % | Filtrar y actuar desde el mapa acelera la operación | Mantener el mapa con filtro y cambio rápido | ¿El ahorro se mantiene durante un turno real? |
| E-03 | Si no | El tiempo baja menos de 40 % o aumentan los rechazos | La demora está en otra parte o el cambio rápido induce errores | Iterar sobre el mapa de B | Q-06: ¿qué paso de la tarea consume más tiempo? |

```mermaid
flowchart LR
    Q[Pregunta priorizada] --> H[Hipótesis con meta: B frente a A]
    H --> M[Medición de A y B]
    M --> R{¿Se alcanza la meta?}
    R -- Sí --> A[Adoptar B]
    R -- No --> I[Diagnosticar e iterar sobre B]
    I --> M
    A --> N[Siguiente pregunta]
    N --> B[Re-puntuar el Question Backlog]
    B --> Q
```

**Acta de la sesión de *shareback*.**

| Campo | E-01 | E-02 | E-03 |
| :--- | :--- | :--- | :--- |
| Fecha | `Por completar` | `Por completar` | `Por completar` |
| Asistentes | `Por completar` | `Por completar` | `Por completar` |
| Evidencia presentada | Informes de Lighthouse de ambas rondas y `lighthouse-runs.csv` | `Por completar` | `Por completar` |
| Resultado | Ronda 1: −11.4 %. Ronda 2: −51.6 % de LCP móvil | `Por completar` | `Por completar` |
| Aprendizaje | El LCP depende del elemento más grande de la primera vista, no del tamaño total del sitio | `Por completar` | `Por completar` |
| Decisión y responsable | Publicar la versión B optimizada en producción; responsable: `Por completar` | `Por completar` | `Por completar` |
| Siguiente pregunta | Q-07 | `Por completar` | `Por completar` |

---

<div style="page-break-after: always;"></div>

## 8.6. To-Be Software Platform Pre-launch

### 8.6.1. About-the-Product Intro Video

El video *About-the-Product* presenta SmartStay a quienes visitan la landing page y a quienes usarán las aplicaciones. La versión existente (5.3) muestra una demostración funcional del producto: inicio de sesión, panel del administrador y gestión de habitaciones y reservas. No muestra las mejoras de TB2 (landing optimizada y filtro del mapa de habitaciones); la versión editada debe incluirlas.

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
| Salud pública y seguridad | (+) El personal usa un segundo factor de autenticación y la cuenta se bloquea 15 minutos tras 5 intentos fallidos (US-02).<br>(−) Un acceso indebido o un estado de habitación erróneo puede exponer datos o asignar una habitación que no está lista.<br>(−) El análisis estático dejó pendiente retirar una contraseña de respaldo en `AppDbContextFactory` (6.2.1). | Huéspedes, personal y hoteles. Magnitud alta. | Mantener el doble factor y el bloqueo; conservar las reglas de transición de estado en el cambio rápido (US-62) y vigilar M-09; retirar la contraseña de respaldo. |
| Inclusión y accesibilidad | (+) La landing page obtiene 97 en accesibilidad en Lighthouse (09/11/2026).<br>(+) El login web subió de 88 (7.4.2) a 100 en accesibilidad el 01/12/2026, tras corregir el contraste y los atributos `aria-*` (6.3.3, `fb13fb7`).<br>(+) El portal del huésped obtiene 100 en accesibilidad en sus 7 pantallas, tras corregir 8 de los 9 hallazgos de la evaluación heurística (6.3.3).<br>(−) El panel del personal y la aplicación móvil aún no tienen una evaluación de accesibilidad. | Personas con baja visión o que usan tecnologías de apoyo, en ambos segmentos. Magnitud media: afecta la puerta de entrada a la aplicación. | Mantener 100 en accesibilidad en el login y exigir al menos 90 en cada pantalla nueva (umbral propuesto en 7.4.1); evaluar el panel del personal y la aplicación móvil; revisar la accesibilidad de cada variante antes de activarla. |
| Impacto social y cultural | (+) Reservar sin ayuda puede reducir esperas: el 75 % de los 4 huéspedes entrevistados señaló las esperas en recepción como principal frustración (Capítulo II).<br>(−) Experimentar con personas reales sin informarlas puede dañar la confianza.<br>(−) Medir tiempos por tarea puede percibirse como vigilancia del personal. | Huéspedes y personal. Magnitud media. | Ninguna variante oculta precios, condiciones ni advertencias, y ninguna persona entra en dos experimentos sobre el mismo tema (8.2.6); informar la medición en los términos y condiciones; medir E-03 en sesiones con consentimiento para evaluar la interfaz y no a las personas. |
| Impacto económico | (+) Una mayor conversión de demostraciones y reservas, y una operación más ágil, beneficiarían a hoteles pequeños.<br>(−) Un falso positivo haría adoptar un cambio que no mejora, y un falso negativo, descartar una mejora útil (8.2.5).<br>(−) Un cobro o un reembolso incorrecto afecta al huésped y al hotel. | Hoteles, huéspedes y el equipo. Magnitud alta para los pagos y media para las decisiones de producto. | α = 0.05, potencia de 80 % y sin detener antes de alcanzar la muestra (8.2.5); métricas de control M-03, M-06 y M-09; pruebas automatizadas de reservas y pagos (6.1). |
| Impacto ambiental (antrópico) | (+) El plan gratuito de Render suspende la API cuando no se usa.<br>(−) `scheduler.yml` la despierta cada hora y cada arranque en frío consume cómputo y tarda unos 26 s (7.4).<br>(+) La landing B pesa 0.21 MB frente a 3.8 MB de la original y su LCP móvil bajó a 2.33 s (E-01, 8.4.1): menos datos y menos procesamiento por visita.<br>(−) El login web mantiene un LCP móvil de 4.4 s y recursos sin uso. | Entorno y personas con equipos o datos móviles limitados. Magnitud baja por la escala actual; el consumo energético no se ha medido. | Aplicar al login web la misma optimización que a la landing (imágenes del tamaño de la pantalla, recursos propios); revisar la frecuencia de las tareas programadas; registrar solo los eventos necesarios y borrarlos tras el análisis (8.2.8). |
| Enfoque global | (+) Un servicio web y móvil, con textos en español e inglés en la web, puede atender a viajeros de distintos países.<br>(−) La landing page, la aplicación web y la API se alojan en proveedores extranjeros (Vercel y Render, con la API en la región de Oregon), lo que implica tratar datos fuera del Perú.<br>(−) Otros países aplican reglas de privacidad distintas. | Huéspedes nacionales y extranjeros. Magnitud media. | Cumplir la Ley N.º 29733 con datos mínimos y eventos anónimos, sin datos personales en la landing page; declarar proveedores y ubicación en los términos y condiciones; revisar la normativa antes de operar en otro país. |
| Revelación de peligros y responsabilidad | (+) La auditoría de dependencias del CI detectó paquetes vulnerables en el backend, que se corrigieron (`f875916` y `abbd1c8`, este último tras bloquear el *pull request* #14).<br>(−) `npm audit` encontró vulnerabilidades altas en el frontend y la landing page el 09/11/2026 y la corrección no estaba integrada (6.2.1).<br>(−) Los términos y condiciones están redactados, pero pendientes de revisión y publicación (5.2.4). | Hoteles y huéspedes. Magnitud alta. | Integrar `npm audit fix` y automatizar la auditoría en los repositorios web; publicar los términos antes de experimentar; comunicar las limitaciones conocidas y no presentar supuestos como resultados, en línea con los códigos de ética de ACM/IEEE-CS y del CIP. |
