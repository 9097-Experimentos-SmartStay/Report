## Registro de Versiones del Informe

El objetivo de esta sección es resumir las modificaciones relevantes que se realizan al informe durante el ciclo de vida del proyecto. Esta sección inicia en una página nueva e incluye un cuadro con la siguiente estructura:

| Versión | Fecha | Autor | Descripción de los Cambios |
| :-----: | :---: | :--- | :--- |
| 1.0 | 05/09/2026 | SmartStay Team | Inicialización de repositorios |
| 1.1 | 07/09/2026 | SmartStay Team | Creación de Capitulos I–V, corrección de la tabla de integrantes, correcciones de redacción y actualización de contenidos. |
| 1.2 | 04/10/2026 | SmartStay Team | Creación del Capítulo VI (6.1 Testing Suites & Validation) y del Capítulo VII, con las primeras evidencias de pruebas (ampliadas el 05/10/2026 con las pruebas de pagos). |
| 1.2.1 | 06/10/2026 | SmartStay Team | Escenarios Gherkin y evidencias de pruebas de integración en el Capítulo VI (05/10 y 06/10/2026), y detalle de las prácticas y componentes de integración continua en 7.1. |
| 1.3 | 08/10/2026 | SmartStay Team | Actualización del Capítulo VII (7.2 y 7.3) con los diagramas de los pipelines de entrega y despliegue. |
| 1.4 | 09/11/2026 | SmartStay Team | Capítulo VI: 6.2 Static testing & Verification (ESLint, auditoría de dependencias, revisión de pull requests), 6.3 Validation Interviews (diseño) y 6.4 Auditoría de Experiencias de Usuario (estructura). |
| 1.5 | 09/11/2026 | SmartStay Team | Capítulo VII: 7.4 Continuous Monitoring, con resultados de GitHub Actions, disponibilidad y mediciones de Lighthouse. |
| 1.6 | 09/11/2026 | SmartStay Team | Capítulo VIII: 8.1 Experiment Planning, 8.2 Experiment Design, 8.3.1 To-Be User Stories y 8.3.2 To-Be Product Backlog. |
| 1.7 | 09/11/2026 | SmartStay Team | Actualización de Student Outcome (AV2), Project Report Collaboration Insights y 5.2.8 con los reportes de commits por rama. |
| 1.8 | 09/11/2026 | SmartStay Team | Corrección de 6.1 (resultados de pruebas y fragmentos Gherkin) y de 7.1 a 7.3 para que coincidan con los repositorios, workflows y plataformas de despliegue reales. |
| 1.9 | 09/11/2026 | SmartStay Team | Inspección heurística del portal del huésped en 6.3.3, vistas del huésped en 5.2.3 y ajuste del experimento E-02 en el Capítulo VIII. |
| 1.10 | 09/11/2026 | SmartStay Team | Nuevo 5.2.4 Acuerdo de Servicio - SaaS (las secciones siguientes de 5.2 pasan a 5.2.5 a 5.2.8), descripción de despliegue de la landing page en 5.1.4, Student Outcome AV2 completo y bibliografía actualizada. |
| 1.10.1 | 10/11/2026 | SmartStay Team | Análisis de calidad y seguridad con SonarQube en 6.2.1.2 y datos de revisión de código en 6.2.2. |
| 1.10.2 | 10/11/2026 | SmartStay Team | Diagramas actualizados de los pipelines en el Capítulo VII y foto de integrante en 1.1.2. |
| 1.10.3 | 10/11/2026 | SmartStay Team | Historial de los Sprints 1 y 2 y redacción del estado actual en los Capítulos IV y V; metas numéricas en las hipótesis de las Experiment Cards (Capítulo VIII). |
| 1.11 | 29/11/2026 | SmartStay Team | TB2. Capítulo VIII, 8.3.3: ciclo de vida To-Be, Sprint Backlogs y evidencias por producto. |
| 1.12 | 29/11/2026 | SmartStay Team | TB2. Capítulo VIII, 8.3.4 a 8.6: entrevistas To-Be, análisis, aprendizaje y pre-lanzamiento. |
| 1.13 | 29/11/2026 | SmartStay Team | TB2. Matriz de Evaluación Ética y de Impacto. |
| 1.14 | 30/11/2026 | SmartStay Team | TB2. Conclusiones y recomendaciones, bibliografía y anexos. |
| 1.15 | 30/11/2026 | SmartStay Team | TB2. Project Report Collaboration Insights y Team Collaboration Insights (8.3.3.6). |

### Project Report Collaboration Insights

**Repositorio del informe:** [https://github.com/9097-Experimentos-SmartStay/Report](https://github.com/9097-Experimentos-SmartStay/Report)

El informe se elabora de forma colaborativa en Markdown, con la rama `develop` como base de trabajo, ramas `feature/*` para cada bloque de contenido y *pull requests* hacia `main`. Cada cambio sigue Conventional Commits, y un workflow de GitHub Actions regenera el `README.md` a partir de los archivos de `docs/` en cada integración, de modo que el informe nunca se edita directamente en el archivo generado.

#### Entrega AV1

Se redactaron los Capítulos I a V y se aplicó la estructura exigida por el enunciado. Samuel Bonifacio configuró el repositorio, la estructura de `docs/` y el script `scripts/build_report.py`; Piero Sulca mantuvo el script y la numeración de capítulos; Ítalo Verona y Alejandro Galindo aportaron contenido de los Capítulos II y III. La mayor parte de estos commits se concentró en la semana del 07/09/2026 al 18/09/2026.

#### Entrega AV2

Se añadieron los Capítulos VI, VII y VIII, y se actualizaron el Registro de Versiones, el Student Outcome y esta sección. El Capítulo VI y las secciones 7.1 a 7.3 se redactaron entre el 04/10/2026 y el 08/10/2026 en `develop`; las secciones 6.2 a 6.4 y 7.4, y el Capítulo VIII y las actualizaciones de esta entrega se preparan en la rama `feature/av2`.

**Commits del informe por integrante en todas las ramas** (entre paréntesis, los commits desde el 19/09/2026, inicio de AV2):

| Integrante | Commits en `Report` |
| :--- | :---: |
| Bonifacio Jaramillo, Samuel Jesus | 11 (3) |
| Galindo Manuel, Alejandro Manuel | 6 (1) |
| Ponce Perales, Alberto Alejandro | 0 (0) |
| Sulca Sanchez, Piero Angel | 11 (0) |
| Verona Flores, Ítalo Sebastián | 12 (4) |

Los autores de Git se asignaron a cada integrante por su nombre de usuario o correo. Los commits del bot `github-actions[bot]` (15 en total) regeneran el `README.md` y no se atribuyen a ningún integrante. El conteo excluye los commits de fusión.

![Contribuciones al repositorio Report](../assets/chapter-5/collaboration-insights/report-contributors.jpg)

*Gráfico de contribuciones de GitHub para `Report` entre el 01/09/2026 y el 08/11/2026. GitHub solo cuenta los commits de la rama `main` y excluye los de fusión.*

**Interpretación.** La participación de Alejandro, Ítalo, Piero y Samuel quedó registrada en el repositorio, con picos de actividad en las semanas previas a cada entrega. En esta entrega no figuran commits de Alberto Ponce con su nombre ni su correo institucional en el repositorio del informe, por lo que su aporte debe revisarse y, de corresponder, registrarse mediante commits o un archivo `.mailmap` que unifique sus identidades de Git. La coherencia con el Registro de Versiones se mantiene: cada fila de la tabla de versiones corresponde a commits de las fechas indicadas.

#### Entrega TB2

Se completa el Capítulo VIII (8.3.3 a 8.6) y la Matriz de Evaluación Ética y de Impacto, y se actualizan el Registro de Versiones, el Student Outcome, las conclusiones, la bibliografía, los anexos y esta sección. Los experimentos no se han ejecutado, por lo que sus resultados y evidencias figuran como `Por completar`.

**Commits del informe por integrante en todas las ramas** (entre paréntesis, los commits desde el 09/11/2026), según el historial disponible antes de integrar la redacción de TB2:

| Integrante | Commits en `Report` |
| :--- | :---: |
| Bonifacio Jaramillo, Samuel Jesus | 16 (5) |
| Galindo Manuel, Alejandro Manuel | 6 (0) |
| Ponce Perales, Alberto Alejandro | 1 (1) |
| Sulca Sanchez, Piero Angel | 38 (27) |
| Verona Flores, Ítalo Sebastián | 12 (0) |

Los autores de Git se asignaron a cada integrante por su nombre de usuario o correo. Los commits del bot `github-actions[bot]` regeneran el `README.md` y no se atribuyen a ningún integrante. El conteo excluye los commits de fusión.

> **Por completar (captura):** *Insights → Contributors* y commits del repositorio `Report` para el periodo de TB2, y actualización de la tabla con los commits de esta entrega.

**Interpretación.** Desde el 09/11/2026, 27 de los 33 commits del informe son de Piero Sulca, 5 de Samuel Bonifacio y 1 de Alberto Ponce; Alejandro Galindo e Ítalo Verona no registran commits en ese periodo. Alberto Ponce, que no figuraba con commits en AV2, ya tiene 1 commit en `Report` (`a8662c2`, 10/11/2026). La distribución sigue desigual: antes de cerrar TB2, cada integrante debe registrar su aporte con commits propios, de forma coherente con el Registro de Versiones.
