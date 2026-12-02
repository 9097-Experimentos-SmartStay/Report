<!-- Generado con python3 scripts/build_report.py. Editar los archivos de docs/, no este README. -->

<div align="center">
<img src="assets/cover/smartstay-logo.png" width="120"><br><br>

<h3>Universidad Peruana de Ciencias Aplicadas</h3>

<strong>Facultad de Ingeniería</strong><br>
<strong>Carrera de Ingeniería de Software</strong><br>

<strong>Período 2026-20</strong><br>
<strong>1ASI0732</strong><br>
<strong>Diseño de Experimentos de Ingeniería de Software</strong><br>
<strong>NRC: 9097</strong><br>

<strong>Nombre del profesor: Julio Manuel Noriega Melendez</strong><br>

<br><strong>Informe de Trabajo Final</strong><br>

<strong>Nombre del startup: Movildev</strong><br>
<strong>Nombre del producto: SmartStay</strong><br>

</div>

<br>

## Relación de Integrantes

| Código | Apellidos y Nombres |
| :----: | :------------------ |
| u202317269 | Bonifacio Jaramillo, Samuel Jesus |
| u202321264 | Galindo Manuel, Alejandro Manuel |
| u202320684 | Ponce Perales, Alberto Alejandro |
| u202423711 | Sulca Sanchez, Piero Angel |
| u20221e617 | Verona Flores, Ítalo Sebastián |

**Setiembre, 2026**

---

<div style="page-break-after: always;"></div>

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

![Contribuciones al repositorio Report](assets/chapter-5/collaboration-insights/report-contributors.jpg)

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

---

<div style="page-break-after: always;"></div>

## Contenido

- [Registro de Versiones del Informe](#registro-de-versiones-del-informe)
- [Student Outcome](#student-outcome)
- [Capítulo I: Introducción](#capítulo-i-introducción)
  - [1.1. Startup Profile](#11-startup-profile)
    - [1.1.1. Descripción de la Startup](#111-descripción-de-la-startup)
    - [1.1.2. Perfiles de integrantes del equipo](#112-perfiles-de-integrantes-del-equipo)
  - [1.2. Solution Profile](#12-solution-profile)
    - [1.2.1. Antecedentes y problemática](#121-antecedentes-y-problemática)
    - [1.2.2. Lean UX Process](#122-lean-ux-process)
      - [1.2.2.1. Lean UX Problem Statements](#1221-lean-ux-problem-statements)
      - [1.2.2.2. Lean UX Assumptions](#1222-lean-ux-assumptions)
      - [1.2.2.3. Lean UX Hypothesis Statements](#1223-lean-ux-hypothesis-statements)
      - [1.2.2.4. Lean UX Canvas](#1224-lean-ux-canvas)
  - [1.3. Segmentos objetivo](#13-segmentos-objetivo)
- [Capítulo II: Requirements Elicitation & Analysis](#capítulo-ii-requirements-elicitation--analysis)
  - [2.1. Competidores](#21-competidores)
    - [2.1.1. Análisis competitivo](#211-análisis-competitivo)
    - [2.1.2. Estrategias y tácticas frente a competidores](#212-estrategias-y-tácticas-frente-a-competidores)
  - [2.2. Entrevistas](#22-entrevistas)
    - [2.2.1. Diseño de entrevistas](#221-diseño-de-entrevistas)
    - [2.2.2. Registro de entrevistas](#222-registro-de-entrevistas)
    - [2.2.3. Análisis de entrevistas](#223-análisis-de-entrevistas)
  - [2.3. Needfinding](#23-needfinding)
    - [2.3.1. User Personas](#231-user-personas)
    - [2.3.2. User Task Matrix](#232-user-task-matrix)
    - [2.3.3. User Journey Mapping](#233-user-journey-mapping)
    - [2.3.4. Empathy Mapping](#234-empathy-mapping)
    - [2.3.5. As-is Scenario Mapping](#235-as-is-scenario-mapping)
  - [2.4. Ubiquitous Language](#24-ubiquitous-language)
- [Capítulo III: Requirements Specification](#capítulo-iii-requirements-specification)
  - [3.1. To-Be Scenario Mapping](#31-to-be-scenario-mapping)
  - [3.2. User Stories](#32-user-stories)
  - [3.3. Product Backlog](#33-product-backlog)
  - [3.4. Impact Mapping](#34-impact-mapping)
- [Capítulo IV: Product Design](#capítulo-iv-product-design)
  - [4.1. Style Guidelines](#41-style-guidelines)
    - [4.1.1. General Style Guidelines](#411-general-style-guidelines)
    - [4.1.2. Web Style Guidelines](#412-web-style-guidelines)
    - [4.1.3. Mobile Style Guidelines](#413-mobile-style-guidelines)
      - [4.1.3.1. iOS Mobile Style Guidelines](#4131-ios-mobile-style-guidelines)
      - [4.1.3.2. Android Mobile Style Guidelines](#4132-android-mobile-style-guidelines)
  - [4.2. Information Architecture](#42-information-architecture)
    - [4.2.1. Organization Systems](#421-organization-systems)
    - [4.2.2. Labeling Systems](#422-labeling-systems)
    - [4.2.3. SEO Tags and Meta Tags](#423-seo-tags-and-meta-tags)
    - [4.2.4. Searching Systems](#424-searching-systems)
    - [4.2.5. Navigation Systems](#425-navigation-systems)
  - [4.3. Landing Page UI Design](#43-landing-page-ui-design)
    - [4.3.1. Landing Page Wireframe](#431-landing-page-wireframe)
    - [4.3.2. Landing Page Mock-up](#432-landing-page-mock-up)
  - [4.4. Mobile Applications UX/UI Design](#44-mobile-applications-uxui-design)
    - [4.4.1. Mobile Applications Wireframes](#441-mobile-applications-wireframes)
    - [4.4.2. Mobile Applications Wireflow Diagrams](#442-mobile-applications-wireflow-diagrams)
    - [4.4.3. Mobile Applications Mock-ups](#443-mobile-applications-mock-ups)
    - [4.4.4. Mobile Applications User Flow Diagrams](#444-mobile-applications-user-flow-diagrams)
  - [4.5. Mobile Applications Prototyping](#45-mobile-applications-prototyping)
    - [4.5.1. Android Mobile Applications Prototyping](#451-android-mobile-applications-prototyping)
    - [4.5.2. iOS Mobile Applications Prototyping](#452-ios-mobile-applications-prototyping)
  - [4.6. Web Applications UX/UI Design](#46-web-applications-uxui-design)
    - [4.6.1. Web Applications Wireframes](#461-web-applications-wireframes)
    - [4.6.2. Web Applications Wireflow Diagrams](#462-web-applications-wireflow-diagrams)
    - [4.6.3. Web Applications Mock-ups](#463-web-applications-mock-ups)
    - [4.6.4. Web Applications User Flow Diagrams](#464-web-applications-user-flow-diagrams)
  - [4.7. Web Applications Prototyping](#47-web-applications-prototyping)
  - [4.8. Domain-Driven Software Architecture](#48-domain-driven-software-architecture)
    - [4.8.1. Software Architecture Context Diagram](#481-software-architecture-context-diagram)
    - [4.8.2. Software Architecture Container Diagrams](#482-software-architecture-container-diagrams)
    - [4.8.3. Software Architecture Components Diagrams](#483-software-architecture-components-diagrams)
  - [4.9. Software Object-Oriented Design](#49-software-object-oriented-design)
    - [4.9.1. Class Diagrams](#491-class-diagrams)
    - [4.9.2. Class Dictionary](#492-class-dictionary)
  - [4.10. Database Design](#410-database-design)
    - [4.10.1. Relational/Non-Relational Database Diagram](#4101-relationalnon-relational-database-diagram)
- [Capítulo V: Product Implementation](#capítulo-v-product-implementation)
  - [5.1. Software Configuration Management](#51-software-configuration-management)
    - [5.1.1. Software Development Environment Configuration](#511-software-development-environment-configuration)
    - [5.1.2. Source Code Management](#512-source-code-management)
    - [5.1.3. Source Code Style Guide & Conventions](#513-source-code-style-guide--conventions)
    - [5.1.4. Software Deployment Configuration](#514-software-deployment-configuration)
  - [5.2. Product Implementation & Deployment](#52-product-implementation--deployment)
    - [5.2.1. Sprint Backlogs](#521-sprint-backlogs)
    - [5.2.2. Implemented Landing Page Evidence](#522-implemented-landing-page-evidence)
    - [5.2.3. Implemented Frontend-Web Application Evidence](#523-implemented-frontend-web-application-evidence)
    - [5.2.4. Acuerdo de Servicio - SaaS](#524-acuerdo-de-servicio---saas)
    - [5.2.5. Implemented Native-Mobile Application Evidence](#525-implemented-native-mobile-application-evidence)
    - [5.2.6. Implemented RESTful API and/or Serverless Backend Evidence](#526-implemented-restful-api-andor-serverless-backend-evidence)
    - [5.2.7. RESTful API documentation](#527-restful-api-documentation)
    - [5.2.8. Team Collaboration Insights](#528-team-collaboration-insights)
  - [5.3. Video About-the-Product](#53-video-about-the-product)
- [Capítulo VI: Product Verification & Validation](#capítulo-vi-product-verification--validation)
  - [6.1. Testing Suites & Validation](#61-testing-suites--validation)
    - [6.1.1. Core Entities Unit Tests.](#611-core-entities-unit-tests)
    - [6.1.2. Core Integration Tests.](#612-core-integration-tests)
    - [6.1.3. Core Behavior-Driven Development](#613-core-behavior-driven-development)
    - [6.1.4. Core System Tests](#614-core-system-tests)
  - [6.2. Static testing & Verification](#62-static-testing--verification)
    - [6.2.1. Static Code Analysis](#621-static-code-analysis)
      - [6.2.1.1. Coding standard & Code conventions](#6211-coding-standard--code-conventions)
      - [6.2.1.2. Code Quality & Code Security](#6212-code-quality--code-security)
    - [6.2.2. Reviews](#622-reviews)
  - [6.3. Validation Interviews](#63-validation-interviews)
    - [6.3.1. Diseño de Entrevistas](#631-diseño-de-entrevistas)
    - [6.3.2. Registro de Entrevistas](#632-registro-de-entrevistas)
    - [6.3.3. Evaluaciones según heurísticas](#633-evaluaciones-según-heurísticas)
  - [6.4. Auditoría de Experiencias de Usuario](#64-auditoría-de-experiencias-de-usuario)
    - [6.4.1. Auditoría realizada](#641-auditoría-realizada)
      - [6.4.1.1. Información del grupo auditado](#6411-información-del-grupo-auditado)
      - [6.4.1.2. Cronograma de auditoría realizada](#6412-cronograma-de-auditoría-realizada)
      - [6.4.1.3. Contenido de auditoría realizada](#6413-contenido-de-auditoría-realizada)
    - [6.4.2. Auditoría recibida](#642-auditoría-recibida)
      - [6.4.2.1. Información del grupo auditor](#6421-información-del-grupo-auditor)
      - [6.4.2.2. Cronograma de auditoría recibida](#6422-cronograma-de-auditoría-recibida)
      - [6.4.2.3. Contenido de auditoría recibida](#6423-contenido-de-auditoría-recibida)
      - [6.4.2.4. Resumen de modificaciones para subsanar hallazgos](#6424-resumen-de-modificaciones-para-subsanar-hallazgos)
- [Capítulo VII: DevOps Practices](#capítulo-vii-devops-practices)
  - [7.1. Continuous Integration](#71-continuous-integration)
    - [7.1.1. Tools and Practices](#711-tools-and-practices)
    - [7.1.2. Build & Test Suite Pipeline Components](#712-build--test-suite-pipeline-components)
  - [7.2. Continuous Delivery](#72-continuous-delivery)
    - [7.2.1. Tools and Practices.](#721-tools-and-practices)
    - [7.2.2. Stages Deployment Pipeline Components.](#722-stages-deployment-pipeline-components)
  - [7.3. Continuous deployment](#73-continuous-deployment)
    - [7.3.1. Tools and Practices.](#731-tools-and-practices)
    - [7.3.2. Production Deployment Pipeline Components.](#732-production-deployment-pipeline-components)
  - [7.4. Continuous Monitoring](#74-continuous-monitoring)
    - [7.4.1. Tools and Practices](#741-tools-and-practices)
    - [7.4.2. Monitoring Pipeline Components](#742-monitoring-pipeline-components)
    - [7.4.3. Alerting Pipeline Components](#743-alerting-pipeline-components)
    - [7.4.4. Notification Pipeline Components](#744-notification-pipeline-components)
- [Capítulo VIII: Experiment-Driven Development](#capítulo-viii-experiment-driven-development)
  - [8.1. Experiment Planning](#81-experiment-planning)
    - [8.1.1. As-Is Summary](#811-as-is-summary)
    - [8.1.2. Raw Material: Assumptions, Knowledge Gaps, Ideas, Claims](#812-raw-material-assumptions-knowledge-gaps-ideas-claims)
    - [8.1.3. Experiment-Ready Questions](#813-experiment-ready-questions)
    - [8.1.4. Question Backlog](#814-question-backlog)
    - [8.1.5. Experiment Cards](#815-experiment-cards)
  - [8.2. Experiment Design](#82-experiment-design)
    - [8.2.1. Hypotheses](#821-hypotheses)
    - [8.2.2. Domain Business Metrics](#822-domain-business-metrics)
    - [8.2.3. Measures](#823-measures)
    - [8.2.4. Conditions](#824-conditions)
    - [8.2.5. Scale Calculations and Decisions](#825-scale-calculations-and-decisions)
    - [8.2.6. Methods Selection](#826-methods-selection)
    - [8.2.7. Data Analytics: Goals, KPIs and Metrics Selection](#827-data-analytics-goals-kpis-and-metrics-selection)
    - [8.2.8. Web and Mobile Tracking Plan](#828-web-and-mobile-tracking-plan)
  - [8.3. Experimentation](#83-experimentation)
    - [8.3.1. To-Be User Stories](#831-to-be-user-stories)
    - [8.3.2. To-Be Product Backlog](#832-to-be-product-backlog)
    - [8.3.3. Pipeline-supported, Experiment-Driven To-Be Software Platform Lifecycle](#833-pipeline-supported-experiment-driven-to-be-software-platform-lifecycle)
      - [8.3.3.1. To-Be Sprint Backlogs](#8331-to-be-sprint-backlogs)
      - [8.3.3.2. Implemented To-Be Landing Page Evidence](#8332-implemented-to-be-landing-page-evidence)
      - [8.3.3.3. Implemented To-Be Frontend-Web Application Evidence](#8333-implemented-to-be-frontend-web-application-evidence)
      - [8.3.3.4. Implemented To-Be Native-Mobile Application Evidence](#8334-implemented-to-be-native-mobile-application-evidence)
      - [8.3.3.5. Implemented To-Be RESTful API and/or Serverless Backend Evidence](#8335-implemented-to-be-restful-api-andor-serverless-backend-evidence)
      - [8.3.3.6. Team Collaboration Insights](#8336-team-collaboration-insights)
    - [8.3.4. To-Be Validation Interviews](#834-to-be-validation-interviews)
      - [8.3.4.1. Diseño de Entrevistas](#8341-diseño-de-entrevistas)
      - [8.3.4.2. Registro de Entrevistas](#8342-registro-de-entrevistas)
  - [8.4. Experiment Aftermath & Analysis](#84-experiment-aftermath--analysis)
    - [8.4.1. Analysis and Interpretation of Results](#841-analysis-and-interpretation-of-results)
    - [8.4.2. Re-scored and Re-prioritized Question Backlog](#842-re-scored-and-re-prioritized-question-backlog)
  - [8.5. Continuous Learning](#85-continuous-learning)
    - [8.5.1. Shareback Session Artifacts: Learning Workflow](#851-shareback-session-artifacts-learning-workflow)
  - [8.6. To-Be Software Platform Pre-launch](#86-to-be-software-platform-pre-launch)
    - [8.6.1. About-the-Product Intro Video](#861-about-the-product-intro-video)
    - [8.6.2. Resumen usando Gees FrameWork](#862-resumen-usando-gees-framework)
  - [Conclusiones](#conclusiones)
  - [Bibliografía](#bibliografía)
  - [Anexos](#anexos)

---

<div style="page-break-after: always;"></div>

## Student Outcome

> El curso contribuye al cumplimiento del Student Outcome ABET:
>
> ABET – EAC - Student Outcome 4
> Criterio: La capacidad de reconocer responsabilidades éticas y profesionales en situaciones de ingeniería y hacer juicios informados, que deben considerar el impacto de las soluciones de ingeniería en contextos globales, económicos, ambientales y sociales.
>
> En el siguiente cuadro se describe las acciones realizadas y enunciados de conclusiones por parte del grupo, que permiten sustentar el haber alcanzado el logro del ABET – EAC - Student Outcome 4.

*(Párrafo introductorio transcrito de forma idéntica al Anexo A del enunciado del Final Project Statement.)*

<table border>
  <thead>
    <tr>
      <th width="25%"><b>Criterio Específico</b></th>
      <th><b>Acciones Realizadas</b></th>
      <th><b>Conclusiones</b></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td width="25%"><b>4.c.1</b> Reconoce responsabilidad ética y profesional en situaciones de ingeniería de software</td>
      <td>
        <b>AV1<br>
        Bonifacio Jaramillo, Samuel Jesus:</b> <br>A través de la entrevistas, Implementé un Product Backlog construido sobre las US del proyecto y las entrevistas realizadas al público objetivo. Este proceso me permitió identificar el panorama ideal de hacia dónde debemos enfocar la solución digital que estamos desarrollando.
<br>
        <b>Ponce Perales, Alberto Alejandro:</b> Al desarrollar las entrevistas para los segmentos de Staff y Clientes y participar en la redacción de los Capítulos II y III, reconocí la responsabilidad de recoger y representar con honestidad las respuestas de los entrevistados, sin manipular ni omitir información que pudiera sesgar el análisis de necesidades del proyecto.<br>
        <b>Verona Flores, Ítalo Sebastián:</b> Al desarrollar el As-Is Scenario Mapping del Capítulo II, reconocí la responsabilidad de representar fielmente las fases, acciones y emociones reales de huéspedes y personal del hotel, evitando sesgos que distorsionaran su experiencia actual y afectaran las decisiones de diseño posteriores.<br>
        <b>Sulca, Piero:</b> Al estructurar y automatizar la generación del informe (numeración de capítulos y script de build), asumí la responsabilidad profesional de mantener la trazabilidad y coherencia del entregable grupal, evitando inconsistencias que afectaran la evaluación del proyecto.<br>
        <b>Galindo Manuel, Alejandro:</b> Al construir el Impact Mapping y el To-Be Scenario Mapping del Capítulo III, reconocí la responsabilidad de traducir fielmente las necesidades identificadas en los segmentos de huéspedes y hoteles en acciones concretas del Product Backlog, sin distorsionar las prioridades reales del negocio.<br><br>
        <b>AV2<br>
        Bonifacio Jaramillo, Samuel Jesus:</b> <br> Al escribir las pruebas de la entidad de pagos del backend (commit <code>92c2137</code>) y documentarlas en el Capítulo VI (commits <code>9d1c713</code>, <code>18b76ac</code> y <code>4883b18</code> del informe), asumí la responsabilidad de reportar solo resultados verificables: cada prueba descrita en el informe corresponde a código que otros pueden reproducir.<br>
        <b>Ponce Perales, Alberto Alejandro:</b> Al diseñar las entrevistas de validación del Capítulo VI y la planificación y el diseño de los experimentos del Capítulo VIII, asumí la responsabilidad de no presentar como resultados lo que todavía son supuestos: las líneas base de conversión y de tiempo por tarea figuran como supuestos de partida hasta medirlas. También definí reglas para que ningún usuario participe en dos experimentos sobre el mismo tema, para que ninguna variante oculte información al usuario y para que las entrevistas se graben solo con su consentimiento expreso.<br>
        <b>Verona Flores, Ítalo Sebastián:</b> Al completar los escenarios Gherkin de las pruebas BDD (commit <code>00f3c16</code>) y corregir las pruebas de integración (commit <code>8bdda14</code>), asumí la responsabilidad de que los criterios de aceptación escritos en lenguaje de negocio reflejen el comportamiento real del sistema y no una versión idealizada. También documenté las pruebas BDD y la integración continua en los Capítulos VI y VII (commits <code>c0ffcb2</code> y <code>a183580</code> del informe).<br>
        <b>Sulca, Piero:</b> Al construir el pipeline de integración continua del backend (commit <code>28af02f</code>) y corregir los paquetes vulnerables que detectó (commit <code>f875916</code>), asumí la responsabilidad profesional de que ningún cambio llegue a producción sin pasar controles de formato, seguridad de dependencias y pruebas, condicionando el despliegue en Render a ese resultado (commit <code>2eb6464</code>).<br>
        <b>Galindo Manuel, Alejandro:</b> Al escribir las pruebas unitarias de reservas (commit <code>ce59ee8</code>) y completar las historias de usuario restantes del backlog en el backend y el frontend (commits <code>d0def37</code> y <code>b742122</code>), asumí la responsabilidad de que las pruebas verifiquen las reglas de negocio de las reservas y no solo el caso exitoso. También aporté los diagramas de los pipelines de entrega y despliegue de las secciones 7.2 y 7.3 (commit <code>324a5d5</code> del informe).<br><br>
        <b>TB2<br>
        Bonifacio Jaramillo, Samuel Jesus:</b> Al redactar la Matriz de Evaluación Ética y de Impacto del Capítulo VIII, asumí la responsabilidad de revelar los riesgos abiertos del producto (accesibilidad del login, dependencias web sin corregir y términos sin publicar) y no solo sus beneficios. <!-- confirmar --><br>
        <b>Galindo Manuel, Alejandro Manuel:</b> Al organizar los Sprint Backlogs To-Be (8.3.3.1), asumí la responsabilidad de registrar como pendientes las tareas que no se han implementado, sin reportar avances que no tienen commits. <!-- confirmar --><br>
        <b>Ponce Perales, Alberto Alejandro:</b> Al actualizar los diagramas de los pipelines del Capítulo VII (commit <code>a8662c2</code> del informe), asumí la responsabilidad de que la documentación del ciclo de vida represente el proceso que el equipo realmente sigue antes de usarlo para liberar variantes experimentales. <!-- confirmar --><br>
        <b>Sulca Sanchez, Piero Angel:</b> Al ejecutar las pruebas del backend contra un contenedor MySQL (commit <code>87c74df</code>) y evitar que la prueba de concurrencia pasara en silencio (commit <code>ffaeb6b</code>), asumí la responsabilidad profesional de que un resultado en verde signifique que la verificación realmente se hizo.<br>
        <b>Verona Flores, Ítalo Sebastián:</b> Al diseñar las entrevistas de validación To-Be (8.3.4.1), asumí la responsabilidad de exigir consentimiento expreso antes de grabar, usar datos de prueba y permitir que cada participante retire su consentimiento. <!-- confirmar -->
      </td>
      <td>Como equipo concluimos que reconocer nuestras responsabilidades éticas y profesionales exige contrastar cada decisión de diseño e ingeniería con evidencia real recogida del público objetivo (entrevistas, as-is mapping, backlog), evitando que supuestos personales o presiones de tiempo distorsionen la representación de las necesidades de huéspedes y personal hotelero.<br><br>
        <b>AV2:</b> Concluimos que la responsabilidad profesional también se ejerce al documentar. Reportamos las brechas que encontramos (sin entrevistas de validación, sin analítica instalada, 25 errores de lint abiertos en el frontend y escasa revisión entre pares en GitHub) en lugar de ocultarlas, y condicionamos cada afirmación del informe a una evidencia verificable: ejecuciones de CI, mediciones de Lighthouse e historial de commits.<br><br>
        <b>TB2:</b> Concluimos que reconocer la responsabilidad profesional incluye declarar lo que no se hizo: los experimentos no se han ejecutado, y por ello el informe define el procedimiento y las protecciones para las personas sin presentar resultados.</td>
    </tr>
    <tr>
      <td width="25%"><b>4.c.2</b> Emite juicios informados considerando el impacto de las soluciones de ingeniería de software en contextos globales, económicos, ambientales y sociales</td>
      <td>
        <b>AV1<br>
        Bonifacio Jaramillo, Samuel Jesus:</b> <br> Aprendí a recolectar el feedback y las necesidades de un público objetivo. Identificar y convertir cada necesidad en un driver/requisito para el software a construir.<br>
        <b>Ponce Perales, Alberto Alejandro:</b> Las entrevistas realizadas a Staff y Clientes, junto con el análisis plasmado en los Capítulos II y III, me permitieron emitir juicios informados sobre cómo la falta de digitalización impacta económica y socialmente en la operación diaria de los hoteles pequeños y en la experiencia de sus huéspedes.<br>
        <b>Verona Flores, Ítalo Sebastián:</b> Analizar el escenario As-Is me permitió emitir juicios informados sobre el impacto social y operativo que la falta de digitalización genera en el personal hotelero, identificando puntos de fricción que justifican la propuesta de solución.<br>
        <b>Sulca, Piero:</b> Organizar la información del reporte conforme al esquema exigido me permitió valorar el impacto que una documentación clara y ordenada tiene en la comprensión del proyecto por parte de evaluadores y stakeholders.<br>
        <b>Galindo Manuel, Alejandro:</b> Definir y priorizar historias del Product Backlog me permitió emitir juicios informados sobre el impacto económico y operativo que cada funcionalidad tendría en los hoteles pequeños del segmento objetivo.<br><br>
        <b>AV2<br>
        Bonifacio Jaramillo, Samuel Jesus:</b> <br> Al probar el módulo de pagos, incluido el reembolso al cancelarse una reserva, valoré el impacto económico que un cobro o un reembolso incorrecto tendría sobre el hotel y sobre el huésped, lo que justifica probar esas reglas con más detalle que las demás.<br>
        <b>Ponce Perales, Alberto Alejandro:</b> Al calcular la escala de cada experimento (nivel de significancia, potencia estadística y efecto mínimo detectable) evalué el impacto de decidir con muestras insuficientes: un falso positivo llevaría a un hotel a adoptar un cambio que no mejora su operación, y un falso negativo haría que el equipo descartara una mejora útil. Por eso definí métricas de control que vigilan los daños colaterales de cada variante y limité el seguimiento a datos anónimos, en línea con la Ley N.º 29733 de Protección de Datos Personales.<br>
        <b>Verona Flores, Ítalo Sebastián:</b> Los escenarios de seguridad de las pruebas BDD, como el bloqueo temporal de la cuenta tras cinco intentos fallidos de inicio de sesión (US-02), me permitieron valorar el impacto social de proteger los datos de huéspedes y personal frente a accesos indebidos.<br>
        <b>Sulca, Piero:</b> La auditoría de dependencias que automatizamos detectó paquetes vulnerables en el backend. Corregirlos antes de producción me permitió valorar el impacto de la seguridad de la cadena de suministro sobre los datos de los hoteles y de sus huéspedes.<br>
        <b>Galindo Manuel, Alejandro:</b> Al incorporar la autenticación de dos factores y la aplicación de recepción en la aplicación móvil (commit <code>cda9496</code>), emití juicios informados sobre el equilibrio entre seguridad y facilidad de uso para el personal de recepción, que atiende con poco tiempo por huésped.<br><br>
        <b>TB2<br>
        Bonifacio Jaramillo, Samuel Jesus:</b> Al fijar en 8.4.1 las reglas de decisión antes de tener datos, valoré el impacto económico de adoptar una variante por un resultado casual o con una métrica de control deteriorada. <!-- confirmar --><br>
        <b>Galindo Manuel, Alejandro Manuel:</b> Al definir en 8.5.1 los escenarios de aprendizaje, incluido el caso en que la hipótesis no se confirme, valoré el impacto económico y operativo de insistir en una funcionalidad que no ayuda a los hoteles pequeños. <!-- confirmar --><br>
        <b>Ponce Perales, Alberto Alejandro:</b> Al revisar con los diagramas de despliegue el uso de infraestructura gratuita, valoré que el ahorro económico tiene como contraparte los arranques en frío y el procesamiento en proveedores extranjeros. <!-- confirmar --><br>
        <b>Sulca Sanchez, Piero Angel:</b> Al corregir los paquetes vulnerables que bloquearon el <em>pull request</em> #14 (commit <code>abbd1c8</code>) y agregar el escenario que rechaza reservas con llegada en el pasado (commit <code>e3e23ed</code>), valoré el impacto que una dependencia insegura o una reserva inválida tendría sobre los datos y la economía de hoteles y huéspedes.<br>
        <b>Verona Flores, Ítalo Sebastián:</b> Al preparar las tareas móviles y de entrevista de la experimentación (8.3.3.4 y 8.3.4.1), valoré el impacto social de medir el comportamiento de huéspedes y personal solo con los datos necesarios y sin evaluar a las personas. <!-- confirmar -->
      </td>
      <td>Como equipo concluimos que las soluciones de ingeniería de software que proponemos para SmartStay tienen un impacto económico directo en la rentabilidad de hoteles pequeños y medianos, y un impacto social en la calidad de vida laboral del personal hotelero y en la experiencia de los huéspedes, por lo que cada priorización del backlog debe sustentarse en evidencia recogida del público objetivo y no en suposiciones internas del equipo.<br><br>
        <b>AV2:</b> Diseñar los experimentos nos obligó a considerar el impacto de nuestras decisiones sobre las personas y sobre el negocio: ninguna variante oculta precios ni condiciones, los datos de seguimiento son mínimos y anónimos conforme a la Ley N.º 29733, la accesibilidad del login web (88 en Lighthouse) se trata como un asunto de inclusión y no solo de calidad, y operar sobre infraestructura gratuita ahorra costos al proyecto pero traslada esperas de arranque en frío a los primeros usuarios.<br><br>
        <b>TB2:</b> La Matriz de Evaluación Ética y de Impacto nos permitió juzgar la solución en sus dimensiones de seguridad, inclusión, sociedad, economía, ambiente y contexto global, y convertir cada riesgo en una acción de diseño. Las decisiones sobre las variantes quedan condicionadas a evidencia medida y a métricas que vigilan el daño.</td>
    </tr>
  </tbody>
</table>

---

<div style="page-break-after: always;"></div>

# Capítulo I: Introducción

## 1.1. Startup Profile

### 1.1.1. Descripción de la Startup

La startup Movildev, con su producto SmartStay, surge con el objetivo de transformar la gestión hotelera mediante el uso de tecnologías digitales e Internet of Things (IoT). Nuestra propuesta integra en una sola solución la administración de huéspedes, control de habitaciones y servicios mediante una API REST con arquitectura de monolito modular, organizada en contextos delimitados (bounded contexts) bajo principios de DDD, y conectividad constante.

A diferencia de soluciones tradicionales, SmartStay se enfoca en una experiencia móvil robusta, ofreciendo una aplicación móvil multiplataforma desarrollada en Flutter, con experiencias diferenciadas para la gestión operativa del personal y para el autoservicio y confort del huésped. A través de estas interfaces, el hotel puede optimizar recursos y, al mismo tiempo, ofrecer experiencias personalizadas y automatizadas que elevan el estándar de hospitalidad.

Entre sus principales características destacan:

- **Gestión de Acceso Digital:** Registro automático y control de acceso a habitaciones desde dispositivos móviles.
- **Control de Entorno IoT:** Monitoreo y ajuste de temperatura, iluminación y consumo energético de forma remota.
- **Servicios Personalizados:** Integración de room service y programación de limpieza con notificaciones en tiempo real.
- **Optimización Operativa:** Tableros de estado para identificación inmediata de habitaciones libres o en mantenimiento.

### 1.1.2. Perfiles de integrantes del equipo

<table border>
  <thead>
    <tr>
      <th>Foto</th>
      <th>Nombre completo</th>
      <th>Código</th>
      <th>Carrera</th>
      <th>Habilidades técnicas</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center" valign="middle">
       <img src="assets/chapter-1/members/samuel-bonifacio-jaramillo.png" alt="Bonifacio Jaramillo Samuel Jesus" width="300">
      </td>
      <td>Bonifacio Jaramillo Samuel Jesus</td>
      <td>u202317269</td>
      <td>Ingeniería de Software</td>
      <td>Soy Desarrollador full stack orientado a soluciones de IA. Amplia experiencia en pipelines automatizados y experimentos con LLMs. Actualmente desarrollando workflows inteligentes.</td>
    </tr>
    <tr>
      <td align="center" valign="middle">
       <img src="assets/chapter-1/members/FotoAlberto.png" alt="Ponce Perales Alberto Alejandro" width="300">
      </td>
      <td>Ponce Perales, Alberto Alejandro</td>
      <td>u202320684</td>
      <td>Ingeniería de Software</td>
      <td>Estudiante de la carrera de Ingeniería de Software en la UPC. Actualmente cuento con conocimientos en lenguajes de programación como C++ y manejo de Java. Considero que mis mayores virtudes son: la responsabilidad, capacidad de adaptarme, trabajar en equipo y la resiliencia.</td>
    </tr>
    <tr>
      <td align="center" valign="middle">
       <img src="assets/chapter-1/members/italo-verona.jpg" alt="Sulca Sanchez Piero Angel" width="300">
      </td>
      <td>Verona Flores, Ítalo Sebastián</td>
      <td>u20221e617</td>
      <td>Ingeniería de Software</td>
      <td> Estudiante de Ingeniería de Software en la UPC, con conocimientos en desarrollo Full Stack, programación, bases de datos y diseño de aplicaciones. Cuento con experiencia en proyectos académicos utilizando tecnologías como C#, Java, JavaScript, TypeScript, Angular, Vue.js, Flutter y Kotlin. Me interesa especialmente el desarrollo de soluciones de software, la arquitectura de sistemas y el trabajo colaborativo. </td>
    </tr>
    <tr>
      <td align="center" valign="middle">
       <img src="assets/chapter-1/members/piero-sulca.jpg" alt="Sulca Sanchez Piero Angel" width="300">
      </td>
      <td>Sulca Sanchez, Piero Angel</td>
      <td>u202423711</td>
      <td>Ingeniería de Software</td>
      <td>Curso la carrera de Ingeniería de Software y tengo experiencia en desarrollo web trabajando con equipos pequeños. Me apasiona el Front End, sobre todo cuando hay espacio para el diseño creativo: interfaces 3D, animaciones, productos que se ven y se sienten distintos. En el equipo puedo aportar en levantamiento de requerimientos, diseño de interfaces, desarrollo web con React y TypeScript, diseño de bases de datos. En el equipo aporto organización y colaboración. </td>
    </tr>
    <tr>
      <td align="center" valign="middle">
       <img src="assets/chapter-1/members/alejandro-galindo.jpg" alt="Galindo Montero Alejandro Manuel" width="300">
      </td>
      <td>Galindo Manuel, Alejandro</td>
      <td>u202321264</td>
      <td>Ingeniería de Software</td>
      <td>Mi nombre es Alejandro Manuel Galindo Montero, tengo 22 años y curso la carrera de Ingeniería de Software. Me considero una persona creativa y responsable, y en mis tiempos libres me gusta aprender cosas nuevas. Cuento con conocimientos en desarrollo web y móvil, además de experiencia en desarrollo full stack con C#, Java, TypeScript y Flutter. En este proyecto apoyaré con todos los conocimientos que he adquirido en los últimos años. </td>
    </tr>
  </tbody>
</table>

---

## 1.2. Solution Profile

### 1.2.1. Antecedentes y problemática

**Who? (¿Quiénes?)** El problema afecta al Staff Operativo (limpieza, administración, mantenimiento y recepción) y a los huéspedes que buscan autonomía. El Staff Operativo depende de procesos manuales que fragmentan la comunicación interna. Los huéspedes, por su parte, enfrentan una experiencia desconectada que limita su control sobre el entorno de la habitación y la interacción con los servicios del hotel.

**What? (¿Qué?)** El problema central es la nula movilidad y falta de integración digital en la gestión hotelera integral. Esto se traduce en una dependencia de terminales fijas, control ineficiente de habitaciones por falta de datos en tiempo real (IoT), y una experiencia del huésped desconectada de los servicios del hotel.

**Where? (¿Dónde?)** Ocurre en hoteles de tamaño mediano a grande, donde la complejidad operativa y el volumen de huéspedes hacen que los procesos manuales sean ineficientes. La falta de movilidad afecta tanto a las áreas de servicio como a las habitaciones, generando cuellos de botella en la gestión diaria.

**When? (¿Cuándo?)** Ocurre de manera continua las 24 horas. La ineficiencia se agudiza en momentos críticos como los procesos de check-in/check-out, horas pico de solicitudes de servicios, y temporadas de alta ocupación donde la respuesta inmediata es vital para la satisfacción.

**Why? (¿Por qué?)** Se debe a la dependencia de sistemas tradicionales (Legacy Systems) que no permiten la interoperabilidad. Existe una carencia de una arquitectura de software moderna que integre servicios RESTful con tecnología IoT, impidiendo el monitoreo de recursos y la personalización del confort del huésped de forma remota y automatizada.

**How? (¿Cómo?)** La falta de una solución móvil integrada genera ineficiencias operativas, pérdida de productividad y una experiencia del huésped fragmentada. El personal del hotel no puede acceder a información en tiempo real ni gestionar las habitaciones de manera eficiente, mientras que los huéspedes no pueden controlar su entorno ni interactuar con los servicios del hotel desde sus dispositivos móviles.

**How Much? (¿Cuánto?)** La ineficiencia genera una pérdida estimada del 15-20% en la productividad operativa y un aumento innecesario en los costos de suministros y energía por falta de monitoreo. Además, la baja calificación en la experiencia de usuario (User Experience) se traduce en una disminución de la lealtad del cliente y una pérdida de competitividad frente a hoteles tecnológicamente avanzados.

### 1.2.2. Lean UX Process

#### 1.2.2.1. Lean UX Problem Statements

**Problem Statement: Optimización de la Gestión Operativa y Experiencia del Huésped**

El equipo de SmartStay identificó que los hoteles boutique y de pequeña escala operan con sistemas fragmentados o manuales, lo que se refleja en:

- Horarios de check-in/check-out rígidos y con colas en recepción.
- Incapacidad de controlar el entorno de la habitación (luz, temperatura, electrodomésticos) desde el celular del huésped.
- Dificultad del personal operativo para obtener visibilidad en tiempo real de habitaciones ocupadas, disponibles y en mantenimiento.
- Falta de integración entre la reserva, la llegada física del huésped y la automatización de la habitación.

Estos factores impactan directamente en la percepción de calidad del hotel, en los tiempos operativos del personal y en el costo operativo por habitación.

---

#### 1.2.2.2. Lean UX Assumptions

El equipo plantea las siguientes suposiciones iniciales para validar con los usuarios reales del sistema:

1. **El huésped prioriza el control del entorno de la habitación** (luz, temperatura, entretenimiento) sobre otras funcionalidades menores.
2. **El personal operativo necesita visibilidad en tiempo real de habitaciones remotas** antes de iniciar tareas de limpieza o mantenimiento.
3. **La identificación y control de acceso digital reduce los tiempos de espera en el check-in** y elimina colas en recepción.
4. **La integración de un módulo IoT simplifica la operación del hotel** sin requerir infraestructura adicional costosa.
5. **Un sistema basado en roles permite aislar la información del huésped del personal** sin comprometer la seguridad ni la experiencia del usuario.

Estas suposiciones serán validadas o refutadas mediante entrevistas, prototipos y experimentos de uso durante el desarrollo del proyecto.

---

#### 1.2.2.3. Lean UX Hypothesis Statements

Para cada suposición planteamos una hipótesis comprobable:

- **H1.** Si ofrecemos control de habitación vía móvil (luz, temperatura, puerta), entonces la satisfacción del huésped aumenta al menos un 20% respecto a hoteles sin esa funcionalidad.
- **H2.** Si el personal operativo usa una aplicación móvil con estado en tiempo real de habitaciones, entonces la productividad en limpieza y asignación de tareas mejora al menos un 15%.
- **H3.** Si implementamos check-in digital y control de acceso (acceso a habitación mediante app), entonces el tiempo promedio de check-in se reduce al menos un 40%.
- **H4.** Si integramos un gateway IoT de bajo costo con la solución SmartStay, entonces el hotel puede ofrecer los beneficios de automatización sin invertir en sistemas POS/PMS tradicionales de adaptación costosa.

---

#### 1.2.2.4. Lean UX Canvas

![Lean UX Canvas](assets/chapter-1/lean-ux/lean-ux-canvas.png)

---

## 1.3. Segmentos objetivo

SmartStay apunta a dos segmentos principales:

### Segmento 1 — Staff Operativo de Hoteles

- **Quiénes:** Recepcionistas, jefes de housekeeping, personal de mantenimiento, gerentes de operación.
- **Necesidades:** Visibilidad de habitaciones, asignación rápida de tareas, control de accesos, reportes de consumo energético y estado de IoT.
- **Propuesta de valor:** Reducción de tiempos de operación y mejor coordinación del personal.

### Segmento 2 — Huéspedes de Hoteles Boutique

- **Quiénes:** Viajeros nacionales e internacionales que reservan en hoteles boutique y pequeños.
- **Necesidades:** Check-in sin colas, control de su habitación desde el celular, facilidad de comunicación con el hotel, personalización de servicios.
- **Propuesta de valor:** Experiencia moderna, sin fricción, con control total de su estancia.

---

<div style="page-break-after: always;"></div>

# Capítulo II: Requirements Elicitation & Analysis

## 2.1. Competidores

El mercado de soluciones para gestión hotelera presenta diversos actores. Sin embargo, la mayoría se centra en interfaces web, dejando un vacío en la experiencia móvil fluida e integrada con dispositivos físicos (IoT) que Smart Stay busca cubrir.

### 2.1.1. Análisis competitivo

<table border="1" cellpadding="10" cellspacing="0" style="width: 100%; border-collapse: collapse; font-family: Segoe UI, Arial, sans-serif; font-size: 13px; border: 1px solid #000;">
  <thead>
    <tr>
      <th style="text-align: left; width: 15%; border: 1px solid #000;">¿Por qué llevar a cabo este análisis?</th>
      <th colspan="4" style="text-align: left; border: 1px solid #000;">El objetivo es identificar las brechas tecnológicas en la oferta actual de gestión hotelera para diferenciar a Smart Stay mediante una experiencia móvil nativa e integración IoT dirigida a hoteles boutique en LATAM.</th>
    </tr>
    <tr style="text-align: center;">
      <th style="border: 1px solid #000;">Categoría / Aspecto</th>
      <th style="border: 1px solid #000;"><strong>Smart Stay</strong><br><img src="assets/chapter-2/competitors/smartstay-logo.png" alt="Smart Stay" width="100"></th>
      <th style="border: 1px solid #000;"><strong>Oracle Hospitality</strong><br><img src="assets/chapter-2/competitors/oracle-hospitality-logo.png" alt="Oracle" width="100"></th>
      <th style="border: 1px solid #000;"><strong>Room Raccoon</strong><br><img src="assets/chapter-2/competitors/room-raccoon-logo.jpeg" alt="Room Raccoon" width="100"></th>
      <th style="border: 1px solid #000;"><strong>Sistemas Manuales</strong><br><img src="assets/chapter-2/competitors/manual-systems.jpg" alt="Sistemas Manuales" width="100"></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td colspan="5" style="font-weight: bold; border: 1px solid #000; letter-spacing: 1px;">PERFIL</td>
    </tr>
    <tr>
      <td style="border: 1px solid #000;"><strong>Overview</strong></td>
      <td style="border: 1px solid #000;">Plataforma de gestión hotelera con enfoque en hoteles boutique, integrando IoT y una experiencia móvil nativa para el huésped.</td>
      <td style="border: 1px solid #000;">Soluciones globales y robustas (PMS/OPERA) diseñadas para la gestión de grandes cadenas hoteleras internacionales.</td>
      <td style="border: 1px solid #000;">SaaS en la nube todo-en-uno (PMS, Channel Manager) intuitivo, orientado a hoteles pequeños e independientes.</td>
      <td style="border: 1px solid #000;">Sistemas tradicionales basados en herramientas físicas o digitales básicas como Excel y registros en papel.</td>
    </tr>
    <tr>
      <td style="border: 1px solid #000;"><strong>Ventaja competitiva</strong><br><small>¿Qué valor ofrece a los clientes?</small></td>
      <td style="border: 1px solid #000;">Control total del entorno de la habitación y personalización profunda desde una <strong>aplicación móvil nativa</strong>.</td>
      <td style="border: 1px solid #000;">Reconocimiento de marca global, alta confiabilidad y cumplimiento de estándares para operaciones a gran escala.</td>
      <td style="border: 1px solid #000;">Facilidad de implementación, soporte técnico valorado y una interfaz puramente web simplificada.</td>
      <td style="border: 1px solid #000;">Costo de adquisición nulo y flexibilidad operativa total al no depender de infraestructura de software especializada.</td>
    </tr>
    <tr>
      <td colspan="5" style="font-weight: bold; border: 1px solid #000; letter-spacing: 1px;">PERFIL DE MARKETING</td>
    </tr>
    <tr>
      <td style="border: 1px solid #000;"><strong>Mercado objetivo</strong></td>
      <td style="border: 1px solid #000;">Hoteles boutique y medianos en crecimiento en Latinoamérica que buscan diferenciación tecnológica.</td>
      <td style="border: 1px solid #000;">Grandes cadenas hoteleras transnacionales y resorts de lujo con procesos operativos complejos.</td>
      <td style="border: 1px solid #000;">Pequeños hoteles, hostales, Bed & Breakfasts y apartamentos turísticos de gestión independiente.</td>
      <td style="border: 1px solid #000;">Micro-hoteles o establecimientos con baja madurez tecnológica que no han iniciado su transformación digital.</td>
    </tr>
    <tr>
      <td style="border: 1px solid #000;"><strong>Estrategias de marketing</strong></td>
      <td style="border: 1px solid #000;">Posicionamiento basado en la modernización, eficiencia operativa móvil y la "Experiencia del Huésped 4.0".</td>
      <td style="border: 1px solid #000;">Ventas corporativas directas (B2B), branding global y presencia en las principales conferencias del sector.</td>
      <td style="border: 1px solid #000;">Marketing digital enfocado en SEO/SEM, resaltando la facilidad de uso y las reseñas positivas de usuarios.</td>
      <td style="border: 1px solid #000;">Inexistente; la adopción se da por costumbre o falta de conocimiento de alternativas digitales.</td>
    </tr>
    <tr>
      <td colspan="5" style="font-weight: bold; border: 1px solid #000; letter-spacing: 1px;">PERFIL DE PRODUCTO</td>
    </tr>
    <tr>
      <td style="border: 1px solid #000;"><strong>Productos & Servicios</strong></td>
      <td style="border: 1px solid #000;">PMS, Channel Manager, Motor de Reservas y <strong>aplicaciones móviles</strong> para huéspedes y personal con control IoT.</td>
      <td style="border: 1px solid #000;">Suite OPERA Cloud (PMS, Ventas, POS) con reportes avanzados e integraciones extensas.</td>
      <td style="border: 1px solid #000;">Plataforma unificada que incluye PMS, Channel Manager, sistema de pagos y gestión de limpieza (Housekeeping).</td>
      <td style="border: 1px solid #000;">Plantillas de hojas de cálculo, libros de registro físico y calendarios manuales.</td>
    </tr>
    <tr>
      <td style="border: 1px solid #000;"><strong>Precios & Costos</strong></td>
      <td style="border: 1px solid #000;">Modelo SaaS por suscripción mensual escalable + inversión inicial en hardware para los dispositivos IoT.</td>
      <td style="border: 1px solid #000;">Licenciamiento de nivel empresarial con costos elevados de implementación, soporte y mantenimiento especializado.</td>
      <td style="border: 1px solid #000;">Esquema de suscripción mensual transparente y accesible, basado principalmente en el número de habitaciones.</td>
      <td style="border: 1px solid #000;">Gratuito o limitado al costo de licencias básicas de software de oficina.</td>
    </tr>
    <tr>
      <td style="border: 1px solid #000;"><strong>Canales de distribución</strong><br><small>(Web y/o Móvil)</small></td>
      <td style="border: 1px solid #000;">Plataforma en la nube y <strong>aplicaciones móviles nativas</strong> (Android/iOS) y multiplataforma.</td>
      <td style="border: 1px solid #000;">Aplicación web basada en la nube optimizada para terminales de escritorio en estaciones de trabajo.</td>
      <td style="border: 1px solid #000;">Interfaz web accesible desde navegadores a través de cualquier dispositivo con conexión a internet.</td>
      <td style="border: 1px solid #000;">Offline; requiere presencia física para la manipulación y consulta de registros.</td>
    </tr>
    <tr style="text-align: center;">
      <td colspan="5" style="font-weight: bold; border: 1px solid #000; letter-spacing: 1px;">ANÁLISIS SWOT</td>
    </tr>
    <tr>
      <td style="border: 1px solid #000;"><strong>Fortalezas</strong></td>
      <td style="border: 1px solid #000;">Propuesta de valor única con IoT y enfoque en <strong>desarrollo móvil nativo</strong>.</td>
      <td style="border: 1px solid #000;">Líder indiscutible del mercado con un producto altamente robusto y escalable.</td>
      <td style="border: 1px solid #000;">Proceso de configuración rápido y excelente reputación en el segmento PYME.</td>
      <td style="border: 1px solid #000;">Simplicidad absoluta sin necesidad de capacitación técnica para el personal.</td>
    </tr>
    <tr>
      <td style="border: 1px solid #000;"><strong>Debilidades</strong></td>
      <td style="border: 1px solid #000;">Marca nueva en el mercado; requiere educación del cliente sobre la instalación de hardware físico.</td>
      <td style="border: 1px solid #000;">Interfaz de usuario compleja y costos de entrada prohibitivos para hoteles locales pequeños.</td>
      <td style="border: 1px solid #000;">Funcionalidades limitadas para la gestión de dispositivos físicos y hardware en tiempo real.</td>
      <td style="border: 1px solid #000;">Propenso a errores humanos críticos, nula capacidad de escala y falta de conectividad online.</td>
    </tr>
    <tr>
      <td style="border: 1px solid #000;"><strong>Oportunidades</strong></td>
      <td style="border: 1px solid #000;">Alta demanda de soluciones sin contacto (contactless) y experiencias digitales personalizadas.</td>
      <td style="border: 1px solid #000;">Migración de su extensa base de clientes antiguos hacia infraestructuras modernas en la nube.</td>
      <td style="border: 1px solid #000;">Expansión hacia mercados emergentes mediante la adición de módulos de gestión simplificados.</td>
      <td style="border: 1px solid #000;">La necesidad obligatoria de digitalización representa el punto de partida para adoptar software básico.</td>
    </tr>
    <tr>
      <td style="border: 1px solid #000;"><strong>Amenazas</strong></td>
      <td style="border: 1px solid #000;">Competidores establecidos desarrollando módulos móviles básicos para competir en el mismo nicho.</td>
      <td style="border: 1px solid #000;">Surgimiento de startups ágiles que ofrecen soluciones especializadas a una fracción del costo.</td>
      <td style="border: 1px solid #000;">Saturación del mercado de PMS básicos y guerra de precios entre proveedores SaaS.</td>
      <td style="border: 1px solid #000;">Cualquier solución de software gratuita o de bajo costo representa una amenaza existencial para este método.</td>
    </tr>
  </tbody>
</table>

### 2.1.2. Estrategias y tácticas frente a competidores

Para posicionarse de forma efectiva frente a la competencia, **Smart Stay** implementará las siguientes estrategias:

#### Estrategias

1. **Diferenciación Tecnológica**: Integrar la gestión hotelera con IoT de manera completa, algo que los competidores actuales aún no ofrecen de forma integral.
2. **Enfoque en nicho**: Dirigirnos específicamente a hoteles boutique y pequeños (20-100 habitaciones), un segmento que los grandes como Oracle o Amadeus suelen dejar de lado.
3. **Modelo de suscripción accesible**: Precios escalables según el número de habitaciones, lo que nos permite competir contra soluciones caras sin sacrificar ninguna funcionalidad.
4. **Soporte local y en español**: Ofrecer un acompañamiento cercano y personalizado que facilita la adopción, marcando una gran diferencia frente a competidores extranjeros.
5. **Valor medible**: Compromiso claro de reducir los costos operativos entre un 10-20%.

#### Tácticas

- **Programa piloto** con hoteles boutique de Lima para generar casos de éxito reales y testimonios auténticos.
- **Alianzas estratégicas** con gremios turísticos (como FEDECATUR) para acelerar la adopción en el sector.
- **Capacitación continua** para el personal hotelero, ayudando a reducir la resistencia al cambio.
- **Marketing digital enfocado en ROI**: Mostrar comparativas claras de costos y beneficios frente a los sistemas tradicionales.
- **Integraciones rápidas** con los PMS existentes para facilitar la migración y minimizar fricciones.
- **Atención postventa 24/7** como una ventaja competitiva clave frente a otras startups con soporte limitado.

## 2.2. Entrevistas

Con el objetivo de profundizar en las necesidades y expectativas de los segmentos objetivos, se realizaron entrevistas semiestructuradas a administradores de hoteles boutique y a huéspedes. Esta información cualitativa sirvió como base para identificar problemáticas actuales y orientar la definición de requisitos del sistema.

### 2.2.1. Diseño de entrevistas

### Entrevista – Segmento 1: Staff Operativo

1. ¿Cómo te llamas y qué cargo ocupas en el hotel?
2. ¿En qué distrito o ciudad se encuentra el hotel?
3. ¿Cuántas habitaciones y personal gestionan aproximadamente?
4. ¿Podrías contarme cómo es un día típico de trabajo administrando el hotel?
5. ¿Qué tan seguido deben gestionar procesos como reservas, check-in/check-out o facturación?
6. ¿Cómo suelen organizar actualmente la gestión de reservas y pagos?
7. ¿Han tenido dificultades con sobrerreservas, disponibilidad de habitaciones o errores de facturación?
8. ¿Qué dispositivos usas con mayor frecuencia para gestionar el hotel?
9. ¿Qué aplicaciones o sistemas usas actualmente en tu día a día para el manejo del hotel?
10. ¿Has tenido alguna dificultad o experiencia negativa al usarlas?
11. ¿Qué te motivaría a adoptar una nueva herramienta digital para centralizar reservas, pagos y tareas del personal?
12. Si una herramienta digital lograra optimizar tus operaciones y reducir tus costos, ¿cómo valorarías invertir en una suscripción mensual para acceder a ella?
13. ¿Cuáles son tus principales preocupaciones respecto a la gestión del hotel?

### Entrevista – Segmento 2: Huéspedes de Hoteles

1. ¿Cómo te llamas y con qué frecuencia viajas por turismo o trabajo?
2. ¿Qué tipo de hotel sueles elegir (boutique, cadena internacional, Airbnb, etc.) y por qué?
3. ¿Qué valoras más en un hotel: ubicación, precio, comodidad o servicios digitales?
4. ¿Cómo fue tu última experiencia de check-in y check-out? ¿Qué mejorarías?
5. ¿Qué tan importante es para ti poder personalizar tu habitación (temperatura, luz, limpieza, room service) desde tu celular u otro dispositivo tecnológico?
6. ¿Qué servicios digitales utilizas más durante tu estadía en un hotel (WiFi, app del hotel, WhatsApp, smart TV, llaves digitales)?
7. ¿Has tenido experiencias negativas con la gestión del hotel (esperas largas, problemas con el servicio, falta de personalización)?
8. ¿Qué opinas de un sistema que te permita hacer check-in sin pasar por recepción y controlar tu habitación desde una app?
9. ¿Estarías dispuesto a pagar un poco más por un hotel que ofrezca experiencias digitales y personalización avanzada? ¿Cuánto aproximadamente?
10. ¿Qué tanto influyen las reseñas digitales y la reputación online en tu decisión de reservar un hotel?
11. Si un hotel ofreciera un servicio totalmente digitalizado, ¿qué expectativa tendrías respecto al trato humano? ¿Lo consideras un valor agregado o no es necesario?
12. ¿Qué recomendarías para que la experiencia digital en un hotel sea cómoda y no complicada para los huéspedes?

### 2.2.2. Registro de entrevistas

### Entrevista – Segmento 1: Administradores de Hoteles Boutique y Pequeños

#### Entrevista 1

Datos del entrevistado:

**Nombre completo:** Adrian Saavedra Angulo

**Edad:** 34 años

**Ciudad:** Tarapoto

**Duración:** 8:07 minutos

**Evidencia:** ![adrian entrevistado](assets/chapter-2/interviews/staff-01-adrian-saavedra.jpg)

**Resumen de la entrevista**

Adrián administra un hotel de 12 habitaciones en Tarapoto con un equipo de 6 personas. Su rutina diaria incluye revisar reservas, coordinar limpieza, organizar recojos y responder a nuevas solicitudes. Los procesos de reservas y facturación son constantes por el alto movimiento del negocio.
Aunque cuentan con un sistema propio, han tenido problemas de sobreventa porque no se sincroniza con todas las plataformas, lo que obliga a actualizaciones manuales y genera errores. Adrián estaría motivado a usar una herramienta que centralice la gestión y se integre con plataformas externas, siempre que el costo de suscripción sea razonable.

**URL del video:** <https://tinyurl.com/ywcf7dpk>

---

#### Entrevista 2

Datos del entrevistado:

**Nombre completo:** Monica Hernandez Vela

**Edad:** 33 años

**Ciudad:** Tarapoto

**Duración:** 5:53 minutos

**Evidencia:** ![monica entrevistada](assets/chapter-2/interviews/staff-02-monica-hernandez.jpg)

**URL del video:** <https://tinyurl.com/59zmmrjb>
**Resumen de la entrevista**

Mónica administra un hotel de 12 habitaciones en Tarapoto con un equipo de 4 personas. Su rutina diaria incluye organizar los desayunos, coordinar la limpieza, asignar habitaciones, atender a los turistas y revisar constantemente las reservas. Utiliza un sistema propio a través de la página web del hotel, gestionado principalmente desde laptops y computadoras, y se comunica con su personal mediante WhatsApp.
Ha tenido dificultades con el uso del sistema actual y señala que le motivaría adoptar una herramienta digital que centralice la gestión de reservas y operaciones, siempre que pueda adaptarse a las características de su hotel. Considera razonable pagar una suscripción mensual si contribuye a mejorar los servicios del establecimiento.

---

#### Entrevista 3

Datos del entrevistado:
**Nombre completo:** Alejandra Beltrán Diaz

**Edad:** 23 años

**Ciudad:** Tarapoto

**Duración:** 4:11 minutos

**Evidencia:** ![entrevista alejandra](assets/chapter-2/interviews/staff-03-alejandra-beltran.jpg)

**URL del video:** <https://tinyurl.com/2p9n2kmb>

**Resumen de la entrevista**

Valeria Alejandra administra un hotel de 19 habitaciones junto a un equipo de 5 personas. Su día típico comienza organizando al personal de limpieza, revisando las reservas recibidas por WhatsApp y luego trasladándolas a un archivo Excel para llevar el control. Su principal herramienta es este archivo, aunque reconoce que no siempre guarda correctamente la información, lo que ha ocasionado problemas con reservas perdidas.
También ha tenido experiencias negativas con WhatsApp, ya que a veces resulta difícil ubicar las reservas registradas en la aplicación. Para ella, un sistema ideal de gestión debería incluir notificaciones automáticas que recuerden las reservas del día. Valeria considera que pagar una suscripción mensual sería una buena opción si la herramienta realmente simplifica las labores administrativas del hotel.

---

### Entrevista – Segmento 2: Huéspedes de Hoteles Boutique

#### Entrevista 1

Datos del entrevistado:

**Nombre completo:** Diego Michael Segura Martínez

**Edad:** 25 años

**Distrito:** Santa Anita – Lima Metropolitana

**Duración:** 5:34 minutos

**Evidencia:** ![entrevista_alexander](assets/chapter-2/interviews/guest-01-diego-segura.png)

**URL del video:** <https://tinyurl.com/me55rvnx>

**Resumen de la entrevista**

Diego suele hospedarse en hoteles cuando viaja, principalmente con su pareja y en menor medida con su familia. Prefiere hoteles cómodos, con privacidad y buena experiencia. Valora la comodidad y los servicios digitales que simplifiquen su estadía.
Su principal frustración son las esperas en recepción y la falta de personalización. Le atrae la idea de un sistema digital que permita check-in/check-out sin filas y control de la habitación desde el celular (luz, temperatura, room service).
Utiliza principalmente WiFi y Smart TV, pero estaría dispuesto a usar una app centralizada. Confía en las reseñas digitales para tomar decisiones y estaría dispuesto a pagar entre 10% y 15% más por un hotel con experiencias digitales avanzadas.
Considera que el trato humano sigue siendo un valor agregado, aunque la digitalización es clave. Recomienda que los sistemas sean fáciles de usar y que cada hotel cuente con una página clara con descripción completa y disponibilidad de habitaciones en tiempo real.

---

#### Entrevista 2

Datos del entrevistado:

**Nombre completo:** Juan Salcedo

**Edad:** 44 años

**Distrito:** San Borja – Lima Metropolitana

**Duración:** 6:11 minutos

**Nombre:** Juan Salcedo  
**Edad:** 44 años  
**Distrito:** San Borja

**Evidencia:** ![Screenshot](assets/chapter-2/interviews/guest-02-juan-salcedo.png)

**URL del video:** <https://tinyurl.com/3mv3ytt5>

**Resumen de la entrevista**

Juan viaja por trabajo cada 1-2 meses y prefiere alojamientos cómodos, autónomos y con buena conectividad, optando principalmente por Airbnb y, en menor medida, por hoteles. Valora especialmente la ubicación céntrica, el Wi-Fi de calidad y la facilidad tecnológica. Considera que los horarios estrictos de check-in y check-out son una gran limitación, y aunque nunca ha usado una habitación totalmente “smart”, le interesa la idea, aunque cree que aún no está bien implementada en Perú. No pagaría más por funciones digitales avanzadas, ya que las asocia con un público más joven. Usa Wi-Fi como servicio indispensable, junto con laptop y smartphone, y ha tenido experiencias negativas relacionadas con demoras en la atención y falta de limpieza, además de percibir una falta de personalización en el servicio. Recomienda priorizar la mejora del Wi-Fi (fibra óptica) y mantener una atención eficiente, considerando que la digitalización debe complementar, pero no reemplazar, el buen trato humano.

---

#### Entrevista 3

Datos del entrevistado:

**Nombre completo:** Tadeo Loja Beloglio

**Edad:** 22 años

**Distrito:** Santiago de Surco – Lima Metropolitana

**Duración:** 7:21 minutos

**Evidencia:** ![Screenshot](assets/chapter-2/interviews/guest-03-tadeo-loja.png)

**URL del video:** <https://tinyurl.com/3ztyph92>

**Resumen de la entrevista**

Tadeo viaja por turismo una vez al año y suele elegir hoteles de cadenas internacionales porque le ofrecen mayor confianza y calidad de servicio, aunque también considera opciones boutique si el precio es conveniente. Lo que más valora es el precio y la comodidad, seguido de la ubicación. Su última experiencia de check-in fue lenta, mientras que el check-out resultó rápido, por lo que cree que ambos procesos deberían digitalizarse.

No considera esencial la personalización de la habitación, pero sí cómodo poder controlar luz y temperatura desde el celular. Durante sus estadías utiliza principalmente el WiFi y la smart TV, y le gustaría contar con llaves digitales.

Entre los problemas que ha tenido destacan las largas esperas en recepción y la falta de coordinación en la limpieza. Considera muy práctico un sistema de check-in digital y control de la habitación mediante una app, y estaría dispuesto a pagar hasta un 5% más por ello siempre que mejore la experiencia.

Las reseñas digitales influyen en un 70% en su decisión de reserva. Para él, el trato humano sigue siendo un valor agregado incluso en un hotel digitalizado, y recomienda que la experiencia digital se concentre en una app única, sencilla y con asistencia rápida.

### 2.2.3. Análisis de entrevistas

En esta sección se presenta un análisis detallado por cada segmento objetivo, identificando con sustento estadístico (porcentajes) todas las características objetivas y subjetivas que representan los aspectos más comunes de cada segmento, necesarios para la construcción de los arquetipos. La información se basa en las entrevistas registradas y sus respectivos resúmenes, respaldada por fuentes académicas y de la industria.

**Segmento 1: Administradores de Hoteles Boutique y Pequeños**

**Características Demográficas**

**Perfil de Edad y Ubicación**
Los administradores entrevistados presentan una edad promedio de **30.0 años**, con un rango que va desde los 23 hasta los 34 años.
![Perfil de edad de administradores — boxplot](assets/chapter-2/analysis/staff-01-perfil-edad-boxplot.png)
El **100%** de los entrevistados se ubican en Tarapoto, lo que indica una concentración geográfica específica en esta región turística del Perú. Este hallazgo se alinea con las tendencias nacionales, ya que según _Statista Market Forecast (2025)_, Peru ha experimentado un crecimiento significativo en el mercado hotelero, posicionándose como un actor clave en la industria hotelera latinoamericana.
![Concentración geográfica: 100% en Tarapoto](assets/chapter-2/analysis/staff-02-concentracion-tarapoto.png)

**Características del Negocio**
Los hoteles administrados por este segmento tienen un tamaño promedio de **14.3 habitaciones**, con un rango que va desde 12 hasta 19 habitaciones, confirmando que se trata efectivamente de establecimientos boutique y pequeños. El equipo de trabajo promedio es de **5.0 personas**, variando entre 4 y 6 empleados, lo que refleja operaciones de escala reducida pero con estructura organizacional definida. Estas características coinciden con las tendencias identificadas por _Statista_, donde los viajeros en Perú buscan cada vez más experiencias únicas y auténticas, impulsando la demanda de hoteles boutique.
![Tamaño de hoteles (habitaciones) y equipo (empleados)](assets/chapter-2/analysis/staff-03-tamano-hoteles-equipo-boxplots.png)

**Herramientas Tecnológicas Actuales**

**Diversidad de Sistemas**
El análisis revela una heterogeneidad en los sistemas utilizados:

- **66.7%** (2 de 3 administradores) utilizan sistemas propios desarrollados para sus hoteles.
- **33.3%** (1 de 3 administradores) depende de herramientas básicas como Excel y WhatsApp.

![Nivel de digitalización de herramientas actuales](assets/chapter-2/analysis/staff-04-nivel-digitalizacion.png)

Esta distribución indica que, aunque la mayoría cuenta con algún nivel de digitalización, existe una brecha significativa en la sofisticación de las herramientas empleadas. Este panorama refleja los hallazgos de un estudio académico sobre barreras de adopción tecnológica en hoteles pequeños y medianos, donde se identificó que la falta de recursos financieros, conocimiento de TI y resistencia al cambio son las principales limitaciones.

**Problemas Identificados**

**Distribución Equitativa de Problemas**
Cada administrador enfrenta diferentes tipos de desafíos, con una distribución del **33.3%** para cada categoría:

- **Problemas de sincronización:** Adrián experimenta sobreventa debido a la falta de sincronización entre plataformas.
- **Dificultades operativas:** Mónica tiene complicaciones con el uso de su sistema actual.
- **Pérdida de información:** Alejandra sufre pérdidas de reservas por las limitaciones de sus herramientas básicas.

![Distribución de problemas](assets/chapter-2/analysis/staff-05-distribucion-problemas.png)

Estas problemáticas están documentadas en la literatura académica, donde se ha identificado que las organizaciones hoteleras pequeñas y medianas son más reluctantes a adoptar nuevas tecnologías de información que las más grandes, debido a la falta de entrenamiento, recursos financieros limitados y percepción de costos elevados.

**Actitud hacia Nueva Tecnología**

**Unanimidad en la Aceptación**
Los resultados muestran una receptividad completa hacia soluciones tecnológicas mejoradas:

- **100%** de los administradores expresan motivación para adoptar una nueva herramienta de gestión.
- **100%** están dispuestos a pagar una suscripción mensual, siempre que el costo sea razonable y justifique la mejora en la eficiencia operativa.

Esta disposición positiva contrasta con estudios previos pero se alinea con las tendencias post-pandemia. Según _Oracle Hospitality & Skift (2022)_, el **89%** de los ejecutivos hoteleros latinoamericanos afirmaron que la pandemia aceleró su adopción de tecnología hotelera, comparado con el 76% globalmente.

![Actitud hacia nueva tecnología](assets/chapter-2/analysis/staff-06-actitud-nuevas-tecnologias.png)

---

**Segmento 2: Huéspedes de Hoteles Boutique**

**Características Demográficas**

**Perfil Generacional**
Los huéspedes entrevistados tienen una edad promedio de **28.0 años**, con un rango de 21 a 44 años. El **75%** pertenece a la generación Millennial/Gen Z (menores de 26 años), lo que sugiere un segmento predominantemente joven y digitalmente nativo. Esta composición demográfica es especialmente relevante, ya que según _Hotel Tech Report (2025)_, los millennials son **57% más propensos** a ser influenciados por la tecnología hotelera.
![Composición generacional de huéspedes](assets/chapter-2/analysis/guest-07-boxplot-edades.png)

**Patrones de Viaje y Preferencias Tecnológicas**

**Propósito y Frecuencia**
El análisis de los patrones de viaje revela:

- **75%** viaja por turismo (Diego, Tadeo, Joaquín).
- **25%** viaja por trabajo (Juan).
- **100%** mantiene una frecuencia regular de viaje (anual o cada 1-2 meses).

![Propósito de viaje](assets/chapter-2/analysis/guest-08-proposito-viaje.png)

Las preferencias de esta generación están bien documentadas en la investigación de _Mews (2025)_, que indica que las estimaciones sugieren que los millennials representarán el **50%** de los huéspedes hoteleros en los próximos años, convirtiéndolos en críticos para los ingresos y el crecimiento de marca de los hoteles.

**Problemas Más Frecuentes y Expectativas Digitales**

**Consenso en Puntos de Dolor**
Los problemas identificados muestran patrones claros:

- **75%** experimenta esperas prolongadas en recepción como principal frustración.
- **25%** señala problemas con horarios estrictos de check-in/check-out.

![Puntos de dolor](assets/chapter-2/analysis/guest-09-puntos-dolor.png)

Estos hallazgos se correlacionan directamente con estudios globales de la industria. Según _Oracle Hospitality & Skift (2022)_, el **65%** de los huéspedes desean que los hoteles ofrezcan tecnologías que minimicen el contacto con el personal y otros huéspedes. Además, el **43%** de los huéspedes de lujo esperan no hacer filas, según _Hotel Tech Report (2025)_.

**Actitud hacia la Digitalización**

**Alta Receptividad Tecnológica**
Los resultados demuestran una fuerte inclinación hacia soluciones digitales:

- **75%** muestra alto interés en digitalización de servicios hoteleros.
- **75%** está dispuesto a pagar un sobrecosto por experiencias digitales mejoradas.
- **100%** considera las reseñas digitales como factor influyente en sus decisiones.

![S2_10_receptividad_digitalizacion.png](assets/chapter-2/analysis/guest-10-receptividad-digitalizacion.png)

- Estos datos se alinean con investigaciones globales que indican que el **74%** de los huéspedes esperan poder hacer en línea cualquier cosa que ya pueden hacer en persona o por teléfono. Además, el **48%** de los huéspedes considera las reseñas en línea como el factor principal para elegir un hotel.

**Disposición de Pago por Digitalización**

- **25%** pagaría entre 10-15% adicional.
- **50%** pagaría entre 5-10% adicional.
- **25%** no pagaría sobrecosto adicional.

![S2_11_disposicion_pagar.png](assets/chapter-2/analysis/guest-11-disposicion-pagar.png)

La disposición a pagar por tecnología varía según la generación. Mientras que el **35%** de la Gen Z considera que la velocidad del Wi-Fi es más importante que la comodidad de la cama, los usuarios de mayor edad muestran menos disposición a pagar extra por funciones digitales avanzadas.

**Influencia de Reseñas Digitales**

- **50%** reporta alta influencia de reseñas (70% o más en su decisión).
- **100%** considera las reseñas como factor relevante en su proceso de selección.

![S2_12_influencia_resenas.png](assets/chapter-2/analysis/guest-12-influencia-resenas.png)

Esta tendencia refleja datos globales donde las reseñas en línea han reemplazado el boca a boca tradicional, con los millennials consultando plataformas como TripAdvisor, Google y redes sociales antes de reservar.

## 2.3. Needfinding

### 2.3.1. User Personas

**Segmento 1 – Administradores de Hoteles Boutique y Pequeños en Lima**

![user-person1.jpg](assets/chapter-2/needfinding/persona-staff.png)

**Segmento 2 – Huéspedes de Hoteles**

![user-person2.jpg](assets/chapter-2/needfinding/persona-guest.png)

### 2.3.2. User Task Matrix

En esta sección se presenta el **User Task Matrix**, que concentra las tareas que los User Persona realizan para cumplir sus objetivos en la gestión hotelera y la experiencia de estadía. Las tareas descritas existen independientemente de cualquier solución de software, pero se analizan considerando el contexto de digitalización, movilidad e integración con tecnologías IoT.

Se consideran dos segmentos con sus respectivos User Persona:

- **Administradores de Hoteles Boutique y Pequeños en Lima** (User Persona: Administrador)  
- **Huéspedes de Hoteles Boutique** (User Persona: Huésped)  

---

### Matriz de Tareas

| Tarea / Task | Administradores Frecuencia | Administradores Importancia | Huéspedes Frecuencia | Huéspedes Importancia |
|-------------|--------------------------|-----------------------------|----------------------|-----------------------|
| Centralizar reservas, housekeeping y mantenimiento en un solo sistema | Alta | Alta | Media | Alta |
| Evitar sobreventa mediante sincronización en tiempo real | Media | Alta | Baja | Media |
| Gestionar check-in/check-out digital (sin contacto) | Alta | Alta | Alta | Alta |
| Monitorear ocupación, disponibilidad y estado de habitaciones en tiempo real | Alta | Alta | Media | Media |
| Generar reportes operativos y métricas (KPIs) | Media | Alta | Baja | Media |
| Gestionar pagos y facturación digital | Media | Alta | Media | Alta |
| Coordinar housekeeping y mantenimiento con notificaciones en tiempo real | Alta | Alta | Baja | Media |
| Capacitar al personal en el uso de aplicaciones móviles | Media | Media | Baja | Media |
| Controlar costos operativos y consumo energético (IoT) | Media | Alta | Baja | Media |
| Integrar canales digitales (OTAs, apps, plataformas online) | Media | Alta | Media | Alta |
| Gestionar reseñas y reputación digital | Media | Alta | Alta | Alta |
| Personalizar servicios y comunicación con el huésped | Media | Media | Media | Alta |
| Realizar reservas y pagos desde el móvil | — | — | Alta | Alta |
| Realizar check-in/check-out sin contacto | — | — | Alta | Alta |
| Controlar la habitación mediante app (luces, temperatura, servicios IoT) | — | — | Media | Alta |
| Solicitar servicios del hotel desde la app (room service, soporte) | — | — | Alta | Alta |
| Acceder a información del hotel y recomendaciones digitales | — | — | Media | Media |
| Evaluar experiencia y dejar reseñas post-estadía | — | — | Media | Alta |

---

### Análisis

#### Tareas de mayor frecuencia e importancia compartidas

- **Gestión de check-in/check-out digital:** Alta/Alta en ambos perfiles, siendo un punto crítico que impacta directamente en la experiencia del huésped y la eficiencia operativa.  
- **Gestión de reseñas y reputación digital:** Alta importancia en ambos segmentos, ya que influye en la decisión de futuros clientes y en los ingresos del hotel.  

---

#### Tareas críticas para Administradores

Las tareas más relevantes están orientadas a la **optimización operativa mediante digitalización y tiempo real**, entre ellas:

- Centralizar reservas, housekeeping y mantenimiento  
- Monitorear ocupación y estado de habitaciones en tiempo real  
- Evitar sobreventa mediante sincronización de datos  
- Integrar múltiples canales digitales  
- Gestionar pagos, facturación y reportes  

Además, destaca el:

- **Control de costos operativos y consumo energético (IoT)**  
  → Alta importancia por su impacto financiero y eficiencia del hotel  

---

#### Tareas críticas para Huéspedes

El huésped presenta un enfoque **mobile-first**, priorizando:

- Reservas y pagos desde el smartphone  
- Check-in/check-out sin contacto  
- Solicitud de servicios mediante apps  
- Experiencia personalizada dentro de la habitación  

También destacan:

- **Control del entorno mediante IoT (luces, temperatura, servicios)**  
- Acceso rápido a información y servicios digitales  

---

#### Diferencias clave

- **Administradores:** Enfocados en eficiencia operativa, coordinación interna y control de recursos.  
- **Huéspedes:** Enfocados en rapidez, autonomía, comodidad y experiencia digital personalizada.  

---

#### Coincidencias

- Ambos segmentos valoran procesos rápidos y eficientes.  
- Ambos dependen de una **correcta gestión de información en tiempo real**.  
- Existe una alineación clara hacia la **digitalización, automatización y autoservicio**.  

### 2.3.3. User Journey Mapping

El **User Journey Mapping** permite visualizar las etapas que recorren los usuarios desde el descubrimiento de la solución hasta la evaluación final de su experiencia. A través de este recurso se identifican los objetivos de los usuarios, los puntos de contacto con el servicio, sus pensamientos, percepciones y oportunidades de mejora en cada fase del proceso.

En el caso de **Smart Stay**, se elaboraron dos mapas diferenciados según los segmentos objetivos:

- **Segmento 1:** enfocado en la gestión operativa y la centralización de reservas.
![User Journey Map - Staff](assets/chapter-2/needfinding/journey-staff.png)

- **Segmento 2:** centrado en la experiencia de estadía y la digitalización de servicios.
![User Journey Map - Huéspedes](assets/chapter-2/needfinding/journey-guest.png)

Estos recorridos permiten detectar fricciones, validar expectativas y proponer mejoras orientadas a optimizar tanto la gestión hotelera como la satisfacción de los huéspedes.

### 2.3.4. Empathy Mapping

El Empathy Mapping permite comprender en profundidad las emociones, pensamientos y comportamientos de los usuarios, facilitando una conexión más humana con sus necesidades reales. A través de esta herramienta, se identifican los dolores, motivaciones y expectativas de los distintos perfiles, lo que contribuye al diseño de soluciones más relevantes y personalizadas.

En el caso de Smart Stay, se elaboraron dos mapas de empatía diferenciados según los segmentos objetivos:

##### 1. Segmento Objetivo 1: STAFF OPERATIVO

##### 2. Segmento Objetivo 2: HUÉSPEDES

Estos mapas permiten visualizar cómo cada tipo de usuario piensa, siente y actúa frente al servicio, además de reconocer los puntos de dolor (pains) y las ganancias esperadas (gains). El análisis conjunto de ambos segmentos brinda una visión integral para mejorar la eficiencia operativa del hotel y elevar la satisfacción del huésped, alineando tecnología y experiencia humana.

#### 1. Segmento Objetivo 1: STAFF OPERATIVO

![Empathy Map - Staff Operativo](assets/chapter-2/needfinding/empathy-staff.png)

---

#### 2. Segmento Objetivo 2: HUÉSPEDES

![Empathy Map - Huéspedes](assets/chapter-2/needfinding/empathy-guest.png)

### 2.3.5. As-is Scenario Mapping

El mapeo de escenarios *As-Is* permite modelar el estado actual de los procesos operativos y vivenciales antes de la introducción de una solución tecnológica centralizada. A través de este análisis se identifican los puntos de fricción, ineficiencias y la carga cognitiva/emocional que experimentan los actores principales durante su flujo habitual, estructurado en cuatro fases clave bajo las dimensiones de acciones (*Doing*), pensamientos (*Thinking*) y sentimientos (*Feeling*).

#### Segmento objetivo 1: Administradores de Hoteles Boutique Pequeños

Este segmento representa al personal administrativo y de recepción encargado de coordinar manualmente la operación diaria, el flujo de huéspedes y la disponibilidad de habitaciones.

![As-Is Scenario Mapping - Segmento 1](assets/chapter-2/as-is/As-is.svg)

* **Fase 1: Shift Start & Planning**
  * **Doing:** Al iniciar el turno, el administrador revisa canales dispersos (WhatsApp, correos electrónicos) y transcribe manualmente las reservas hacia una hoja de cálculo en Excel o un cuaderno físico.
  * **Thinking:** Surgen constantes dudas respecto a la sincronización de la información (*"¿Habré omitido reservas hechas en la madrugada?", "¿Estará actualizado el archivo Excel?"*).
  * **Feeling:** Incertidumbre y ansiedad ante el riesgo de pérdida u omisión de datos críticos.

* **Fase 2: Peak Check-in/out**
  * **Doing:** En horas pico, procesa cobros y diligencia fichas de registro en papel de forma simultánea a la atención de llamadas telefónicas.
  * **Thinking:** Preocupación por la operatividad de los terminales de pago y la acumulación imprevista de clientes (*"Espero que funcione el POS", "¿Por qué llegan todos al mismo tiempo?"*).
  * **Feeling:** Sobrecarga mental, estrés y agobio ante la saturación de tareas simultáneas.

* **Fase 3: Room Status Tracking**
  * **Doing:** Para verificar la disponibilidad de habitaciones, el personal debe desplazarse físicamente por los pisos o consultar al equipo de limpieza vía radio comunicador.
  * **Thinking:** Frustración por los canales lentos (*"¿Por qué no responden la radio?", "¿Estará lista ya la habitación 302?"*).
  * **Feeling:** Impaciencia e incomodidad generadas por la lentitud y falta de visibilidad en la comunicación interna.

* **Fase 4: Closing & Reporting**
  * **Doing:** Al cierre de la jornada, concilia manualmente los pagos recibidos contra las reservas y actualiza la disponibilidad de inventario para el día siguiente.
  * **Thinking:** Temor a inconsistencias operativas (*"Espero que mañana no haya sobreventas/duplicidades", "Estoy agotado/a"*).
  * **Feeling:** Agotamiento físico/mental y preocupación latente por errores humanos involuntarios.

---

#### Segmento objetivo 2: Huéspedes de Hoteles

Este segmento comprende a los clientes durante su ciclo de estadía, quienes interactúan directamente con los procesos manuales del establecimiento.

![As-Is Scenario Mapping - Segmento 2](assets/chapter-2/as-is/as-is-2.jpeg)

* **Fase 1: Booking & Pre-arrival**
  * **Doing:** Realiza una reserva por canales web/digitales y queda a la espera de un correo o mensaje manual que ratifique la confirmación.
  * **Thinking:** Dudas sobre la validez de la reserva (*"Ojalá realmente tengan lista mi reserva cuando llegue"*).
  * **Feeling:** Incertidumbre matizada con optimismo.

* **Fase 2: Arrival & Check-in**
  * **Doing:** Debe hacer fila en la recepción para rellenar a mano formularios y fichas de ingreso físico con información previamente enviada.
  * **Thinking:** Incomodidad por la redundancia de datos (*"¿Por qué tengo que escribir todo de nuevo?", "Solo quiero ir a descansar"*).
  * **Feeling:** Tedio, aburrimiento e impaciencia generados por la fricción administrativa.

* **Fase 3: In-stay Requests**
  * **Doing:** Para solicitar servicios o toallas/amenities adicionales, se ve obligado a llamar al anexo de recepción o bajar físicamente hasta el lobby.
  * **Thinking:** Cuestionamiento sobre la modernidad de los canales de atención (*"¿No tendrán un WhatsApp?", "¿Por qué demora tanto que traigan una toalla?"*).
  * **Feeling:** Molestia y frustración provocada por la carencia de herramientas de autoservicio digital.

* **Fase 4: Check-out & Departure**
  * **Doing:** Espera en recepción a que impriman la cuenta detallada y a que el personal verifique el estado físico de la habitación antes de autorizar su salida.
  * **Thinking:** Prisa y necesidad de agilidad (*"Llegaré tarde a mi tour", "¿No puedo pagar directamente desde una app?"*).
  * **Feeling:** Desazón y frustración por demoras de último minuto antes de partir.

## 2.4. Ubiquitous Language

| **Término en Inglés**        | **Término en Español**             | **Definición**                                                                                                                                      |
|------------------------------|------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| Hotel Administrator          | Administrador del hotel            | Usuario encargado de la gestión operativa del hotel. Supervisa reservas, limpieza, facturación y coordinación con el personal.                      |
| Reservation Management       | Gestión de reservas                | Proceso centralizado de registro, confirmación, modificación y cancelación de reservas en tiempo real.                                              |
| Overbooking                  | Sobreventa                         | Situación en la que el hotel vende más habitaciones de las disponibles debido a la falta de sincronización en los sistemas de reserva.              |
| Housekeeping Schedule        | Programación de limpieza           | Organización de tareas de limpieza y mantenimiento de habitaciones, coordinadas desde el sistema de gestión.                                        |
| Digital Check-In / Check-Out | Registro digital de entrada/salida | Funcionalidad que permite al huésped ingresar o salir del hotel sin necesidad de hacer filas en recepción, a través de una aplicación o portal web. |
| Guest Profile                | Perfil del huésped                 | Información digital del cliente que incluye preferencias, historial de estadías y solicitudes especiales.                                           |
| Smart Room Control           | Control inteligente de habitación  | Función que permite al huésped manejar servicios como iluminación, temperatura o room service desde su dispositivo móvil.                           |
| Real-Time Notification       | Notificación en tiempo real        | Alerta automática que informa sobre nuevas reservas, cambios en disponibilidad o solicitudes de huéspedes.                                          |
| Financial Report             | Reporte financiero                 | Documento digital generado por el sistema que resume ingresos, gastos y métricas clave para evaluar la rentabilidad del hotel.                      |
| Guest Feedback               | Retroalimentación del huésped      | Opiniones y calificaciones que los huéspedes comparten sobre su estadía, utilizadas para mejorar los servicios.                                     |

---

<div style="page-break-after: always;"></div>

# Capítulo III: Requirements Specification

## 3.1. To-Be Scenario Mapping

Segmento 1: Staff Operativo de Hoteles

<div align="center">
<img src="assets/chapter-3/scenario-mapping/to-be-staff.png" alt="To-be segmento 1" style="max-width: 90%; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.2);">
</div>

Segmento 2: Huéspedes de Hoteles Boutique

<div align="center">
<img src="assets/chapter-3/scenario-mapping/to-be-guest.png" alt="To-be segmento 2" style="max-width: 90%; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.2);">
</div>

## 3.2. User Stories

<table>
  <tr>
    <th>Epic / Story ID</th>
    <th>Title</th>
    <th>Description</th>
    <th>Acceptance Criteria</th>
    <th>Related to (Epic ID)</th>
  </tr>

  <!-- EPICS -->
  <tr class="epic-row">
    <td><strong>EP-01</strong></td>
    <td><strong>Authentication and User Management</strong></td>
    <td>Epic that groups functionalities for registration, login, profile management, and role-based access control for all user types (administrators, staff, and guests).</td>
    <td></td>
    <td>-</td>
  </tr>
  <tr class="epic-row">
    <td><strong>EP-02</strong></td>
    <td><strong>Central Hotel Management</strong></td>
    <td>Epic that includes reservation management, room management, digital check-in/check-out, daily operations, and internal service coordination.</td>
    <td></td>
    <td>-</td>
  </tr>
  <tr class="epic-row">
    <td><strong>EP-03</strong></td>
    <td><strong>Digital Guest Experience</strong></td>
    <td>Epic focused on the guest experience: IoT environmental control, personalized services, digital communication, and post-stay evaluation.</td>
    <td></td>
    <td>-</td>
  </tr>
  <tr class="epic-row">
    <td><strong>EP-04</strong></td>
    <td><strong>Analytics and Reporting</strong></td>
    <td>Epic that covers management dashboards, occupancy reports, operational KPIs, satisfaction analysis, and financial metrics.</td>
    <td></td>
    <td>-</td>
  </tr>
  <tr class="epic-row">
    <td><strong>EP-05</strong></td>
    <td><strong>Integrations and External Channels</strong></td>
    <td>Epic for connections with OTAs, WhatsApp, payment systems, digital reputation platforms, and third-party webhooks.</td>
    <td></td>
    <td>-</td>
  </tr>
  <tr class="epic-row">
    <td><strong>EP-06</strong></td>
    <td><strong>Landing Page and Digital Marketing</strong></td>
    <td>Epic for the informational website with segmented content, success stories, simulators, and business contact channels.</td>
    <td></td>
    <td>-</td>
  </tr>
  <tr class="epic-row">
    <td><strong>EP-07</strong></td>
    <td><strong>RESTful API and Technical Services</strong></td>
    <td>Epic that includes endpoints, API authentication, technical documentation, monitoring, and integration with external systems.</td>
    <td></td>
    <td>-</td>
  </tr>
  <tr class="epic-row">
    <td><strong>EP-08</strong></td>
    <td><strong>Notifications and Communication</strong></td>
    <td>Epic for the push notification system, email, SMS, automated alerts, and communication between staff and guests.</td>
    <td></td>
    <td>-</td>
  </tr>

  <!-- USER STORIES -->
  <tr>
    <td>US-01</td>
    <td>User registration with validation</td>
    <td class="user-story-desc"><strong>As a</strong> new user, <strong>I want</strong> to register in Smart Stay by validating my email from the application <strong>so that</strong> I can access features according to my role.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Successful registration</strong><br>
      <strong>Given that</strong> I am a new user with valid data, <strong>when</strong> I complete the registration form from the application, <strong>then</strong> my account is created and I receive a verification email to confirm my address.<br>
      <strong>Scenario 2: Email already registered</strong><br>
      <strong>Given that</strong> I try to register with an existing email, <strong>when</strong> I submit the form, <strong>then</strong> the system displays the message “Email already registered” and suggests recovering my password.<br>
      <strong>Scenario 3: Incomplete data</strong><br>
      <strong>Given that</strong> I leave required fields empty, <strong>when</strong> I try to continue, <strong>then</strong> the application highlights the missing fields and does not allow me to complete the registration.<br>
      <strong>Scenario 4: Email format validation</strong><br>
      <strong>Given that</strong> I enter an email with an invalid format, <strong>when</strong> I submit the form, <strong>then</strong> the application displays a format error.<br>
      <strong>Scenario 5: Email not verified</strong><br>
      <strong>Given that</strong> I registered but have not confirmed my email, <strong>when</strong> I try to sign in, <strong>then</strong> the system asks me to confirm it and lets me resend the verification link.<br>
      <strong>Scenario 6: Password policy</strong><br>
      <strong>Given that</strong> I enter a password, <strong>when</strong> it is shorter than 15 characters (8 for staff accounts protected with two-factor authentication), longer than 128 characters, or appears in a list of common or leaked passwords, <strong>then</strong> the application rejects it and shows the requirement not met, with a live checklist of the requirements (per NIST SP 800-63B-4).
    </td>
    <td>EP-01</td>
  </tr>

  <tr>
    <td>US-02</td>
    <td>Secure login</td>
    <td class="user-story-desc"><strong>As a</strong> registered user, <strong>I want</strong> to log in securely from the application <strong>so that</strong> I can access my personalized dashboard according to my role.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Successful login</strong><br>
      <strong>Given that</strong> I have valid credentials, <strong>when</strong> I log in from the application, <strong>then</strong> I access the corresponding dashboard according to my role; staff accounts also complete the second authentication factor first (US-52).<br>
      <strong>Scenario 2: Incorrect credentials</strong><br>
      <strong>Given that</strong> I enter incorrect data, <strong>when</strong> I try to access, <strong>then</strong> I receive an error message without revealing whether the email or password was incorrect.<br>
      <strong>Scenario 3: Account locked</strong><br>
      <strong>Given that</strong> I fail to log in 5 consecutive times, <strong>when</strong> I try again, <strong>then</strong> the account is locked for 15 minutes and I receive an email notification.<br>
      <strong>Scenario 4: Persistent session</strong><br>
      <strong>Given that</strong> I activate the “remember me” option, <strong>when</strong> I close and reopen the application, <strong>then</strong> I remain logged in for up to 30 days of inactivity, until I sign out or change my password.
    </td>
    <td>EP-01</td>
  </tr>

  <tr>
    <td>US-03</td>
    <td>Profile and role management</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to manage users and assign them roles (reception, housekeeping or maintenance) from the application <strong>so that</strong> I can control access to the system’s different functionalities.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Create staff user</strong><br>
      <strong>Given that</strong> I am an administrator, <strong>when</strong> I create a staff user for my own hotel from the application, <strong>then</strong> I assign them a role: reception, housekeeping, or maintenance.<br>
      <strong>Scenario 2: Change role</strong><br>
      <strong>Given that</strong> there is a registered staff user, <strong>when</strong> I change their role from the application, <strong>then</strong> the change takes effect immediately on their next request.<br>
      <strong>Scenario 3: Deactivate user</strong><br>
      <strong>Given that</strong> I need to deactivate a user, <strong>when</strong> I perform the action from the application, <strong>then</strong> the user loses access but their history is preserved.<br>
      <strong>Scenario 4: Access audit</strong><br>
      <strong>Given that</strong> I want to review activity, <strong>when</strong> I access the history from the application, <strong>then</strong> I can view the date, time, user, action performed, and IP address.
    </td>
    <td>EP-01</td>
  </tr>

  <tr>
    <td>US-04</td>
    <td>Password recovery</td>
    <td class="user-story-desc"><strong>As a</strong> user, <strong>I want</strong> to recover my password from the application through my email <strong>so that</strong> I can regain access to my account.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Valid request</strong><br>
      <strong>Given that</strong> I request password recovery with a registered email, <strong>when</strong> I send the request, <strong>then</strong> I receive a reset link by email.<br>
      <strong>Scenario 2: Unregistered email</strong><br>
      <strong>Given that</strong> I request recovery with an unregistered email, <strong>when</strong> I send the request, <strong>then</strong> I receive a generic message without revealing whether the email exists or not.<br>
      <strong>Scenario 3: Expired link</strong><br>
      <strong>Given that</strong> the recovery link is older than 30 minutes, <strong>when</strong> I try to use it, <strong>then</strong> the system indicates that it has expired and I must request a new one.<br>
      <strong>Scenario 4: Successful change</strong><br>
      <strong>Given that</strong> I have a valid link, <strong>when</strong> I set a new password, <strong>then</strong> it is successfully updated and I receive confirmation.
    </td>
    <td>EP-01</td>
  </tr>

  <tr>
    <td>US-05</td>
    <td>Mobile administrative dashboard</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to access a centralized dashboard from my smartphone <strong>so that</strong> I can view key hotel information and make quick decisions.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Overview</strong><br>
      <strong>Given that</strong> I access the dashboard from the mobile app, <strong>when</strong> the main screen loads, <strong>then</strong> I see current occupancy, today’s check-ins/check-outs, pending tasks, and important alerts.<br>
      <strong>Scenario 2: Date filters</strong><br>
      <strong>Given that</strong> I want to review a specific period, <strong>when</strong> I select a date range from the app, <strong>then</strong> the indicators are updated correctly.<br>
      <strong>Scenario 3: Quick access</strong><br>
      <strong>Given that</strong> I am on the mobile dashboard, <strong>when</strong> I tap a metric, <strong>then</strong> I am redirected to the corresponding detailed section.<br>
      <strong>Scenario 4: Real-time updates</strong><br>
      <strong>Given that</strong> operational changes occur, <strong>when</strong> they are recorded, <strong>then</strong> the mobile dashboard updates without needing a manual refresh.
    </td>
    <td>EP-02</td>
  </tr>

  <tr>
    <td>US-06</td>
    <td>Room and status management</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to manage room statuses from the application <strong>so that</strong> I can keep the hotel’s daily operations up to date.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Change room status</strong><br>
      <strong>Given that</strong> I select a room from the application, <strong>when</strong> I change its status to available, occupied, cleaning, or maintenance, <strong>then</strong> the system updates it immediately and notifies the corresponding staff of that hotel by email (cleaning to housekeeping, maintenance to maintenance).<br>
      <strong>Scenario 2: Room map view</strong><br>
      <strong>Given that</strong> I access the room map from the application, <strong>when</strong> the view loads, <strong>then</strong> I can see all statuses with color codes and make quick changes.<br>
      <strong>Scenario 3: Change history</strong><br>
      <strong>Given that</strong> I need to review modifications, <strong>when</strong> I check the history from the application, <strong>then</strong> I see the date, time, and user responsible for each change.<br>
      <strong>Scenario 4: Automatic alerts</strong><br>
      <strong>Given that</strong> a room remains in maintenance for more than 24 hours, <strong>when</strong> that time is reached, <strong>then</strong> I receive an automatic email alert as administrator.
    </td>
    <td>EP-02</td>
  </tr>

  <tr>
    <td>US-07</td>
    <td>Centralized reservation management</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to manage all reservations from the application <strong>so that</strong> I can avoid overbooking and optimize hotel occupancy.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Calendar view</strong><br>
      <strong>Given that</strong> I enter the reservations section from the application, <strong>when</strong> I select the calendar view, <strong>then</strong> I can see all reservations organized by date with key information.<br>
      <strong>Scenario 2: Create manual reservation</strong><br>
      <strong>Given that</strong> the staff receives a reservation by phone or from a walk-in guest, <strong>when</strong> they register it from the application, <strong>then</strong> the system validates availability and creates it in “pending payment” status.<br>
      <strong>Scenario 3: Modify existing reservation</strong><br>
      <strong>Given that</strong> I need to edit a reservation, <strong>when</strong> I make changes from the application, <strong>then</strong> the system validates availability and notifies the guest.<br>
      <strong>Scenario 4: Cancellation with policies</strong><br>
      <strong>Given that</strong> a reservation is pending payment or confirmed and the check-in day has not arrived, <strong>when</strong> I process the cancellation from the application, <strong>then</strong> the room is released, the guest is notified, and a paid reservation is marked as refunded; reservations in any other status, or on or after the check-in day, cannot be cancelled.<br>
      <strong>Scenario 5: Payment registration</strong><br>
      <strong>Given that</strong> the guest paid by Yape, Plin, bank transfer, or cash or card at the front desk, <strong>when</strong> the staff registers the payment with the method and the operation number, <strong>then</strong> the reservation is confirmed and the guest receives a confirmation email (the amount is calculated by the system).<br>
      <strong>Scenario 6: Unpaid booking expiration</strong><br>
      <strong>Given that</strong> a reservation has been pending payment for more than 24 hours, <strong>when</strong> the deadline passes, <strong>then</strong> it is automatically cancelled, the room is released, and the guest is notified.
    </td>
    <td>EP-02</td>
  </tr>

  <tr>
    <td>US-08</td>
    <td>Automated digital check-in</td>
    <td class="user-story-desc"><strong>As a</strong> guest, <strong>I want</strong> to complete my check-in digitally from the application in less than 3 minutes <strong>so that</strong> my arrival experience is faster and simpler.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Successful guest check-in</strong><br>
      <strong>Given that</strong> I have a confirmed booking and it is the check-in day, <strong>when</strong> I complete my data and confirm from the application, <strong>then</strong> I receive a unique room access code valid until check-out and the room is marked as occupied.<br>
      <strong>Scenario 2: Document validation</strong><br>
      <strong>Given that</strong> I enter my document type (DNI, passport, or foreign resident card) and number and upload an image or PDF of it (jpg, png, or pdf up to 5 MB), <strong>when</strong> the system processes it, <strong>then</strong> it automatically validates the document number format and the file, and approves the check-in or shows me what must be corrected.<br>
      <strong>Scenario 3: Assisted check-in</strong><br>
      <strong>Given that</strong> I have difficulties, <strong>when</strong> I request help from the application, <strong>then</strong> reception receives a notification to assist me.<br>
      <strong>Scenario 4: Automatic notification</strong><br>
      <strong>Given that</strong> my check-in is completed, <strong>when</strong> it is confirmed, <strong>then</strong> housekeeping receives an email notification and the administrator sees the booking as checked in and the room as occupied.
    </td>
    <td>EP-02</td>
  </tr>

  <tr>
    <td>US-09</td>
    <td>Digital check-out and billing</td>
    <td class="user-story-desc"><strong>As a</strong> guest, <strong>I want</strong> to check out from the mobile application and automatically receive my invoice <strong>so that</strong> I can speed up my departure.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Successful check-out</strong><br>
      <strong>Given that</strong> I start check-out from the app, <strong>when</strong> I confirm my departure and review the charges, <strong>then</strong> the room is released and I receive the invoice by email.<br>
      <strong>Scenario 2: Additional charges</strong><br>
      <strong>Given that</strong> I have pending consumption charges, <strong>when</strong> I complete check-out, <strong>then</strong> I see the charge details and can approve the payment.<br>
      <strong>Scenario 3: Late check-out</strong><br>
      <strong>Given that</strong> I leave after the established time, <strong>when</strong> I process check-out, <strong>then</strong> the corresponding charge is applied and I am notified.<br>
      <strong>Scenario 4: Notification to housekeeping</strong><br>
      <strong>Given that</strong> I complete check-out, <strong>when</strong> it is confirmed, <strong>then</strong> housekeeping automatically receives the task to prepare the room.
    </td>
    <td>EP-02</td>
  </tr>

  <tr>
    <td>US-10</td>
    <td>Staff task assignment and tracking</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to assign tasks and monitor their progress from the mobile application <strong>so that</strong> I can improve operational coordination.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Assign housekeeping task</strong><br>
      <strong>Given that</strong> a room needs cleaning, <strong>when</strong> I assign the task from the app, <strong>then</strong> staff receive a notification with details and priority.<br>
      <strong>Scenario 2: Update progress</strong><br>
      <strong>Given that</strong> staff start a task, <strong>when</strong> they mark it as “in progress” from their mobile device, <strong>then</strong> I can see the update in real time.<br>
      <strong>Scenario 3: Complete task</strong><br>
      <strong>Given that</strong> a task has been finished, <strong>when</strong> the worker marks it as completed in the app, <strong>then</strong> I receive a notification to validate the work.<br>
      <strong>Scenario 4: Overdue tasks</strong><br>
      <strong>Given that</strong> a task is not completed on time, <strong>when</strong> the deadline passes, <strong>then</strong> the app generates an automatic alert.
    </td>
    <td>EP-02</td>
  </tr>

  <tr>
    <td>US-11</td>
    <td>IoT environmental control from the mobile app</td>
    <td class="user-story-desc"><strong>As a</strong> guest, <strong>I want</strong> to control temperature, lighting, and other room environment aspects from my smartphone <strong>so that</strong> I can personalize my room experience.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Temperature adjustment</strong><br>
      <strong>Given that</strong> I am in my room, <strong>when</strong> I change the temperature from the app, <strong>then</strong> the IoT system adjusts the climate in less than 30 seconds.<br>
      <strong>Scenario 2: Lighting control</strong><br>
      <strong>Given that</strong> I want to modify the lights, <strong>when</strong> I use the app controls, <strong>then</strong> I can change brightness, color, and turn specific lights on or off.<br>
      <strong>Scenario 3: Blind settings</strong><br>
      <strong>Given that</strong> I want to control natural light entry, <strong>when</strong> I adjust the blinds from the application, <strong>then</strong> they open or close according to the selected percentage.<br>
      <strong>Scenario 4: Personalized settings</strong><br>
      <strong>Given that</strong> I want quick adjustments, <strong>when</strong> I save a setting such as “rest” or “work,” <strong>then</strong> I can activate multiple preferences with a single tap.
    </td>
    <td>EP-03</td>
  </tr>

  <tr>
    <td>US-12</td>
    <td>Service requests from the app</td>
    <td class="user-story-desc"><strong>As a</strong> guest, <strong>I want</strong> to request room service, additional cleaning, and other services from the mobile application <strong>so that</strong> I can access them conveniently and quickly.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Request room service</strong><br>
      <strong>Given that</strong> I want to order food, <strong>when</strong> I access the menu from the app, <strong>then</strong> I can select products, customize them, and confirm the order with an estimated time.<br>
      <strong>Scenario 2: Request additional cleaning</strong><br>
      <strong>Given that</strong> I need extra cleaning, <strong>when</strong> I make the request from the app, <strong>then</strong> I can choose the preferred time and staff receive the request immediately.<br>
      <strong>Scenario 3: Track request</strong><br>
      <strong>Given that</strong> I already placed an order, <strong>when</strong> I check its status in the app, <strong>then</strong> I see the progress in real time.<br>
      <strong>Scenario 4: Special services</strong><br>
      <strong>Given that</strong> I need services such as transportation, tours, or reservations, <strong>when</strong> I request them from the app, <strong>then</strong> staff receive a notification to coordinate the service.
    </td>
    <td>EP-03</td>
  </tr>

  <tr>
    <td>US-13</td>
    <td>Digital communication between guest and staff</td>
    <td class="user-story-desc"><strong>As a</strong> guest, <strong>I want</strong> to communicate digitally with hotel staff from the mobile application <strong>so that</strong> I can resolve questions and requests quickly.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Real-time chat</strong><br>
      <strong>Given that</strong> I have a question, <strong>when</strong> I start a chat from the app, <strong>then</strong> I connect with available staff and receive a response in less than 5 minutes.<br>
      <strong>Scenario 2: Specific requests</strong><br>
      <strong>Given that</strong> I need something specific, <strong>when</strong> I send a detailed message, <strong>then</strong> the corresponding department receives the request.<br>
      <strong>Scenario 3: Conversation history</strong><br>
      <strong>Given that</strong> I had several interactions, <strong>when</strong> I enter the history from the app, <strong>then</strong> I can review all conversations from my stay.<br>
      <strong>Scenario 4: Automatic escalation</strong><br>
      <strong>Given that</strong> my request is not resolved within the expected time, <strong>when</strong> that limit is exceeded, <strong>then</strong> the system automatically escalates it to a supervisor.
    </td>
    <td>EP-03</td>
  </tr>

  <tr>
    <td>US-14</td>
    <td>Experience personalization based on preferences</td>
    <td class="user-story-desc"><strong>As a</strong> guest, <strong>I want</strong> the system to learn my preferences <strong>so that</strong> it can offer me personalized experiences and services from the mobile application.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Initial preference setup</strong><br>
      <strong>Given that</strong> it is my first stay, <strong>when</strong> I complete my preference profile in the app, <strong>then</strong> the system configures the room according to my preferences before my arrival.<br>
      <strong>Scenario 2: Automatic learning</strong><br>
      <strong>Given that</strong> I have already used the system several times, <strong>when</strong> I return, <strong>then</strong> the application suggests settings and services based on my history.<br>
      <strong>Scenario 3: Personalized recommendations</strong><br>
      <strong>Given that</strong> there is a profile with my preferences, <strong>when</strong> I am at the hotel, <strong>then</strong> I receive recommendations for restaurants, activities, and services aligned with my interests.<br>
      <strong>Scenario 4: Exclusive offers</strong><br>
      <strong>Given that</strong> I am a recurring guest, <strong>when</strong> I enter the app, <strong>then</strong> I see personalized offers and upgrades based on my history.
    </td>
    <td>EP-03</td>
  </tr>

  <tr>
    <td>US-15</td>
    <td>Post-stay evaluation and feedback</td>
    <td class="user-story-desc"><strong>As a</strong> guest, <strong>I want</strong> to evaluate my experience from the mobile application after my stay <strong>so that</strong> I can help the hotel improve its services.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Automatic evaluation</strong><br>
      <strong>Given that</strong> I completed my check-out, <strong>when</strong> 2 hours pass, <strong>then</strong> I receive an automatic invitation to evaluate my experience through a simple form.<br>
      <strong>Scenario 2: Detailed feedback</strong><br>
      <strong>Given that</strong> I want to provide more complete feedback, <strong>when</strong> I access the extended form, <strong>then</strong> I can rate specific aspects and leave comments.<br>
      <strong>Scenario 3: Negative feedback follow-up</strong><br>
      <strong>Given that</strong> I leave a low rating, <strong>when</strong> I submit the evaluation, <strong>then</strong> the hotel receives an immediate alert to take action.<br>
      <strong>Scenario 4: Feedback incentives</strong><br>
      <strong>Given that</strong> I complete the evaluation, <strong>when</strong> I submit it, <strong>then</strong> I receive a benefit for my next stay.
    </td>
    <td>EP-03</td>
  </tr>

  <tr>
    <td>US-16</td>
    <td>Analytics dashboard and operational KPIs</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to view key metrics and KPIs from the mobile application <strong>so that</strong> I can make informed decisions about hotel operations.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Real-time metrics</strong><br>
      <strong>Given that</strong> I enter the analytics dashboard from the app, <strong>when</strong> the view loads, <strong>then</strong> I see current occupancy, daily revenue, completed tasks, and average satisfaction.<br>
      <strong>Scenario 2: Historical comparisons</strong><br>
      <strong>Given that</strong> I want to analyze trends, <strong>when</strong> I select comparison periods from my phone, <strong>then</strong> I see comparative charts of occupancy, revenue, and operations.<br>
      <strong>Scenario 3: Metric drill-down</strong><br>
      <strong>Given that</strong> I identify an important metric, <strong>when</strong> I select it from the app, <strong>then</strong> I access its details with filters by date, room, or service.<br>
      <strong>Scenario 4: Smart alerts</strong><br>
      <strong>Given that</strong> the system detects negative trends, <strong>when</strong> they occur, <strong>then</strong> I receive automatic alerts with action suggestions.
    </td>
    <td>EP-04</td>
  </tr>

  <tr>
    <td>US-17</td>
    <td>Financial and occupancy reports</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to generate and consult financial and occupancy reports from the mobile application <strong>so that</strong> I can support management analysis and decision-making.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Automatic daily report</strong><br>
      <strong>Given that</strong> the operational day ends, <strong>when</strong> midnight arrives, <strong>then</strong> the app displays the daily report with revenue, occupancy, and incidents.<br>
      <strong>Scenario 2: Custom report</strong><br>
      <strong>Given that</strong> I need a specific analysis, <strong>when</strong> I configure dates, metrics, and filters from the app, <strong>then</strong> I generate a custom report in PDF or Excel.<br>
      <strong>Scenario 3: Forecasts</strong><br>
      <strong>Given that</strong> historical data exists, <strong>when</strong> I enter the forecasting section from the app, <strong>then</strong> I see estimated occupancy and revenue.<br>
      <strong>Scenario 4: Benchmarking</strong><br>
      <strong>Given that</strong> I have market data, <strong>when</strong> I generate a comparative report, <strong>then</strong> I see the hotel’s performance against local competitors.
    </td>
    <td>EP-04</td>
  </tr>

  <tr>
    <td>US-18</td>
    <td>Guest satisfaction analysis</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to analyze guest satisfaction from the mobile application <strong>so that</strong> I can identify service improvement opportunities.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Satisfaction dashboard</strong><br>
      <strong>Given that</strong> I enter the satisfaction section in the app, <strong>when</strong> the dashboard loads, <strong>then</strong> I see average NPS, rating distribution, and recent comments.<br>
      <strong>Scenario 2: Analysis by category</strong><br>
      <strong>Given that</strong> I want to understand specific issues, <strong>when</strong> I filter by cleanliness, service, or comfort, <strong>then</strong> I see detailed ratings by area.<br>
      <strong>Scenario 3: Time trends</strong><br>
      <strong>Given that</strong> I want to observe evolution, <strong>when</strong> I select a time-based view from the app, <strong>then</strong> I visualize changes in satisfaction over time.<br>
      <strong>Scenario 4: Corrective actions</strong><br>
      <strong>Given that</strong> I identify a recurring problem, <strong>when</strong> I mark it from the app, <strong>then</strong> an automatic task is created for the responsible department.
    </td>
    <td>EP-04</td>
  </tr>

  <tr>
    <td>US-19</td>
    <td>IoT energy consumption monitoring</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to monitor energy consumption from the mobile application <strong>so that</strong> I can optimize operating costs and improve hotel efficiency.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Real-time consumption dashboard</strong><br>
      <strong>Given that</strong> I access the monitoring from the app, <strong>when</strong> the view loads, <strong>then</strong> I observe current consumption by room, common area, and main equipment.<br>
      <strong>Scenario 2: Alerts for excessive consumption</strong><br>
      <strong>Given that</strong> a room exceeds normal consumption, <strong>when</strong> the threshold is surpassed, <strong>then</strong> I receive an immediate alert on my phone.<br>
      <strong>Scenario 3: Automatic optimization</strong><br>
      <strong>Given that</strong> a room is unoccupied, <strong>when</strong> 30 minutes pass without activity, <strong>then</strong> the system automatically adjusts lights and temperature to energy-saving mode.<br>
      <strong>Scenario 4: Savings report</strong><br>
      <strong>Given that</strong> optimizations were implemented, <strong>when</strong> I generate the monthly report from the app, <strong>then</strong> I see a comparison of consumption and achieved savings.
    </td>
    <td>EP-04</td>
  </tr>

  <tr>
    <td>US-20</td>
    <td>Integration with OTAs and booking channels</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to integrate the hotel inventory with Booking.com, Expedia, and other OTAs <strong>so that</strong> I can maximize occupancy and avoid overbooking, while supervising everything from a mobile interface.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Automatic availability synchronization</strong><br>
      <strong>Given that</strong> I change availability in Smart Stay, <strong>when</strong> it is updated, <strong>then</strong> all connected channels are synchronized in less than 5 minutes.<br>
      <strong>Scenario 2: Automatic reservation import</strong><br>
      <strong>Given that</strong> I receive a reservation from an OTA, <strong>when</strong> it is confirmed, <strong>then</strong> it is automatically imported into Smart Stay with all guest information.<br>
      <strong>Scenario 3: Centralized rate management</strong><br>
      <strong>Given that</strong> I want to change prices, <strong>when</strong> I update them in Smart Stay, <strong>then</strong> they are automatically propagated to all configured channels.<br>
      <strong>Scenario 4: Conflict resolution</strong><br>
      <strong>Given that</strong> there is a discrepancy between channels, <strong>when</strong> the system detects it, <strong>then</strong> it immediately notifies me and suggests corrective actions.
    </td>
    <td>EP-05</td>
  </tr>

  <tr>
    <td>US-21</td>
    <td>WhatsApp Business integration</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to use WhatsApp Business integrated with the application <strong>so that</strong> I can communicate directly with guests and manage inquiries before and after their stay.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Automatic welcome messages</strong><br>
      <strong>Given that</strong> a guest confirms their reservation, <strong>when</strong> it is recorded, <strong>then</strong> they receive an automatic WhatsApp message with arrival and contact information.<br>
      <strong>Scenario 2: Pre-arrival inquiries</strong><br>
      <strong>Given that</strong> a guest sends an inquiry through WhatsApp, <strong>when</strong> the message arrives, <strong>then</strong> staff receive a notification in Smart Stay and can respond from the platform.<br>
      <strong>Scenario 3: Service confirmation</strong><br>
      <strong>Given that</strong> the guest requests a service via WhatsApp, <strong>when</strong> it is processed, <strong>then</strong> they receive an automatic confirmation with details and estimated time.<br>
      <strong>Scenario 4: Post-stay follow-up</strong><br>
      <strong>Given that</strong> the guest has already checked out, <strong>when</strong> 1 day passes, <strong>then</strong> they receive a thank-you message and an invitation to evaluate their experience.
    </td>
    <td>EP-05</td>
  </tr>

  <tr>
    <td>US-22</td>
    <td>Digital reputation management</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to manage reviews and digital reputation from the mobile application <strong>so that</strong> I can respond quickly and maintain a good hotel image.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Review consolidation</strong><br>
      <strong>Given that</strong> I enter the reputation section from the app, <strong>when</strong> it loads, <strong>then</strong> I see reviews from Google, TripAdvisor, and OTAs in one place.<br>
      <strong>Scenario 2: Centralized response</strong><br>
      <strong>Given that</strong> I want to reply to a review, <strong>when</strong> I write the response from the app, <strong>then</strong> it is published on the corresponding platform.<br>
      <strong>Scenario 3: Alerts for negative reviews</strong><br>
      <strong>Given that</strong> a review of 3 stars or less is published, <strong>when</strong> the system detects it, <strong>then</strong> I receive an immediate notification.<br>
      <strong>Scenario 4: Sentiment analysis</strong><br>
      <strong>Given that</strong> several reviews are registered, <strong>when</strong> I access the analysis from the app, <strong>then</strong> I can visualize trends, frequent words, and areas for improvement.
    </td>
    <td>EP-05</td>
  </tr>

  <tr>
    <td>US-23</td>
    <td>Digital payment processing</td>
    <td class="user-story-desc"><strong>As an</strong> administrator and guest, <strong>I want</strong> to process digital payments securely from the mobile application using different payment methods <strong>so that</strong> transactions are easier.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Card payment during check-in</strong><br>
      <strong>Given that</strong> the guest performs digital check-in, <strong>when</strong> they enter their card information, <strong>then</strong> a secure pre-authorization is processed and the check-in is confirmed.<br>
      <strong>Scenario 2: Payment for additional services</strong><br>
      <strong>Given that</strong> the guest requests a service, <strong>when</strong> they confirm the order, <strong>then</strong> they can pay immediately from the app using a saved method.<br>
      <strong>Scenario 3: Automatic charge at check-out</strong><br>
      <strong>Given that</strong> the guest performs check-out, <strong>when</strong> they confirm the final charges, <strong>then</strong> the payment is processed and they receive their digital invoice.<br>
      <strong>Scenario 4: Failed payment handling</strong><br>
      <strong>Given that</strong> a payment fails, <strong>when</strong> the error occurs, <strong>then</strong> the guest receives an immediate notification with payment alternatives.
    </td>
    <td>EP-05</td>
  </tr>

  <tr>
    <td>US-24</td>
    <td>Segmented landing page</td>
    <td class="user-story-desc"><strong>As a</strong> visitor, <strong>I want</strong> to access a landing page segmented according to my profile from my mobile device <strong>so that</strong> I can quickly understand Smart Stay’s value.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Information for administrators</strong><br>
      <strong>Given that</strong> I am a hotel administrator, <strong>when</strong> I enter from my smartphone, <strong>then</strong> I see operational benefits, ROI, success stories, and access to a demo.<br>
      <strong>Scenario 2: Information for guests</strong><br>
      <strong>Given that</strong> I am a traveler, <strong>when</strong> I browse from my phone, <strong>then</strong> I see benefits related to comfort, experience, and technology.<br>
      <strong>Scenario 3: Intuitive mobile navigation</strong><br>
      <strong>Given that</strong> I access the landing page, <strong>when</strong> it loads on my phone, <strong>then</strong> I identify my profile and reach relevant information in less than 3 clicks.<br>
      <strong>Scenario 4: Clear calls to action</strong><br>
      <strong>Given that</strong> I am interested in continuing, <strong>when</strong> I review the page from mobile, <strong>then</strong> I find clear buttons to request a demo, contact sales, or access the application.
    </td>
    <td>EP-06</td>
  </tr>

  <tr>
    <td>US-25</td>
    <td>ROI simulator for hotels</td>
    <td class="user-story-desc"><strong>As an</strong> interested hotel administrator, <strong>I want</strong> to use an ROI simulator from my mobile device <strong>so that</strong> I can estimate the return on investment I would obtain with Smart Stay.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Basic ROI calculation</strong><br>
      <strong>Given that</strong> I enter basic data such as number of rooms and average occupancy, <strong>when</strong> I run the simulation from my phone, <strong>then</strong> I obtain estimated annual savings and payback time.<br>
      <strong>Scenario 2: Customization by hotel type</strong><br>
      <strong>Given that</strong> I select the hotel type, <strong>when</strong> I use the mobile simulator, <strong>then</strong> the calculations are adjusted to my segment.<br>
      <strong>Scenario 3: Comparison with current situation</strong><br>
      <strong>Given that</strong> I enter current operating costs, <strong>when</strong> I generate the result, <strong>then</strong> I see a clear comparison between current and projected operation.<br>
      <strong>Scenario 4: Export results</strong><br>
      <strong>Given that</strong> I finish the simulation, <strong>when</strong> I want to save the results, <strong>then</strong> I can export them as a PDF from the mobile device.
    </td>
    <td>EP-06</td>
  </tr>

  <tr>
    <td>US-26</td>
    <td>Success stories and testimonials</td>
    <td class="user-story-desc"><strong>As an</strong> interested visitor, <strong>I want</strong> to see success stories and testimonials from the mobile application or mobile site <strong>so that</strong> I can validate the effectiveness of the solution.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Video testimonials</strong><br>
      <strong>Given that</strong> I access the section from my phone, <strong>when</strong> I browse it, <strong>then</strong> I can watch a video testimonial about the experience of using Smart Stay.<br>
      <strong>Scenario 2: Improvement metrics</strong><br>
      <strong>Given that</strong> I review a success story, <strong>when</strong> I open its details, <strong>then</strong> I see concrete data on cost reduction, satisfaction improvement, and time savings.<br>
      <strong>Scenario 3: Filter by hotel type</strong><br>
      <strong>Given that</strong> I want references similar to my business, <strong>when</strong> I filter the cases from mobile, <strong>then</strong> I see the most relevant ones for my profile.<br>
      <strong>Scenario 4: Request more information</strong><br>
      <strong>Given that</strong> I am interested in a specific case, <strong>when</strong> I press the contact option, <strong>then</strong> I can request additional information directly from my phone.
    </td>
    <td>EP-06</td>
  </tr>

  <tr>
    <td>US-27</td>
    <td>Demo request and commercial contact</td>
    <td class="user-story-desc"><strong>As an</strong> interested visitor, <strong>I want</strong> to request a demo and contact the sales team from any device in a simple and fast way <strong>so that</strong> I can explore Smart Stay.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Demo form</strong><br>
      <strong>Given that</strong> I want to see a demonstration, <strong>when</strong> I complete the form on the landing page from any device, <strong>then</strong> I receive immediate confirmation.<br>
      <strong>Scenario 2: Automatic scheduling</strong><br>
      <strong>Given that</strong> I submit the request, <strong>when</strong> the registration is completed, <strong>then</strong> I can schedule an appointment in the available calendar.<br>
      <strong>Scenario 3: Accessible contact information</strong><br>
      <strong>Given that</strong> I prefer direct contact, <strong>when</strong> I review the commercial section from any device, <strong>then</strong> I find the team’s phone number, email, and WhatsApp.<br>
      <strong>Scenario 4: Automatic follow-up</strong><br>
      <strong>Given that</strong> I requested information, <strong>when</strong> 48 hours pass without the sales team contacting me, <strong>then</strong> I receive an automatic follow-up email.
    </td>
    <td>EP-06</td>
  </tr>

  <tr>
    <td>US-28</td>
    <td>Corporate information and values</td>
    <td class="user-story-desc"><strong>As a</strong> visitor, <strong>I want</strong> to know Smart Stay’s mission, vision, and values from a mobile interface <strong>so that</strong> I can understand the company’s philosophy.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Complete “About Us” section</strong><br>
      <strong>Given that</strong> I am looking for institutional information, <strong>when</strong> I enter the section from my smartphone, <strong>then</strong> I find the company’s mission, vision, values, and history.<br>
      <strong>Scenario 2: Team and leadership</strong><br>
      <strong>Given that</strong> I want to know the team, <strong>when</strong> I browse the app or mobile site, <strong>then</strong> I see information about founders and key leaders.<br>
      <strong>Scenario 3: Commitment to sustainability</strong><br>
      <strong>Given that</strong> environmental impact matters to me, <strong>when</strong> I review the information, <strong>then</strong> I find the company’s commitment to sustainability and energy efficiency.<br>
      <strong>Scenario 4: Certifications and recognitions</strong><br>
      <strong>Given that</strong> I want to validate the company’s quality, <strong>when</strong> I review its credentials, <strong>then</strong> I find certifications and recognitions visible from mobile.
    </td>
    <td>EP-06</td>
  </tr>

  <tr>
    <td>US-29</td>
    <td>RESTful API for room management</td>
    <td class="user-story-desc"><strong>As a</strong> developer, <strong>I want</strong> to access RESTful endpoints related to rooms from a mobile or development environment <strong>so that</strong> I can integrate Smart Stay with other systems.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Retrieve available rooms</strong><br>
      <strong>Given that</strong> I make a GET request to the corresponding endpoint, <strong>when</strong> the system processes it, <strong>then</strong> I receive a list of rooms with availability and prices.<br>
      <strong>Scenario 2: Update room status</strong><br>
      <strong>Given that</strong> I make a PUT request with a new status, <strong>when</strong> the system processes it, <strong>then</strong> the room is updated correctly.<br>
      <strong>Scenario 3: Create new reservation</strong><br>
      <strong>Given that</strong> I make a POST request with valid data, <strong>when</strong> the system processes it, <strong>then</strong> the reservation is created and a unique identifier is returned.<br>
      <strong>Scenario 4: Error handling</strong><br>
      <strong>Given that</strong> I send invalid data, <strong>when</strong> the system processes it, <strong>then</strong> I receive a clear and descriptive error.
    </td>
    <td>EP-07</td>
  </tr>

  <tr>
    <td>US-30</td>
    <td>API for IoT device control</td>
    <td class="user-story-desc"><strong>As a</strong> developer, <strong>I want</strong> to use endpoints from mobile applications or external systems <strong>so that</strong> I can control room IoT devices.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Check current device status</strong><br>
      <strong>Given that</strong> I make a request to the corresponding endpoint, <strong>when</strong> it is processed, <strong>then</strong> I obtain the current status of temperature, lights, and blinds.<br>
      <strong>Scenario 2: Control temperature</strong><br>
      <strong>Given that</strong> I send a desired temperature, <strong>when</strong> the request is valid, <strong>then</strong> the system adjusts the room climate.<br>
      <strong>Scenario 3: Control lighting</strong><br>
      <strong>Given that</strong> I send a lighting configuration, <strong>when</strong> the system processes it, <strong>then</strong> the devices are updated according to the submitted parameters.<br>
      <strong>Scenario 4: Check change history</strong><br>
      <strong>Given that</strong> I request the device logs, <strong>when</strong> the query is processed, <strong>then</strong> I receive the history of changes made.
    </td>
    <td>EP-07</td>
  </tr>

  <tr>
    <td>US-31</td>
    <td>API authentication and authorization</td>
    <td class="user-story-desc"><strong>As a</strong> developer, <strong>I want</strong> a secure authentication and authorization system <strong>so that</strong> I can access Smart Stay services from mobile applications or external integrations.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Obtain access token</strong><br>
      <strong>Given that</strong> I send valid credentials, <strong>when</strong> I request authentication, <strong>then</strong> I receive a token with an expiration time.<br>
      <strong>Scenario 2: Access with valid token</strong><br>
      <strong>Given that</strong> I include a valid token in the request, <strong>when</strong> I access a protected endpoint, <strong>then</strong> I receive a successful response.<br>
      <strong>Scenario 3: Expired token</strong><br>
      <strong>Given that</strong> the token has already expired, <strong>when</strong> I make a request, <strong>then</strong> I receive a 401 error with a clear message.<br>
      <strong>Scenario 4: Different access levels</strong><br>
      <strong>Given that</strong> I have limited permissions, <strong>when</strong> I attempt an unauthorized action, <strong>then</strong> I receive a 403 error.
    </td>
    <td>EP-07</td>
  </tr>

  <tr>
    <td>US-32</td>
    <td>Interactive API documentation</td>
    <td class="user-story-desc"><strong>As a</strong> developer, <strong>I want</strong> to access interactive documentation accessible from mobile or desktop devices <strong>so that</strong> I can easily integrate with Smart Stay.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Explore available endpoints</strong><br>
      <strong>Given that</strong> I enter the documentation, <strong>when</strong> I browse it, <strong>then</strong> I see endpoints organized by category.<br>
      <strong>Scenario 2: Test endpoints live</strong><br>
      <strong>Given that</strong> I use the test option, <strong>when</strong> I send a request, <strong>then</strong> I can see the response directly.<br>
      <strong>Scenario 3: Code examples</strong><br>
      <strong>Given that</strong> I review an endpoint, <strong>when</strong> I access its details, <strong>then</strong> I find examples in several languages.<br>
      <strong>Scenario 4: Data schemas</strong><br>
      <strong>Given that</strong> I need to understand the structure, <strong>when</strong> I review the documentation, <strong>then</strong> I see complete request and response schemas.
    </td>
    <td>EP-07</td>
  </tr>

  <tr>
    <td>US-33</td>
    <td>Webhooks for real-time events</td>
    <td class="user-story-desc"><strong>As a</strong> developer, <strong>I want</strong> to configure webhooks <strong>so that</strong> I can receive automatic notifications of important events and synchronize mobile applications or external systems.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Configure webhook</strong><br>
      <strong>Given that</strong> I register a URL and associated events, <strong>when</strong> I save the configuration, <strong>then</strong> the system sends notifications to that endpoint.<br>
      <strong>Scenario 2: Notification for new reservation</strong><br>
      <strong>Given that</strong> there is a webhook for reservations, <strong>when</strong> a new one is created, <strong>then</strong> the system automatically sends the information to the registered endpoint.<br>
      <strong>Scenario 3: Automatic retries</strong><br>
      <strong>Given that</strong> the endpoint does not respond, <strong>when</strong> delivery fails, <strong>then</strong> the system automatically retries several times.<br>
      <strong>Scenario 4: Security verification</strong><br>
      <strong>Given that</strong> I receive the webhook, <strong>when</strong> I verify the signature, <strong>then</strong> I can confirm that the event truly comes from Smart Stay.
    </td>
    <td>EP-07</td>
  </tr>

  <tr>
    <td>US-34</td>
    <td>Mobile push notification system</td>
    <td class="user-story-desc"><strong>As a</strong> guest, <strong>I want</strong> to receive push notifications on my smartphone about reservations, requests, and service statuses <strong>so that</strong> I can stay informed in real time.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Reservation confirmation</strong><br>
      <strong>Given that</strong> I make a reservation, <strong>when</strong> it is confirmed, <strong>then</strong> I receive an immediate push notification with details and next steps.<br>
      <strong>Scenario 2: Check-in reminder</strong><br>
      <strong>Given that</strong> my arrival is in 24 hours, <strong>when</strong> that moment arrives, <strong>then</strong> I receive a notification with a direct link to start digital check-in.<br>
      <strong>Scenario 3: Service updates</strong><br>
      <strong>Given that</strong> I requested room service, <strong>when</strong> its status changes, <strong>then</strong> I receive a notification with the updated progress.<br>
      <strong>Scenario 4: Preference settings</strong><br>
      <strong>Given that</strong> I want to control my notifications, <strong>when</strong> I access the settings, <strong>then</strong> I can choose which types of alerts to receive and at what times.
    </td>
    <td>EP-08</td>
  </tr>

  <tr>
    <td>US-35</td>
    <td>Automatic notifications for staff</td>
    <td class="user-story-desc"><strong>As a</strong> hotel staff member, <strong>I want</strong> to receive automatic notifications on my mobile device about assigned tasks and important operational changes <strong>so that</strong> I can respond quickly.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: New assigned task</strong><br>
      <strong>Given that</strong> the administrator assigns me a task, <strong>when</strong> it is created, <strong>then</strong> I receive an immediate notification with details, priority, and deadline.<br>
      <strong>Scenario 2: Priority change</strong><br>
      <strong>Given that</strong> a task becomes high priority, <strong>when</strong> it is updated, <strong>then</strong> I receive a special notification that requires read confirmation.<br>
      <strong>Scenario 3: Deadline reminders</strong><br>
      <strong>Given that</strong> I have a pending task, <strong>when</strong> the deadline approaches, <strong>then</strong> I receive a reminder 2 hours before.<br>
      <strong>Scenario 4: Operational emergencies</strong><br>
      <strong>Given that</strong> an emergency occurs, <strong>when</strong> it is reported, <strong>then</strong> the corresponding staff receive an immediate alert.
    </td>
    <td>EP-08</td>
  </tr>

  <tr>
    <td>US-36</td>
    <td>Automated and personalized emails</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to send automated and personalized emails to guests at different stages of their experience <strong>so that</strong> I can improve communication and loyalty.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Pre-arrival welcome email</strong><br>
      <strong>Given that</strong> a guest confirms their reservation, <strong>when</strong> 24 hours pass, <strong>then</strong> they receive an email with hotel information, available services, and an arrival guide.<br>
      <strong>Scenario 2: Email during the stay</strong><br>
      <strong>Given that</strong> the guest has stayed 2 or more days at the hotel, <strong>when</strong> the second day arrives, <strong>then</strong> they receive an email with local recommendations and special services.<br>
      <strong>Scenario 3: Post-stay and loyalty email</strong><br>
      <strong>Given that</strong> the guest has already checked out, <strong>when</strong> one week passes, <strong>then</strong> they receive a thank-you email with a special offer for their next visit.<br>
      <strong>Scenario 4: Segmented campaigns</strong><br>
      <strong>Given that</strong> I want to run a specific campaign, <strong>when</strong> I select criteria such as VIP guests or season, <strong>then</strong> I can send personalized emails to that segment.
    </td>
    <td>EP-08</td>
  </tr>

  <tr>
    <td>US-37</td>
    <td>Smart alerts and escalation</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to receive smart alerts about operational problems and have them automatically escalated if they are not handled on time <strong>so that</strong> I can ensure a timely response.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Alert for low satisfaction</strong><br>
      <strong>Given that</strong> a guest rates 2 stars or less, <strong>when</strong> they submit the evaluation, <strong>then</strong> I receive an immediate alert to take action.<br>
      <strong>Scenario 2: Critical technical problem</strong><br>
      <strong>Given that</strong> an IoT device stops responding for more than 10 minutes, <strong>when</strong> the system detects it, <strong>then</strong> I receive an alert with information about the problem and the affected room.<br>
      <strong>Scenario 3: Automatic escalation</strong><br>
      <strong>Given that</strong> an alert is not handled within the defined time, <strong>when</strong> that limit is exceeded, <strong>then</strong> it is automatically escalated to the supervisor or manager.<br>
      <strong>Scenario 4: Revenue and occupancy alerts</strong><br>
      <strong>Given that</strong> occupancy is below expectations, <strong>when</strong> the system detects that trend, <strong>then</strong> I receive an alert with adjustment suggestions.
    </td>
    <td>EP-08</td>
  </tr>

  <tr>
    <td>US-38</td>
    <td>Unified communication dashboard</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to have a centralized communication dashboard accessible from the mobile application <strong>so that</strong> I can manage all guest interactions from one place.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Unified conversation view</strong><br>
      <strong>Given that</strong> I enter the communication dashboard, <strong>when</strong> it loads, <strong>then</strong> I see all active conversations from different channels in a single interface.<br>
      <strong>Scenario 2: Respond from the central dashboard</strong><br>
      <strong>Given that</strong> a guest sends a message via WhatsApp, <strong>when</strong> I respond from the dashboard, <strong>then</strong> the response is automatically sent through the original channel.<br>
      <strong>Scenario 3: Unified guest history</strong><br>
      <strong>Given that</strong> I select a guest, <strong>when</strong> I open their communication profile, <strong>then</strong> I see the complete interaction history regardless of the channel.<br>
      <strong>Scenario 4: Conversation assignment</strong><br>
      <strong>Given that</strong> a complex inquiry arrives, <strong>when</strong> I decide to forward it, <strong>then</strong> I can assign it to specialized staff who receive the corresponding notification.
    </td>
    <td>EP-08</td>
  </tr>

  <tr>
    <td>US-39</td>
    <td>Native mobile application for staff</td>
    <td class="user-story-desc"><strong>As a</strong> hotel staff member, <strong>I want</strong> a native mobile application <strong>so that</strong> I can manage my tasks and communications while moving around the hotel.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Mobile task list</strong><br>
      <strong>Given that</strong> I open the staff application, <strong>when</strong> it loads, <strong>then</strong> I see my pending tasks organized by priority.<br>
      <strong>Scenario 2: Status update</strong><br>
      <strong>Given that</strong> I finish a task, <strong>when</strong> I mark it as completed from the app, <strong>then</strong> the change is synchronized immediately with the central system.<br>
      <strong>Scenario 3: Communication with administration</strong><br>
      <strong>Given that</strong> I have a question or problem, <strong>when</strong> I use the application chat, <strong>then</strong> I can communicate with administration in real time.<br>
      <strong>Scenario 4: Incident reporting</strong><br>
      <strong>Given that</strong> I find a problem, <strong>when</strong> I report it from the app with a photo and location, <strong>then</strong> an incident ticket is automatically created.
    </td>
    <td>EP-03</td>
  </tr>

  <tr>
    <td>US-40</td>
    <td>Data backup and recovery</td>
    <td class="user-story-desc"><strong>As a</strong> technical administrator, <strong>I want</strong> the system to allow monitoring of backups and recovery from a mobile interface <strong>so that</strong> I can guarantee operational continuity.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Automatic daily backup</strong><br>
      <strong>Given that</strong> the operational day ends, <strong>when</strong> midnight arrives, <strong>then</strong> the system creates an automatic backup copy.<br>
      <strong>Scenario 2: Integrity verification</strong><br>
      <strong>Given that</strong> a backup is generated, <strong>when</strong> the process finishes, <strong>then</strong> the system validates the integrity of the information.<br>
      <strong>Scenario 3: Recovery in case of failure</strong><br>
      <strong>Given that</strong> a critical failure occurs, <strong>when</strong> I start the recovery process, <strong>then</strong> the system restores operation with the most recent backup.<br>
      <strong>Scenario 4: Error notification</strong><br>
      <strong>Given that</strong> the backup process fails, <strong>when</strong> the system detects the problem, <strong>then</strong> administrators receive an alert in the mobile app.
    </td>
    <td>EP-07</td>
  </tr>

  <tr>
    <td>US-41</td>
    <td>System monitoring and logs</td>
    <td class="user-story-desc"><strong>As a</strong> technical administrator, <strong>I want</strong> to monitor system performance and review logs from a mobile application <strong>so that</strong> I can detect and solve problems quickly.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Performance dashboard</strong><br>
      <strong>Given that</strong> I access the monitoring section from the app, <strong>when</strong> it loads, <strong>then</strong> I see metrics such as response time, CPU usage, memory usage, and errors.<br>
      <strong>Scenario 2: Performance alerts</strong><br>
      <strong>Given that</strong> response time exceeds the defined limit, <strong>when</strong> the system detects it, <strong>then</strong> I receive an automatic alert.<br>
      <strong>Scenario 3: Centralized logs</strong><br>
      <strong>Given that</strong> I need to investigate a problem, <strong>when</strong> I enter the log history from mobile, <strong>then</strong> I can filter by date, user, action, or error level.<br>
      <strong>Scenario 4: Trend analysis</strong><br>
      <strong>Given that</strong> I want to optimize performance, <strong>when</strong> I review historical metrics, <strong>then</strong> I can identify patterns and bottlenecks.
    </td>
    <td>EP-07</td>
  </tr>

  <tr>
    <td>US-42</td>
    <td>Multi-hotel configuration for chains</td>
    <td class="user-story-desc"><strong>As a</strong> hotel chain administrator, <strong>I want</strong> to manage multiple properties from a mobile application <strong>so that</strong> I can centralize operations with independent configurations.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Consolidated chain view</strong><br>
      <strong>Given that</strong> I manage several hotels, <strong>when</strong> I access the master dashboard from the app, <strong>then</strong> I see consolidated KPIs with details by property.<br>
      <strong>Scenario 2: Per-hotel configuration</strong><br>
      <strong>Given that</strong> each hotel has different needs, <strong>when</strong> I configure one from the app, <strong>then</strong> I can customize services, pricing, and operations without affecting the others.<br>
      <strong>Scenario 3: Shared staff</strong><br>
      <strong>Given that</strong> there are employees who work in several hotels, <strong>when</strong> I assign them from the app, <strong>then</strong> they can access only the authorized properties.<br>
      <strong>Scenario 4: Consolidated reports</strong><br>
      <strong>Given that</strong> I need a global analysis, <strong>when</strong> I generate reports from mobile, <strong>then</strong> I obtain individual metrics and comparisons between hotels.
    </td>
    <td>EP-02</td>
  </tr>

  <tr>
    <td>US-43</td>
    <td>Integration with existing PMS systems</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to integrate Smart Stay with my current PMS <strong>so that</strong> I can migrate progressively without interrupting operations, while being able to supervise this integration from the mobile app.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Bidirectional synchronization</strong><br>
      <strong>Given that</strong> I have an existing PMS, <strong>when</strong> I configure the integration, <strong>then</strong> reservations are synchronized automatically in both directions.<br>
      <strong>Scenario 2: Gradual migration of functionalities</strong><br>
      <strong>Given that</strong> I want to adopt Smart Stay progressively, <strong>when</strong> I activate specific modules, <strong>then</strong> they can coexist with my current PMS.<br>
      <strong>Scenario 3: Consistency validation</strong><br>
      <strong>Given that</strong> there is data in both systems, <strong>when</strong> it is synchronized, <strong>then</strong> I receive alerts if discrepancies are detected.<br>
      <strong>Scenario 4: Access to the previous system</strong><br>
      <strong>Given that</strong> I am in transition, <strong>when</strong> I complete the migration, <strong>then</strong> I keep read-only access to the previous PMS for a defined period of time.
    </td>
    <td>EP-05</td>
  </tr>

  <tr>
    <td>US-44</td>
    <td>Brand customization per hotel</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to customize the application interface and communications with my hotel’s brand <strong>so that</strong> I can maintain visual and identity consistency.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Customization of colors and logo</strong><br>
      <strong>Given that</strong> I want to adapt the appearance, <strong>when</strong> I upload my logo and define colors, <strong>then</strong> the entire web and mobile interface is updated with my hotel’s visual identity.<br>
      <strong>Scenario 2: Branded personalized emails</strong><br>
      <strong>Given that</strong> automatic communications are sent, <strong>when</strong> they reach the guest, <strong>then</strong> they include the hotel’s logo, colors, and personalized message.<br>
      <strong>Scenario 3: Customized landing page</strong><br>
      <strong>Given that</strong> guests access digital services, <strong>when</strong> they enter, <strong>then</strong> they see an interface completely aligned with the hotel brand.<br>
      <strong>Scenario 4: Message configuration</strong><br>
      <strong>Given that</strong> I want to adapt communication, <strong>when</strong> I configure templates, <strong>then</strong> I can adjust the tone and content of automatic messages.
    </td>
    <td>EP-03</td>
  </tr>

  <tr>
    <td>US-45</td>
    <td>Integrated loyalty program</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to manage a loyalty program for recurring guests from the application and system <strong>so that</strong> I can offer automatic benefits and increase retention.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Automatic point accumulation</strong><br>
      <strong>Given that</strong> the guest completes a stay, <strong>when</strong> they check out, <strong>then</strong> they automatically accumulate points according to their total spending and duration.<br>
      <strong>Scenario 2: Tier-based benefits</strong><br>
      <strong>Given that</strong> the guest reaches a VIP level, <strong>when</strong> they make a new reservation, <strong>then</strong> they receive automatic benefits such as an upgrade, late check-out, or amenities.<br>
      <strong>Scenario 3: Personalized offers</strong><br>
      <strong>Given that</strong> guest history exists, <strong>when</strong> a likely travel date approaches, <strong>then</strong> they receive special offers based on their preferences.<br>
      <strong>Scenario 4: Benefit redemption</strong><br>
      <strong>Given that</strong> the guest has enough points, <strong>when</strong> they want to use them from the app, <strong>then</strong> they can redeem them for services, upgrades, or free nights.
    </td>
    <td>EP-03</td>
  </tr>

  <tr>
    <td>US-46</td>
    <td>Event and conference management</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to manage events and conferences from the mobile application <strong>so that</strong> I can offer specific functionalities for groups and organizers.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Create group event</strong><br>
      <strong>Given that</strong> I receive an event request, <strong>when</strong> I register it from the app, <strong>then</strong> I can define special rates, block rooms, and assign services.<br>
      <strong>Scenario 2: Mass check-in</strong><br>
      <strong>Given that</strong> event participants arrive, <strong>when</strong> they start check-in from the app, <strong>then</strong> they can use a special code to speed up the process.<br>
      <strong>Scenario 3: Group communication</strong><br>
      <strong>Given that</strong> there is an active event, <strong>when</strong> I need to send information, <strong>then</strong> I can send mass messages only to its participants.<br>
      <strong>Scenario 4: Consolidated billing</strong><br>
      <strong>Given that</strong> the event ends, <strong>when</strong> I generate the billing from the app, <strong>then</strong> I can issue a master invoice or individual invoices according to the configuration.
    </td>
    <td>EP-02</td>
  </tr>

  <tr>
    <td>US-47</td>
    <td>Predictive IoT maintenance</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to receive predictive maintenance alerts and recommendations in the mobile application <strong>so that</strong> I can reduce failures and downtime.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Continuous monitoring</strong><br>
      <strong>Given that</strong> IoT devices are installed, <strong>when</strong> they are operating, <strong>then</strong> the system continuously monitors their performance, consumption, and usage.<br>
      <strong>Scenario 2: Predictive alerts</strong><br>
      <strong>Given that</strong> a piece of equipment shows signs of wear, <strong>when</strong> the system detects an anomaly, <strong>then</strong> I receive an alert with a preventive recommendation.<br>
      <strong>Scenario 3: Automatic scheduling</strong><br>
      <strong>Given that</strong> maintenance is required, <strong>when</strong> I accept the recommendation from the app, <strong>then</strong> the intervention is automatically scheduled.<br>
      <strong>Scenario 4: Performance history</strong><br>
      <strong>Given that</strong> I want to review equipment behavior, <strong>when</strong> I check the section from mobile, <strong>then</strong> I see the complete history and maintenance performed.
    </td>
    <td>EP-04</td>
  </tr>

  <tr>
    <td>US-48</td>
    <td>Competitor analysis and dynamic pricing</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to analyze competitor prices and adjust rates from the mobile application <strong>so that</strong> I can optimize revenue and occupancy.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Competitor price monitoring</strong><br>
      <strong>Given that</strong> I configure competitor hotels, <strong>when</strong> the system analyzes their prices, <strong>then</strong> I see daily comparisons from the app.<br>
      <strong>Scenario 2: Price suggestions</strong><br>
      <strong>Given that</strong> market conditions change, <strong>when</strong> the system detects variations, <strong>then</strong> I receive rate adjustment recommendations.<br>
      <strong>Scenario 3: Automatic rate adjustment</strong><br>
      <strong>Given that</strong> I activate dynamic pricing, <strong>when</strong> certain conditions are met, <strong>then</strong> the system updates rates within the allowed ranges.<br>
      <strong>Scenario 4: Elasticity analysis</strong><br>
      <strong>Given that</strong> price changes are recorded, <strong>when</strong> I generate the analysis from the app, <strong>then</strong> I see the impact on occupancy and revenue.
    </td>
    <td>EP-04</td>
  </tr>

  <tr>
    <td>US-49</td>
    <td>Regulatory compliance and automated auditing</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to consult compliance and audit reports from the mobile application <strong>so that</strong> I can facilitate regulatory reviews and ensure traceability.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Automatic regulatory reports</strong><br>
      <strong>Given that</strong> legal obligations exist, <strong>when</strong> the corresponding period ends, <strong>then</strong> the system automatically generates the required reports.<br>
      <strong>Scenario 2: Full traceability</strong><br>
      <strong>Given that</strong> I need an audit, <strong>when</strong> I export information from the app, <strong>then</strong> I obtain the transaction and change history with timestamps.<br>
      <strong>Scenario 3: Tax validation</strong><br>
      <strong>Given that</strong> payments are recorded, <strong>when</strong> they are processed, <strong>then</strong> the system validates that they comply with tax requirements.<br>
      <strong>Scenario 4: Organized digital archive</strong><br>
      <strong>Given that</strong> I must review documents for an audit, <strong>when</strong> I access them from the app, <strong>then</strong> I find files organized by period, type, and guest.
    </td>
    <td>EP-04</td>
  </tr>

  <tr>
    <td>US-50</td>
    <td>Integration with security systems</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to integrate Smart Stay with the hotel’s security systems <strong>so that</strong> I can automate access management and improve operational control.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Automatic generation of access code</strong><br>
      <strong>Given that</strong> the guest completes digital check-in, <strong>when</strong> it is confirmed, <strong>then</strong> the system automatically generates a unique code for their room with a defined validity period.<br>
      <strong>Scenario 2: Automatic revocation after check-out</strong><br>
      <strong>Given that</strong> the guest completes check-out, <strong>when</strong> departure is confirmed, <strong>then</strong> all their access codes are automatically revoked.<br>
      <strong>Scenario 3: Temporary access for staff</strong><br>
      <strong>Given that</strong> a staff member needs to enter a room for cleaning or maintenance, <strong>when</strong> the task is assigned, <strong>then</strong> they receive a temporary code valid only during their shift.<br>
      <strong>Scenario 4: Access logs and alerts</strong><br>
      <strong>Given that</strong> any access code is used, <strong>when</strong> entry occurs, <strong>then</strong> it is recorded in a central log and alerts are generated for after-hours access.
    </td>
    <td>EP-05</td>
  </tr>

  <tr>
    <td>US-51</td>
    <td>Room booking by the guest</td>
    <td class="user-story-desc"><strong>As a</strong> guest, <strong>I want</strong> to search for available rooms by dates and book one from the application <strong>so that</strong> I can secure my stay without calling the hotel.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Search available rooms</strong><br>
      <strong>Given that</strong> I select a hotel and my check-in and check-out dates, <strong>when</strong> I search, <strong>then</strong> I see only the rooms available for the whole stay with their price per night and the total for the stay.<br>
      <strong>Scenario 2: Successful booking</strong><br>
      <strong>Given that</strong> I choose an available room, <strong>when</strong> I confirm the booking, <strong>then</strong> the booking is created in “pending payment” status with a unique code, and I receive an email with the total amount, the payment instructions (Yape, Plin, or bank transfer), and a 24-hour payment deadline.<br>
      <strong>Scenario 3: Room no longer available</strong><br>
      <strong>Given that</strong> another guest booked the same room for overlapping dates, <strong>when</strong> I try to confirm, <strong>then</strong> the system rejects the booking with a clear message and suggests searching again.<br>
      <strong>Scenario 4: Invalid dates</strong><br>
      <strong>Given that</strong> I enter a check-out date that is not after the check-in date, or a check-in date in the past, <strong>when</strong> I try to search, <strong>then</strong> the application shows a validation error and does not allow me to continue.
    </td>
    <td>EP-03</td>
  </tr>
  <tr>
    <td>US-52</td>
    <td>Two-factor authentication for staff</td>
    <td class="user-story-desc"><strong>As a</strong> hotel staff member, <strong>I want</strong> to protect my account with a second authentication factor from an authenticator app <strong>so that</strong> nobody can access the hotel operations with only my password.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Mandatory enrollment</strong><br>
      <strong>Given that</strong> I am a staff member without two-factor authentication, <strong>when</strong> I sign in with a correct password, <strong>then</strong> I must set up an authenticator app by scanning a QR code before accessing the system.<br>
      <strong>Scenario 2: Sign in with a code</strong><br>
      <strong>Given that</strong> I have two-factor authentication enabled, <strong>when</strong> I enter a valid 6-digit code, <strong>then</strong> I access my dashboard; <strong>and when</strong> the code is invalid, <strong>then</strong> I see an error and the failed attempt counts toward the account lockout.<br>
      <strong>Scenario 3: Recovery codes</strong><br>
      <strong>Given that</strong> I lost access to my authenticator app, <strong>when</strong> I enter one of my recovery codes, <strong>then</strong> I access the system and that code can no longer be used.<br>
      <strong>Scenario 4: Reset by the administrator</strong><br>
      <strong>Given that</strong> a staff member lost both their device and their recovery codes, <strong>when</strong> the administrator resets their two-factor authentication, <strong>then</strong> the staff member must enroll again at the next sign-in and the action is recorded in the audit log.
    </td>
    <td>EP-01</td>
  </tr>
  <tr>
    <td>US-53</td>
    <td>Hotel and room setup</td>
    <td class="user-story-desc"><strong>As an</strong> administrator, <strong>I want</strong> to register my hotel and set up its room types and rooms with their prices from the application <strong>so that</strong> guests can find and book them.</td>
    <td class="acceptance-criteria">
      <strong>Scenario 1: Register my hotel</strong><br>
      <strong>Given that</strong> I am an administrator without a hotel, <strong>when</strong> I register my hotel with its name, address, city, country, type and description, <strong>then</strong> the hotel is created and assigned to me; <strong>and when</strong> I already manage a hotel, <strong>then</strong> the system rejects a second one with a clear message.<br>
      <strong>Scenario 2: Create room types</strong><br>
      <strong>Given that</strong> my hotel is registered, <strong>when</strong> I create a room type with its name and description, <strong>then</strong> it becomes available to classify my rooms.<br>
      <strong>Scenario 3: Create rooms with price</strong><br>
      <strong>Given that</strong> I have room types, <strong>when</strong> I create a room with a number that is unique in my hotel, its type and a price per night greater than zero, <strong>then</strong> the room is created with the "available" status; <strong>and when</strong> a required field is missing, the number is repeated or the price is not valid, <strong>then</strong> I see which field must be corrected and nothing is saved.<br>
      <strong>Scenario 4: Edit or delete rooms</strong><br>
      <strong>Given that</strong> a room exists, <strong>when</strong> I change its price or data, <strong>then</strong> new bookings use the new price while existing bookings keep the price they were created with; <strong>and when</strong> I try to delete a room with pending or confirmed bookings, <strong>then</strong> the system prevents it and explains why.
    </td>
    <td>EP-02</td>
  </tr>
</table>


## 3.3. Product Backlog

<table border="1" cellpadding="8" cellspacing="0">
  <thead>
    <tr>
      <th>Order</th>
      <th>User Story Id</th>
      <th>Title</th>
      <th>Description</th>
      <th>Story Points (1 / 2 / 3 / 5 / 8)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <td>US-01</td>
      <td>User registration with validation</td>
      <td><strong>As</strong> a new user, <strong>I want</strong> to register in Smart Stay by validating my email <strong>to</strong> access functionalities according to my role.</td>
      <td>3</td>
    </tr>
    <tr>
      <td>2</td>
      <td>US-02</td>
      <td>Secure login</td>
      <td><strong>As</strong> a registered user, <strong>I want</strong> to login securely <strong>to</strong> access my personalized dashboard according to my role.</td>
      <td>3</td>
    </tr>
    <tr>
      <td>3</td>
      <td>US-04</td>
      <td>Password recovery</td>
      <td><strong>As</strong> a user, <strong>I want</strong> to recover my password via email <strong>to</strong> regain access to my account.</td>
      <td>2</td>
    </tr>
    <tr>
      <td>4</td>
      <td>US-52</td>
      <td>Two-factor authentication for staff</td>
      <td><strong>As</strong> a hotel staff member, <strong>I want</strong> to protect my account with a second authentication factor <strong>to</strong> prevent access to hotel operations with only my password.</td>
      <td>5</td>
    </tr>
    <tr>
      <td>5</td>
      <td>US-03</td>
      <td>Profile and role management</td>
      <td><strong>As</strong> an administrator, <strong>I want</strong> to manage users and assign them roles (reception, housekeeping or maintenance) <strong>to</strong> control access to different functionalities.</td>
      <td>5</td>
    </tr>
    <tr>
      <td>6</td>
      <td>US-53</td>
      <td>Hotel and room setup</td>
      <td><strong>As</strong> an administrator, <strong>I want</strong> to register my hotel and set up its room types and rooms with prices <strong>to</strong> let guests find and book them.</td>
      <td>5</td>
    </tr>
    <tr>
      <td>7</td>
      <td>US-06</td>
      <td>Room and status management</td>
      <td><strong>As</strong> an administrator, <strong>I want</strong> to manage room statuses <strong>to</strong> keep the hotel's daily operations up to date.</td>
      <td>5</td>
    </tr>
    <tr>
      <td>8</td>
      <td>US-51</td>
      <td>Room booking by the guest</td>
      <td><strong>As</strong> a guest, <strong>I want</strong> to search for available rooms by dates and book one <strong>to</strong> secure my stay without calling the hotel.</td>
      <td>5</td>
    </tr>
    <tr>
      <td>9</td>
      <td>US-07</td>
      <td>Centralized reservation management</td>
      <td><strong>As</strong> an administrator, <strong>I want</strong> to manage all reservations <strong>to</strong> avoid overbooking and optimize hotel occupancy.</td>
      <td>8</td>
    </tr>
    <tr>
      <td>10</td>
      <td>US-24</td>
      <td>Segmented landing page</td>
      <td><strong>As</strong> a visitor, <strong>I want</strong> to find specific information according to my profile (hotel administrator or guest) <strong>to</strong> understand Smart Stay's value.</td>
      <td>5</td>
    </tr>
    <tr>
      <td>11</td>
      <td>US-26</td>
      <td>Success stories and testimonials</td>
      <td><strong>As</strong> an interested visitor, <strong>I want</strong> to see success stories and testimonials from hotels using Smart Stay <strong>to</strong> validate solution effectiveness.</td>
      <td>5</td>
    </tr>
    <tr>
      <td>12</td>
      <td>US-27</td>
      <td>Demo request and commercial contact</td>
      <td><strong>As</strong> an interested visitor, <strong>I want</strong> to request a demonstration and contact the sales team easily and quickly <strong>to</strong> explore Smart Stay solutions.</td>
      <td>3</td>
    </tr>
    <tr>
      <td>13</td>
      <td>US-28</td>
      <td>Corporate information and values</td>
      <td><strong>As</strong> a visitor, <strong>I want</strong> to know Smart Stay's mission, vision and values <strong>to</strong> understand the company's philosophy.</td>
      <td>2</td>
    </tr>
  </tbody>
</table>

## 3.4. Impact Mapping

#### Impact Mapping Segmento 1: Hotel Administrador

![impactmaphotel.png](assets/chapter-3/impact-mapping/impact-map-hotel.png)

#### Impact Mapping Segmento 2: Traveler

![impactmaptraveler.png](assets/chapter-3/impact-mapping/impact-map-traveler.png)

### Mapa de impacto integrado

<div align="center">
<img src="assets/chapter-3/impact-mapping/impact-mapping-overview.png" alt="impact mapping" style="max-width: 90%; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.2);">
</div>

---

<div style="page-break-after: always;"></div>

# Capítulo IV: Product Design

## 4.1. Style Guidelines

Nuestra base es establecer la identidad visual y de diseño de Smart Stay, asegurando coherencia, claridad y usabilidad en todos los puntos de contacto de la marca, tanto en medios digitales como en experiencias del usuario.

Objetivo:
- Alinear la comunicación visual y de producto con la misión de la startup.
-	Garantizar una experiencia de usuario clara, accesible y atractiva.
-	Facilitar la integración de diseño en web y aplicaciones móviles con un lenguaje unificado.

### 4.1.1. General Style Guidelines

**Branding**

- Logo Smart Stay: El logo principal de la startup con el que se muestra ante el público.

![logo.png](assets/chapter-4/style-guidelines/branding/smartstay-logo.png)

- Logo Modo Oscuro: Este logo es creado para contrastar en fondos oscuros, lo cual permite la protección de la vista del usuario y favorece el rendimiento de la batería de su dispositivo.

![logo-modo-oscuro.png](assets/chapter-4/style-guidelines/branding/smartstay-logo-dark.png)

- Logo Plus: Es una versión del logo con un color que resalta más elegancia, el cual se usa para los usuarios que opten por usar la suscripción plus del servicio.

![logo-plus.png](assets/chapter-4/style-guidelines/branding/smartstay-logo-plus.png)

- Logo Plus Modo Oscuro: Tiene la misma función que el logo modo oscuro con la diferencia de que sirve para la suscripción plus.

![logo-plus-modo-oscuro.png](assets/chapter-4/style-guidelines/branding/smartstay-logo-plus-dark.png)

- Logos Monocromáticos: Logos con paleta de colores blanco y negro, cuyo uso es exclusivo para impresiones y documentos.

![logo-monocromatico-1.png](assets/chapter-4/style-guidelines/branding/smartstay-logo-monochrome-1.png)
![logo-monocromatico-2.png](assets/chapter-4/style-guidelines/branding/smartstay-logo-monochrome-2.png)

**Tipografía**

- Fuente principal (Brand & Títulos):
  Cocomat Pro
  Uso: Logo, headers, títulos principales en la app/web.
  Razón: Da un aire moderno y premium, con un estilo limpio que refuerza la identidad de la marca.

- Fuente secundaria (Texto y párrafos)
  Open Sans o Lato
  Uso: Textos descriptivos, botones, menús, correos y cualquier contenido largo.
  Razón: Son altamente legibles en pantallas, versátiles y complementan la elegancia de Cocomat Pro sin competir con ella.

- Jerarquía de uso
1. Títulos (H1, H2): Cocomat Pro Bold.
2. Subtítulos / énfasis: Cocomat Pro Medium.
3. Texto general / párrafos: Open Sans Regular.
4. Botones y menús: Open Sans SemiBold.

- Sistema Tipográfico
  H1 (Títulos principales):
  Cocomat Pro Bold – 32px

H2 (Subtítulos / secciones):
Cocomat Pro Medium – 24px

H3 (Bloques / cards):
Cocomat Pro Medium – 20px

Texto cuerpo (párrafos):
Open Sans Regular – 16px

Texto secundario / notas:
Open Sans Regular – 14px

Botones primarios:
Open Sans SemiBold – 16px (MAYÚSCULAS)

![fuentes-imagen.png](assets/chapter-4/style-guidelines/typography/font-sources.png)

**Paleta de colores**
Espaciado de líneas: 1.5x en párrafos para mayor legibilidad.
Uso de color:
- Primario: Azul Marino (#2C3E91) → solidez, profesionalismo.
- Secundario: Dorado/Naranja Suave (#E67E22) → lujo, calidez.
- Neutros: Beige (#F5F5DC), Gris medio (#BDC3C7), Blanco (#FFFFFF).
- Apoyos: Verde agua (#1ABC9C) → frescura, sostenibilidad.

![color-image.png](assets/chapter-4/style-guidelines/colors/color-palette.png)

**Dimensiones**
- Cercano y humano: Hablar como si fueras un amigo confiable, sin tecnicismos innecesarios.
- Claro y directo: Frases cortas, fáciles de entender, sin rodeos.
- Inspirador: Transmitir seguridad y motivación para que el usuario sienta que tomó la mejor decisión.
- Profesional pero cálido: Ni demasiado rígido ni demasiado informal.

### 4.1.2. Web Style Guidelines

**Páginas principales**

- Home: enfoque en storytelling + CTA (“Probar demo”).
- Productos: módulos claros (cards azules) con descripciones cortas.
- Soluciones: bloques con imágenes + botones de acción (descargar brochure).
- Precios:  tabla comparativa clara (Plan Normal vs Plan Plus).
  ![paginas_principales.png](assets/chapter-4/landing-page/mockups/landing-page-overview.png)

**Encabezados Hero (Landing)**

- Imagen grande en 16:9 con overlay oscuro: refuerza contraste con texto.
- Texto principal: H1 32px, Cocomat Pro Bold en blanco.
- Botón destacado (CTA): Naranja Suave (#E67E22) en mayúsculas.
  ![encabezado_hero.png](assets/chapter-4/landing-page/mockups/hero-header.png)

**Cards y Bloques de Contenido**

- Fondo azul marino (#2C3E91), texto blanco.
- Iconografía minimalista y consistente.
- Bordes redondeados 12px + sombra suave.
- Espaciado interno: 24px padding.
- Uso de grillas para mantener equilibrio visual.
  ![bloques.png](assets/chapter-4/landing-page/mockups/benefits-blocks.png)

**Tablas Comparativas (Precios)**

- Fondo alternado con colores que definen los planes para mejorar lectura.
- Encabezados fijos con H2 Medium 24px.
- Marca de “incluido” en check.
- Elementos no incluidos  sin check.
- Botón “Mejorar plan” en naranja como llamada a la acción final.
  ![plan.png](assets/chapter-4/landing-page/mockups/pricing-plan.png)

**Footer**

- Fondo azul marino sólido.
- Texto en blanco y gris claro.
- Columnas organizadas con links en Open Sans 14px.
- Inclusión de iconos sociales en fila inferior.
  ![footer.png](assets/chapter-4/landing-page/mockups/footer.png)

**Uso de Color en Web**

- Azul Marino (#2C3E91) → fondos de bloques, navegación, footer.
- Naranja Suave (#E67E22) → CTAs principales.
  -Verde Agua (#1ABC9C) → énfasis positivo (checks, beneficios, “incluido”).
- Beige (#F5F5DC) → fondos neutros para separar secciones.

**Comportamiento UX**

- Hover Cards → elevación (sombra) + cambio leve en tono de fondo.
- Hover Botones → transición 0.3s de azul → naranja.
- Scroll suave en anclas de página.
- Menú sticky superior para navegación rápida.
  ![final.png](assets/chapter-4/landing-page/mockups/landing-page-final.png)

### 4.1.3. Mobile Style Guidelines

#### 4.1.3.1. iOS Mobile Style Guidelines

Los lineamientos para una futura versión iOS de Smart Stay adaptan la identidad de marca definida en 4.1.1 a las **Human Interface Guidelines (HIG)** de Apple, priorizando consistencia con los patrones nativos de la plataforma.

**Tipografía**
- Fuente del sistema: **San Francisco (SF Pro)**, con soporte de **Dynamic Type** para accesibilidad.
- Jerarquía mapeada a los estilos nativos de iOS: Large Title → títulos de sección, Headline → subtítulos, Body → texto de contenido, Caption → notas secundarias.

**Espaciado y grilla**
- Grilla base de **8pt**, con márgenes laterales de 16pt siguiendo el estándar de Safe Area.
- Uso de `List`/`Form` nativos para pantallas de configuración y perfil.

**Color**
- Azul Marino (#2C3E91) como *tint color* primario (elementos interactivos, botones).
- Naranja Suave (#E67E22) como color de acento para llamadas a la acción.
- Soporte de **Modo Claro/Oscuro** mediante colores semánticos del sistema (`systemBackground`, `label`) en vez de valores fijos, para que la app respete el modo elegido por el usuario.

**Navegación y componentes**
- **Tab Bar** inferior con las secciones principales (Home, Reservas, Servicios, Perfil).
- Navegación jerárquica con `UINavigationController` y gesto nativo de *swipe-back*.
- Iconografía basada en **SF Symbols** para mantener consistencia con el resto del sistema operativo.
- Alertas y confirmaciones mediante `UIAlertController` (Alerts / Action Sheets) nativos.

**Accesibilidad**
- Compatibilidad con **VoiceOver** y tamaños de fuente dinámicos.
- Contraste mínimo AA en todos los textos sobre fondo de color.

![ios-style-guidelines-mockup.png](assets/chapter-4/style-guidelines/mobile/ios-style-guidelines.png)

*Aplicación de los lineamientos en tres pantallas clave: Home (resumen de ocupación y accesos rápidos), Login (branding centrado con opción "Continue with Apple") y Profile (lista agrupada nativa de iOS), todas con Tab Bar inferior y la paleta de marca Smart Stay.*

#### 4.1.3.2. Android Mobile Style Guidelines

Los lineamientos para Android adaptan la identidad de marca a **Material Design 3**, aprovechando los componentes y el sistema de theming de Material para Android.

**Tipografía**
- Fuente del sistema: **Roboto**, siguiendo la escala tipográfica de Material (Display, Headline, Title, Body, Label).
- Jerarquía consistente con la definida en 4.1.1, reemplazando Cocomat Pro por Roboto Medium/Bold en encabezados nativos.

**Espaciado y elevación**
- Grilla base de **8dp**.
- Uso de **elevation** (sombras Material) para diferenciar jerarquía entre Cards, Bottom Sheets y Dialogs.

**Color**
- Esquema de color basado en **Material color roles**: `primary` (#2C3E91), `secondary` (#E67E22), `surface` (#F5F5DC), con variantes automáticas para modo oscuro (**Material You / Dynamic Color**).
- Uso de `ColorStateList` para estados (pressed, disabled, selected).

**Navegación y componentes**
- **Bottom Navigation Bar** para las secciones principales, consistente con el patrón usado en iOS para mantener paridad de experiencia multiplataforma.
- **Floating Action Button (FAB)** en naranja para la acción principal de cada rol (ej. "Nueva reserva" en Huésped, "Nueva tarea" en Staff).
- Componentes Material estándar: `MaterialButton`, `MaterialCardView` (bordes redondeados 12dp, consistente con Web), `Snackbar` para feedback, efecto **ripple** en toda superficie interactiva.
- Iconografía basada en **Material Symbols**.

**Accesibilidad**
- Soporte de **TalkBack** y escalado de fuente del sistema.
- Áreas táctiles mínimas de 48dp según las guías de accesibilidad de Android.

![android-style-guidelines-mockup.png](assets/chapter-4/style-guidelines/mobile/android-style-guidelines.png)

*Aplicación de los lineamientos en tres pantallas clave: Home (con Floating Action Button "New Booking" en naranja), Login (con ilustración de fondo y opción "Continue with Google") y Bookings (Cards Material con estados de reserva por color), todas con Bottom Navigation y componentes Material 3.*

## 4.2. Information Architecture

### 4.2.1. Organization Systems

En el diseño de interfaces digitales centradas en el usuario, el Sistema de Organización es el componente de la arquitectura de información encargado de definir cómo se agrupan, clasifican y presentan los contenidos dentro de la plataforma. Su objetivo principal es permitir que los usuarios puedan explorar, comprender y acceder a la información de forma rápida e intuitiva, reduciendo la carga cognitiva y mejorando la usabilidad del sistema.

Para la solución Smart Stay, se ha implementado un sistema de organización híbrido que combina estructuras jerárquicas, funcionales y orientadas a tareas. Esta decisión responde a la necesidad de gestionar dos tipos de usuarios principales: el Staff Operativo y los Huéspedes, cada uno con objetivos y flujos de interacción distintos dentro de la aplicación móvil.

En la Landing Page, el contenido se organiza en bloques priorizados que siguen una lógica de captación y conversión. En primer lugar, se destacan las llamadas a la acción principales, como “Probar Demo” o “Explorar Funcionalidades”, seguidas por la propuesta de valor del sistema, donde se explica el uso de tecnologías móviles e IoT para la gestión hotelera. El encabezado (header) y el pie de página (footer) estructuran la navegación mediante accesos directos a secciones clave como beneficios, características, planes y contacto.

Esta organización permite que los usuarios comprendan rápidamente qué ofrece Smart Stay y cómo interactuar con la plataforma, aplicando principios de jerarquía visual, progressive disclosure y adaptabilidad a dispositivos móviles.

![alt text](assets/chapter-4/information-architecture/organization-systems.png)

En la Aplicación Móvil, la organización del contenido está orientada a tareas y roles. El acceso inicial se realiza mediante autenticación (login), donde el usuario es redirigido automáticamente según su perfil (Staff o Huésped).

Una vez dentro del sistema, la estructura se organiza en módulos principales accesibles desde la navegación inferior o menú principal:

- Dashboard: vista general del estado del sistema.
- Habitaciones: gestión de disponibilidad y estado.
- Servicios: solicitudes y gestión de requerimientos.
- Perfil: configuración del usuario.

Cada módulo se desglosa en subniveles donde se presentan funcionalidades específicas, manteniendo una estructura jerárquica clara:

- Nivel 1: módulos principales
- Nivel 2: submódulos (ej. tareas de limpieza, incidencias)
- Nivel 3: acciones específicas (ej. marcar habitación como limpia)

Adicionalmente, se aplica una organización contextual, donde la información cambia según la acción del usuario. Por ejemplo:

- Durante el check-in: se priorizan datos del huésped.
- Durante operaciones del staff: se priorizan tareas y estados en tiempo real.
- Durante la estancia: se destacan servicios y control de habitación.

Asimismo, algunos procesos siguen una organización secuencial, como el check-in digital o la solicitud de servicios, guiando al usuario paso a paso para evitar errores.

![alt text](assets/chapter-4/information-architecture/organization-systems-detail.png)

### 4.2.2. Labeling Systems

El sistema de etiquetado define cómo se nombran las secciones, botones y funcionalidades dentro de la aplicación, permitiendo que el usuario comprenda rápidamente el propósito de cada elemento. En Smart Stay, las etiquetas se diseñan bajo principios de claridad, consistencia y orientación al usuario, adaptándose tanto al Staff Operativo como a los Huéspedes.

---

| Etiqueta | Ubicación / Componente | Función |
|----------|------------------------|--------|
| Home | Header / Navegación principal | Redirige a la pantalla principal o dashboard. Permite acceso rápido al inicio. |
| Rooms | Menú principal / App | Acceso a la gestión de habitaciones (estado, disponibilidad, mantenimiento). |
| Services | Menú principal | Muestra los servicios disponibles (limpieza, room service, soporte). |
| Dashboard | Pantalla principal | Vista general del estado del sistema y resumen de operaciones. |
| Bookings | Módulo de reservas | Permite gestionar reservas activas y futuras. |
| Check-in | Flujo principal | Permite registrar la entrada del huésped de forma digital. |
| Check-out | Flujo principal | Permite finalizar la estancia del huésped de forma rápida. |
| Login | Pantalla de acceso | Inicio de sesión del usuario. Término estándar y reconocido. |
| Sign Up | Pantalla de acceso | Registro de nuevos usuarios. Corto, claro y amigable. |
| Try Demo | Landing Page (CTA) | Llamada a la acción principal para probar la aplicación. |
| My Room | App Huésped | Acceso al control de la habitación (IoT, temperatura, iluminación). |
| Requests | App Huésped | Permite solicitar servicios del hotel desde el móvil. |
| Tasks | App Staff | Gestión de tareas operativas (limpieza, mantenimiento). |
| Notifications | Icono / App | Muestra alertas en tiempo real sobre eventos importantes. |
| Profile | Menú usuario | Configuración de cuenta y preferencias del usuario. |
| Settings | Menú secundario | Ajustes generales del sistema. |
| Reports | App Staff | Acceso a métricas y reportes operativos del hotel. |
| Contact | Landing / App | Permite comunicación con el hotel o soporte técnico. |


### 4.2.3. SEO Tags and Meta Tags

Los SEO tags y meta tags son elementos fundamentales dentro de la Landing Page de Smart Stay, ya que permiten mejorar la visibilidad del sistema en motores de búsqueda, facilitar su indexación y optimizar la forma en que se presenta tanto en resultados de búsqueda como en redes sociales.

Además, estos elementos son clave para garantizar una correcta visualización en dispositivos móviles, mejorar la experiencia del usuario y aumentar la tasa de interacción (CTR).

La Landing Page de Smart Stay implementa etiquetas esenciales como: charset, viewport, title, description, keywords y favicon, las cuales permiten estructurar correctamente la información del sitio.

---

### Meta charset

```html
<meta charset="UTF-8">
```

- Define la codificación de caracteres de la página.
- Permite que el contenido se muestre correctamente, incluyendo tildes, símbolos y caracteres especiales.
- Es fundamental para evitar errores de visualización en distintos navegadores.

---

### Meta viewport

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

- Permite que la página sea responsive.
- Ajusta automáticamente el contenido al tamaño de la pantalla del dispositivo.
- Mejora la experiencia de usuario en smartphones y tablets.

---

### Title

```html
<title>Smart Stay</title>
```

- Define el título de la página que aparece en la pestaña del navegador.
- Es uno de los factores más importantes para SEO.
- Se muestra como encabezado principal en los resultados de búsqueda.

---

### 1. Meta Tags principales

- **charset:** Define la codificación del documento. UTF-8 es el estándar actual.
- **viewport:** Permite adaptar la página a diferentes dispositivos y resoluciones.
- **description:** Proporciona un resumen del contenido de la página. Es el texto que aparece debajo del título en los resultados de búsqueda.
- **keywords:** Lista de palabras clave relacionadas con el sistema (ej. hotel management, mobile app, IoT hotel).
- **author:** Identifica al creador del contenido (Smart Stay Team).

---

### 2. Meta Tags para Redes Sociales (Open Graph)

```html
<meta property="og:title" content="Smart Stay">
<meta property="og:description" content="Solución móvil para gestión hotelera con IoT">
<meta property="og:image" content="assets/logo.png">
<meta property="og:url" content="https://smartstay.com">
```

- Permiten controlar cómo se muestra la página al compartirla en redes sociales.
- Mejoran la apariencia visual del enlace (imagen, título y descripción).
- Aumentan la probabilidad de interacción del usuario.

---

### 3. Otros elementos importantes

**Favicon:**

```html
<link rel="icon" href="assets/favicon.png">
```

- Representa el icono del sitio en la pestaña del navegador.
- Refuerza la identidad visual de la marca.

**Canonical URL:**

```html
<link rel="canonical" href="https://smartstay.com">
```

- Evita problemas de contenido duplicado en buscadores.


### 4.2.4. Searching Systems

El sistema de búsqueda de Smart Stay permite a los usuarios localizar información, reservas, servicios y funcionalidades de manera rápida y eficiente. En la Landing Page, la búsqueda está orientada a descubrir contenido general sobre la plataforma, utilizando accesos directos, enlaces destacados y navegación guiada hacia secciones clave como “Try Demo” o “Benefits”.

En la aplicación móvil, el sistema de búsqueda es más funcional y está enfocado en la gestión de información específica. Permite a los usuarios filtrar y ordenar datos como habitaciones, reservas, servicios o tareas operativas, utilizando autocompletado, filtros dinámicos y persistencia de resultados. El diseño se basa en principios de usabilidad, consistencia y eficiencia, asegurando que el usuario encuentre lo que necesita sin dificultad.

---

| Search Type | Location / Component | Function |
|-------------|---------------------|----------|
| General Search | Landing Page / Header | Permite buscar información general sobre la plataforma y sus servicios (ej. "servicios", "demo", "beneficios"). Incluye autocompletado básico. |
| Try Demo / Benefits Links | Landing Page / Hero & Value Sections | Funciona como búsqueda indirecta, guiando al usuario hacia contenido relevante sin necesidad de ingresar texto. |
| Rooms Search | Mobile App / Rooms Section | Permite buscar habitaciones por número, estado (disponible, ocupado, mantenimiento) o tipo. |
| Bookings Search | Mobile App / Bookings Section | Filtrado por fechas, estado de reserva (pendiente, confirmada, cancelada) y tipo de cliente. |
| Services Search | Mobile App / Services Section | Permite buscar servicios disponibles (limpieza, room service, soporte técnico) mediante filtros y categorías. |
| Tasks Search | Mobile App / Staff Module | Permite al staff localizar tareas asignadas por prioridad, estado o tipo de actividad. |
| Notifications Search | Mobile App / Notifications Panel | Permite revisar alertas y eventos importantes mediante filtrado por tipo o fecha. |


### 4.2.5. Navigation Systems

El sistema de navegación de Smart Stay define cómo los usuarios se desplazan dentro de la plataforma, permitiendo acceder a las distintas secciones de forma clara, rápida e intuitiva. Este sistema está diseñado bajo principios de consistencia, accesibilidad y eficiencia, adaptándose tanto a la Landing Page como a la aplicación móvil.

---

### Landing Page Navigation

| Navigation Item | Location / Component | Function |
|-----------------|----------------------|----------|
| Home | Header | Enlace a la página principal. Permite regresar al inicio desde cualquier sección. |
| Services | Header | Acceso directo a la sección de servicios ofrecidos por la plataforma. |
| Benefits | Header / Value Section | Redirige a la sección donde se explican las ventajas del sistema. |
| Contact | Header | Permite acceder al formulario de contacto o soporte. |
| Sign Up | Header (button) | Registro de nuevos usuarios. Botón destacado visualmente. |
| Login | Header (button) | Acceso a la cuenta del usuario. Fácil de localizar. |
| Try Demo | Hero Section (CTA principal) | Llamada a la acción principal para probar la plataforma. |
| About | Footer / Company | Información institucional de Smart Stay. |
| Privacy Policy | Footer / Legal | Acceso a políticas de privacidad del sistema. |
| Terms & Conditions | Footer / Legal | Información sobre condiciones de uso de la plataforma. |

---

### Mobile Application Navigation

| Navigation Item | Location / Component | Function |
|-----------------|----------------------|----------|
| Dashboard | Bottom Navigation | Vista general del sistema con información resumida. |
| Rooms | Bottom Navigation | Acceso a la gestión y estado de habitaciones. |
| Services | Bottom Navigation | Permite visualizar y solicitar servicios disponibles. |
| Profile | Bottom Navigation | Configuración del usuario y preferencias personales. |
| Notifications | Top Bar / Icon | Acceso a alertas y eventos importantes en tiempo real. |
| Tasks | Staff Module | Permite gestionar tareas operativas asignadas al personal. |
| Bookings | App Module | Acceso a reservas activas, historial y gestión de huéspedes. |
| Back Navigation | App Screens | Permite regresar a la pantalla anterior de forma intuitiva. |


## 4.3. Landing Page UI Design

### 4.3.1. Landing Page Wireframe

Los wireframes representan la primera aproximación al diseño de la interfaz de Smart Stay.  
Se han desarrollado en formato blanco y negro, sin imágenes ni estilos gráficos, para enfocarse únicamente en la estructura, disposición de los elementos y flujo de navegación.

El objetivo de estos wireframes es:
- Establecer la arquitectura de información de la plataforma.
- Definir la jerarquía de contenidos en cada sección.
- Validar la navegación y experiencia de usuario antes de pasar al diseño visual (mockups).

A continuación, se presenta un resumen de cada una de las secciones.

**1. Home**
- **Propósito:** Página principal de presentación de Smart Stay.
- **Elementos clave:**
    - Encabezado con menú de navegación.
    - Hero con nombre de la plataforma y botón de llamada a la acción (*CTA: Probar demo*).
    - Sección "¿Quiénes somos?" con breve descripción.
    - Bloques de beneficios y características principales.
    - Footer con enlaces de contacto, políticas y redes sociales.
      ![whome.png](assets/chapter-4/landing-page/wireframes/landing-page-home-wireframe.png)

**2. Products**
- **Propósito:** Mostrar los productos y módulos de la plataforma.
- **Elementos clave:**
    - Lista de funcionalidades divididas en áreas: gestión hotelera, experiencia del huésped, reportes, seguridad.
    - Descripción breve de cada módulo.
    - Botón de descarga de brochure.
      ![wproductos.png](assets/chapter-4/landing-page/wireframes/landing-page-products-wireframe.png)

**3. Solutions**
- **Propósito:** Explicar cómo Smart Stay se adapta a diferentes tipos de hoteles.
- **Elementos clave:**
    - Sección para hoteles boutique.
    - Sección para alojamientos alternativos.
    - Sección para cadenas hoteleras.
    - Botón para descargar información detallada.
      ![wsoluciones.png](assets/chapter-4/landing-page/wireframes/landing-page-solutions-wireframe.png)


**4. Prices**
- **Propósito:** Detallar planes y costos de la plataforma.
- **Elementos clave:**
    - Tabla comparativa de funcionalidades entre Plan Normal y Plan Plus.
    - Categorías claras: gestión hotelera, experiencia huésped, seguridad, soporte.
      ![wsprecios.png](assets/chapter-4/landing-page/wireframes/landing-page-pricing-wireframe.png)

**5. Success Stories**
- **Propósito:** Mostrar testimonios y ejemplos de hoteles que ya usan Smart Stay.
- **Elementos clave:**
    - Bloques con testimonios de clientes.
    - Descripción breve de resultados obtenidos (ahorro de tiempo, mejora de experiencia, reducción de costos).
      ![wreseñas.png](assets/chapter-4/landing-page/wireframes/landing-page-success-stories-wireframe.png)

**6. Resources**
- **Propósito:** Repositorio de materiales de apoyo y aprendizaje.
- **Elementos clave:**
    - Documentos descargables (guías, whitepapers, brochures).
    - Links de blogs.  
      ![wrecurso.png](assets/chapter-4/landing-page/wireframes/landing-page-resources-wireframe.png)

**7. Register**
- **Propósito:** Permitir que un nuevo usuario cree su cuenta.
- **Elementos clave:**
    - Formulario de registro con campos básicos (nombre, correo, contraseña, tipo de empresa).
    - Botón de registro.  
      ![wregister.png](assets/chapter-4/landing-page/wireframes/landing-page-register-wireframe.png)

**8. Login**
- **Propósito:** Acceso de usuarios ya registrados.
- **Elementos clave:**
    - Formulario de inicio de sesión con correo y contraseña.
    - Botón de acceso.
    - Enlace a recuperación de contraseña y a registro.  
      ![wlogin.png](assets/chapter-4/landing-page/wireframes/landing-page-login-wireframe.png)

Los wireframes definen la base de navegación de Smart Stay, asegurando que cada sección tenga un propósito claro:
- **Home:** captar atención y presentar la plataforma.
- **Productos, Soluciones, Precios:** comunicar valor y opciones.
- **Casos de Éxito, Recursos:** generar confianza y soporte.
- **Registro y Login:** habilitar el acceso a la app.


### 4.3.2. Landing Page Mock-up

Tras la validación de los wireframes, se desarrollaron los mockups de alta fidelidad de Smart Stay.  
Estos mockups ya incorporan la identidad visual definida (colores, tipografía, logotipo e imágenes), con el objetivo de reflejar la experiencia final que tendrán los usuarios en la plataforma.

Su propósito es:
- Validar la usabilidad con un diseño más realista.
- Asegurar la coherencia con la guía de estilos definida.
- Proyectar cómo se verá cada sección en un entorno final.

**1. Landing Page**
- **Cambios respecto al wireframe:**
    - Se añadió el logotipo de Smart Stay en el header.
    - Paleta de colores aplicada (azul corporativo + tonos complementarios).
    - Imagen de fondo en el Hero con llamada a la acción resaltada (“Probar demo”).
    - Iconografía personalizada para los beneficios.  
      ![home.png](assets/chapter-4/landing-page/mockups/landing-page-home.png)

**2. Product**
-**Cambios respecto al wireframe:**
- Uso de íconos y colores diferenciados por módulo (gestión, experiencia huésped, seguridad, reportes).
- Inclusión de imágenes ilustrativas.
- Botón de descarga estilizado con colores de la marca.  
  ![producto.png](assets/chapter-4/landing-page/mockups/landing-page-products.png)

**3. Solutions**
- **Cambios respecto al wireframe:**
    - Bloques visuales para cada tipo de cliente (hoteles boutique, alojamientos alternativos, cadenas).
    - Uso de fotografías representativas de hoteles.
    - CTA destacado.
      ![soluciones.png](assets/chapter-4/landing-page/mockups/landing-page-solutions.png)

**4. Prices**
- **Cambios respecto al wireframe:**
    - Tabla de precios con colores diferenciadores por plan.
    - Plan recomendado resaltado con un fondo destacado.  
      ![precio.png](assets/chapter-4/landing-page/mockups/landing-page-pricing.png)

**5. Success Stories**
- **Cambios respecto al wireframe:**
    - Testimonios acompañados de logos reales de hoteles.  
      ![reseña.png](assets/chapter-4/landing-page/mockups/landing-page-success-stories.png)

**6. Resources**
- **Cambios respecto al wireframe:**
    - Secciones de miniaturas de documentos descargables.
    - Secciones de blog con botón de visitar página externa.
      ![recursos.png](assets/chapter-4/landing-page/mockups/landing-page-resources.png)

**7. Register**
- **Cambios respecto al wireframe:**
    - Formulario minimalista con campos estilizados.
    - Botón de “Enviar y registrar” resaltado en color primario.
    - Fondo con imagen ligera para dar contexto al servicio.
      ![register.png](assets/chapter-4/landing-page/mockups/landing-page-register.png)

**8. Login**
- **Cambios respecto al wireframe:**
    - Formulario ubicado a lateral izquierdo en pantalla con diseño limpio.
    - Logo al lado derecho de la pantalla.
    - Enlaces secundarios estilizados para “¿Olvidaste tu contraseña?”.  
      ![login.png](assets/chapter-4/landing-page/mockups/landing-page-login.png)

Los mockups consolidan el diseño visual final de Smart Stay, transformando la estructura básica de los wireframes en interfaces listas para evaluación estética y funcional.



## 4.4. Mobile Applications UX/UI Design

### 4.4.1. Mobile Applications Wireframes

La solución móvil se divide en dos tipos de aplicaciones:

- **Aplicación para Huéspedes:** enfocada en mejorar la experiencia del usuario durante su estadía, permitiendo el control de la habitación, solicitud de servicios y acceso a información relevante.
- **Aplicación para Staff:** orientada a la gestión operativa del hotel, incluyendo tareas, reservas, servicios y control de incidencias.

Ambas aplicaciones comparten principios de diseño consistentes, tales como:

- Uso de navegación inferior (bottom navigation) para acceso rápido a módulos principales.
- Interfaz limpia y minimalista para reducir la carga cognitiva.
- Uso de iconografía clara para facilitar la comprensión.
- Adaptabilidad a diferentes tamaños de pantalla (responsive design).
- Retroalimentación visual mediante notificaciones y estados.


---

### Aplicación Móvil – Huésped

Las pantallas principales de la aplicación para huéspedes incluyen:

- **IntroApp (Bienvenida):**
  - Pantalla inicial que da la bienvenida al usuario.
  - Refuerza la identidad de Smart Stay.

- **Home:**
  - Panel principal con opciones de búsqueda, promociones y acceso rápido a funcionalidades.
  - Incluye acceso a servicios y asistencia.

- **Habitación:**
  - Control de dispositivos IoT (temperatura, luces, cortinas, TV).
  - Información del estado de la habitación.

- **Servicios:**
  - Visualización y solicitud de servicios disponibles (restaurantes, limpieza, amenities).

- **Mapa:**
  - Ubicación de servicios dentro o cerca del hotel.
  - Interfaz de búsqueda y filtros.

- **Perfil:**
  - Información personal del usuario.
  - Gestión de métodos de pago.

- **Notificaciones:**
  - Alertas y mensajes importantes durante la estadía.

![Wireframe de habitación para huéspedes](assets/chapter-4/mobile/wireframes/guest/guest-rooms.png)
![Wireframe de notificaciones para huéspedes](assets/chapter-4/mobile/wireframes/guest/guest-notifications.png)

---

### Aplicación Móvil – Staff

Las pantallas principales de la aplicación para el personal incluyen:

- **IntroApp Staff:**
  - Pantalla de bienvenida para el personal del hotel.

- **Login:**
  - Acceso seguro mediante credenciales.

- **Home Staff:**
  - Panel con resumen de actividades del día.
  - Acceso a historial y registros.

- **Tareas:**
  - Gestión de tareas asignadas (limpieza, mantenimiento).
  - Visualización de estado de cada actividad.

- **Servicios:**
  - Registro y seguimiento de servicios solicitados por huéspedes.

- **Reservas:**
  - Gestión de check-in y check-out.
  - Visualización de reservas activas.

- **Perfil:**
  - Información del trabajador.
  - Opciones de configuración.

- **Notificaciones:**
  - Alertas sobre cambios, incidencias o nuevas tareas.

![Wireframe de tareas para staff](assets/chapter-4/mobile/wireframes/staff/staff-tasks.png)
![Wireframe de notificaciones para staff](assets/chapter-4/mobile/wireframes/staff/staff-notifications.png)

---

### Consideraciones de Diseño UX/UI

El diseño de ambas aplicaciones se basa en los siguientes principios:

- **Usabilidad:** interfaces fáciles de entender y utilizar.
- **Eficiencia:** reducción de pasos para completar tareas.
- **Consistencia:** uso de patrones de diseño similares en ambas apps.
- **Visibilidad del estado:** información clara sobre acciones y resultados.
- **Accesibilidad:** elementos interactivos visibles y fáciles de usar.

---


### 4.4.2. Mobile Applications Wireflow Diagrams

Los wireflow diagrams de las aplicaciones móviles de Smart Stay representan el flujo de navegación entre pantallas, combinando la estructura de los wireframes con las interacciones del usuario dentro del sistema.

Estos diagramas permiten visualizar cómo los usuarios se desplazan entre las distintas funcionalidades de la aplicación, facilitando la comprensión del comportamiento del sistema tanto para huéspedes como para el personal del hotel.

---

### Aplicación Móvil – Huésped

El flujo de navegación para el huésped inicia desde la pantalla de bienvenida (Intro), desde donde el usuario accede al Home, que actúa como punto central de la aplicación.

Desde el Home, el usuario puede navegar hacia:

- **Notificaciones:** para visualizar alertas relacionadas a su estadía.
- **My Room (Habitación):** para controlar dispositivos IoT como luces, temperatura y cortinas.
- **Services:** para explorar y solicitar servicios disponibles.
- **Map:** para ubicar servicios dentro o fuera del hotel.
- **Profile:** para gestionar su información personal y métodos de pago.

Este flujo permite una navegación clara y directa, utilizando una barra de navegación inferior que facilita el acceso rápido a cada módulo.

---

![alt text](assets/chapter-4/web/wireflows/guest/guest-wireflow.png)

---

### Aplicación Móvil – Staff

El flujo del personal inicia en la pantalla de bienvenida (Intro Staff), seguida del Login, donde el usuario ingresa sus credenciales para acceder al sistema.

Una vez autenticado, el usuario accede al Home Staff, desde donde puede navegar hacia:

- **Notificaciones:** para revisar alertas operativas.
- **Tasks:** para gestionar tareas asignadas (limpieza, mantenimiento, etc.).
- **Services:** para administrar servicios solicitados.
- **Booking (Reservas):** para gestionar check-in y check-out.
- **Profile:** para visualizar y editar su información personal.

Este flujo está diseñado para optimizar la eficiencia operativa del personal, permitiendo acceder rápidamente a las funciones más importantes del sistema.

---

![alt text](assets/chapter-4/web/wireflows/staff/staff-wireflow.png)

---


### 4.4.3. Mobile Applications Mock-ups

Los mock-ups de las aplicaciones móviles de Smart Stay representan el diseño visual final del sistema, incorporando la identidad gráfica definida, incluyendo colores, tipografía, iconografía e imágenes. A diferencia de los wireframes, estos diseños permiten visualizar cómo interactuará el usuario con una interfaz cercana al producto real.

Se desarrollaron mock-ups para dos tipos de usuarios: huéspedes y personal del hotel (staff), considerando sus necesidades específicas dentro del sistema.

---

### Aplicación Móvil – Huésped

Los mock-ups del módulo de huésped muestran una interfaz moderna, intuitiva y orientada a mejorar la experiencia durante la estadía.

**Pantallas principales:**

- **Intro (Bienvenida):**
  - Pantalla inicial con identidad visual de Smart Stay.
  - Uso de colores corporativos para reforzar branding.

- **Home:**
  - Panel principal con opciones de búsqueda y acceso a funcionalidades.
  - Integración de promociones y accesos rápidos.

- **Habitación:**
  - Interfaz para control de dispositivos IoT (temperatura, luces, cortinas, TV).
  - Diseño centrado en facilidad de uso.

- **Servicios:**
  - Presentación visual de servicios en tarjetas con iconos.
  - Organización clara por categorías.

- **Mapa:**
  - Integración de mapa interactivo.
  - Visualización de ubicaciones con información contextual.

- **Perfil:**
  - Información del usuario con diseño limpio.
  - Gestión de métodos de pago con interfaz visual.

- **Notificaciones:**
  - Alertas visuales organizadas en tarjetas.
  - Fácil lectura e interacción.

---

![alt text](assets/chapter-4/mobile/mockups/guest/guest-01.png)

---

![alt text](assets/chapter-4/mobile/mockups/guest/guest-02.png)

---

### Aplicación Móvil – Staff

Los mock-ups del módulo de staff están diseñados para optimizar la gestión operativa del hotel, priorizando claridad y eficiencia.

**Pantallas principales:**

- **Intro Staff:**
  - Identificación del modo de uso del sistema.
  - Diseño alineado con la identidad visual.

- **Login:**
  - Formulario de acceso claro y sencillo.
  - Campos bien definidos y accesibles.

- **Home Staff:**
  - Panel con resumen de actividades y registros.
  - Acceso a historial y notificaciones.

- **Tareas:**
  - Listado de tareas del día con estado (pendiente, completado).
  - Diseño enfocado en lectura rápida.

- **Servicios:**
  - Registro y seguimiento de servicios.
  - Información organizada en tablas.

- **Reservas:**
  - Gestión de check-in y check-out.
  - Visualización clara de datos.

- **Perfil:**
  - Información del trabajador.
  - Opciones de configuración.

- **Notificaciones:**
  - Alertas visuales para eventos importantes.

---

![alt text](assets/chapter-4/mobile/mockups/staff/staff-01.png)

---

![alt text](assets/chapter-4/mobile/mockups/staff/staff-02.png)

---


### 4.4.4. Mobile Applications User Flow Diagrams

Los User Flow Diagrams de Smart Stay representan de manera detallada el recorrido que realizan los usuarios dentro de la aplicación móvil, desde el ingreso hasta la finalización de sus tareas. Estos diagramas permiten visualizar tanto los flujos ideales (Happy Path) como los escenarios alternativos o de error (Unhappy Path), mejorando el análisis de la experiencia de usuario.

Se desarrollaron flujos para tres tipos de usuarios: huésped, personal (staff) y administrador, considerando sus interacciones específicas con el sistema.

---

### Usuario: Huésped (Guest)

**Happy Path:**
El flujo ideal del huésped inicia al abrir la aplicación, seguido del login o registro. Una vez autenticado, accede al Home, desde donde puede:

- Realizar check-in digital.
- Consultar información de su habitación.
- Solicitar servicios adicionales.
- Visualizar el mapa del hotel.
- Registrar métodos de pago.
- Realizar check-out digital.
- Dejar reseñas de su experiencia.

---

![Flujo feliz del huésped](assets/chapter-4/mobile/user-flows/guest/guest-happy-path.png)

---

**Unhappy Path:**
Incluye escenarios donde:

- El código de acceso es inválido o expirado.
- El check-in aún no está habilitado.
- Un servicio solicitado no está disponible.
- El usuario debe esperar disponibilidad.

---

![Flujo infeliz del huésped](assets/chapter-4/mobile/user-flows/guest/guest-unhappy-path.png)

---

### Usuario: Staff

**Happy Path:**
El flujo del personal inicia con login, seguido del acceso al panel principal donde puede:

- Visualizar tareas asignadas.
- Marcar tareas como completadas.
- Gestionar check-in y check-out.
- Consultar historial de actividades.
- Administrar servicios solicitados.

---

![Flujo feliz del staff](assets/chapter-4/mobile/user-flows/staff/staff-happy-path.png)

---

**Unhappy Path:**
Se contemplan situaciones como:

- Credenciales incorrectas.
- Falta de conexión a internet.
- Fallo al actualizar estados de tareas.

---

![Flujo infeliz del staff](assets/chapter-4/mobile/user-flows/staff/staff-unhappy-path.png)

---

### Usuario: Administrador

**Happy Path:**
El flujo del administrador incluye:

- Registro o login.
- Creación de perfil del hotel.
- Gestión de habitaciones, servicios y tarifas.
- Supervisión de reservas, pagos y reportes.
- Monitoreo de actividad y generación de códigos de acceso.

---

![Flujo feliz del administrador](assets/chapter-4/mobile/user-flows/admin/admin-happy-path.png)

---

**Unhappy Path:**
Incluye casos como:

- Datos incompletos en el registro.
- Duplicación de información.
- Errores en la creación de servicios o habitaciones.

---

![Flujo infeliz del administrador](assets/chapter-4/mobile/user-flows/admin/admin-unhappy-path.png)

---


## 4.5. Mobile Applications Prototyping

### 4.5.1. Android Mobile Applications Prototyping

El prototipo de la aplicación móvil de Smart Stay fue desarrollado con el objetivo de simular la interacción real del usuario con el sistema, permitiendo validar la navegación, usabilidad y flujo de las funcionalidades principales antes de su implementación.

Para la construcción del prototipo se utilizaron herramientas de diseño como Figma, integrando los mock-ups previamente desarrollados y conectándolos mediante interacciones que representan el comportamiento real de la aplicación.

---

### Características del Prototipo

- Navegación interactiva entre pantallas principales.
- Simulación de acciones del usuario (clicks, transiciones).
- Flujo completo desde el ingreso hasta la finalización de tareas.
- Representación de diferentes tipos de usuario: huésped, staff y administrador.

---

### Flujo del Prototipo

El prototipo incluye los siguientes recorridos principales:

**Huésped:**
- Pantalla de bienvenida (Intro)
- Login / Registro
- Home
- Habitación (control IoT)
- Servicios
- Mapa
- Perfil
- Notificaciones

**Staff:**
- Login
- Home Staff
- Gestión de tareas
- Servicios
- Reservas
- Perfil

**Administrador:**
- Login / Registro
- Panel de administración
- Gestión de habitaciones y servicios
- Supervisión de reservas

---

### Objetivos del Prototipo

- Validar la experiencia de usuario antes del desarrollo.
- Detectar posibles errores en la navegación.
- Evaluar la claridad de las interfaces.
- Mejorar la interacción entre usuario y sistema.

---

### Herramienta Utilizada

El prototipo fue desarrollado en Figma, permitiendo la creación de un entorno interactivo donde se simulan las funcionalidades clave del sistema.

**Prototipo en Figma:**
https://www.figma.com/make/lML4HR5vLsAGMUq3CoqvcS/Minimalist-Photo-Portfolio?t=7b0vXYUcbQwt6eOT-1&preview-route=%2Fguest%2Flogin

---


### 4.5.2. iOS Mobile Applications Prototyping

La aplicación de Smart Stay, desarrollada en Flutter, se compiló y validó en **Android** para esta entrega; aún no se cuenta con una compilación para iOS. No obstante, se diseñó el flujo completo de pantallas en estilo iOS (Tab Bar, Navigation Bar, SF Symbols), siguiendo los lineamientos de la sección 4.1.3.1, para dejar validado el recorrido de huésped antes de generar la compilación para iOS:

1. **Welcome** — pantalla de bienvenida con branding Smart Stay.
2. **Login / Register** — inicio de sesión con opción "Continue with Apple".
3. **Home** — resumen de la habitación activa, temperatura, Wi-Fi y accesos rápidos (pedir comida, housekeeping, room service, ayuda).
4. **Room Control** — control IoT de la habitación: luces, temperatura, aire acondicionado, cortinas y cerradura de la puerta.
5. **Services** — catálogo de servicios del hotel (restaurante, spa, piscina, parking, housekeeping, lavandería, room service, emergencias).
6. **Profile** — datos de cuenta, reservas, métodos de pago, notificaciones y soporte.

![ios-prototype-mockup.png](assets/chapter-4/mobile/prototyping/ios/ios-prototype-screens.png)

**Pendiente:** convertir este flujo en un prototipo interactivo navegable en Figma (con transiciones clicables entre pantallas) y grabar el video de navegación correspondiente (Anexo C).

## 4.6. Web Applications UX/UI Design

### 4.6.1. Web Applications Wireframes

**Wireframes – Modo Administrador**


Los wireframes del **modo Administrador** representan la primera aproximación al diseño de la interfaz de esta vista de la aplicación.  
Se han elaborado en formato blanco y negro, sin imágenes ni estilos gráficos, con el objetivo de centrarse en la estructura, navegación y jerarquía de la información que manejará el administrador.

A continuación, se presenta un resumen de cada una de las secciones principales del modo Administrador.

**1. Dashboard**

**Propósito:** Vista general del estado de la plataforma.  
**Elementos clave:**
- Panel con métricas principales (usuarios activos, reportes recientes, accesos).
- Gráficas de estadísticas generales.
- Acceso rápido a notificaciones.

**2. Guests**

**Propósito:** Control y administración de los perfiles que usan la plataforma.  
**Elementos clave:**
- Lista de usuarios con buscador y filtros.
- Botón para agregar, editar o eliminar usuarios.
- Tabla con información básica (nombre, correo, rol, estado).

![Wireframe del dashboard administrativo](assets/chapter-4/web/wireframes/admin/admin-dashboard.png)

**3. Staff**

**Propósito:** Definir los niveles de acceso de cada tipo de usuario.  
**Elementos clave:**
- Tabla de roles existentes.
- Información y datos del staff con el que trabaja.

**4. Hotels and rooms**  
**Propósito:** Gestión de la cadena hotelera administrada en la plataforma.  
**Elementos clave:**
- Lista de hoteles con buscador y filtros (ciudad, estado, categoría).
- Detalle del hotel seleccionado (información general, servicios, estadísticas).
- Campo para ingresar número de habitación y botón *Ver detalle*.
- Vista de detalle de habitación con estado, tipo, huésped actual, check-in/out y acciones rápidas.

![Wireframe administrativo de hoteles y habitaciones](assets/chapter-4/web/wireframes/admin/admin-hotels-and-rooms.png)

**5. Booking**

**Propósito:** Control y gestión de todas las reservas realizadas en los hoteles.  
**Elementos clave:**
- Calendario interactivo para visualizar y administrar reservas por día, semana o mes.
- Lista de reservas con buscador y filtros (hotel, fecha, estado).
- Detalle de la reserva (huésped, habitación, fechas, monto).
- Botones para modificar, confirmar o cancelar reservas.
- Indicadores de ocupación y disponibilidad directamente desde el calendario.

**6. Payments**

**Propósito:** Administración de ingresos y egresos financieros en la plataforma.  
**Elementos clave:**
- Registro de pagos recibidos de huéspedes y clientes.
- Registro de egresos: pagos a staff, proveedores y compras de stock.
- Tablas y filtros por fecha, hotel, método de pago y categoría.
- Reportes de gastos, ingresos y ganancias.
- Gráficos comparativos y dashboard financiero.

![Wireframe administrativo de reservas y pagos](assets/chapter-4/web/wireframes/admin/admin-bookings-and-payments.png)

**7. Sevices and Products**

**Propósito:** Gestión integral de servicios y dispositivos tecnológicos de Smart Stay.  
**Elementos clave:**
- Tabla general con categorías: limpieza, alimentos, tecnología, amenities.
- Columnas: nombre, categoría, estado, stock, ubicación, proveedor.
- Filtros por hotel, piso, habitación y categoría.
- Vista de detalle de cada producto con historial, estado y mantenimiento.

**8. Reviews**

**Propósito:** Seguimiento de la experiencia de los huéspedes y tickets de soporte.  
**Elementos clave:**
- Lista de comentarios y calificaciones por hotel y servicio.
- Filtros por fecha, hotel, tipo de reseña o ticket.
- Vista de detalle con respuesta del staff.
- Estadísticas de satisfacción y gráficos de tendencias.
- Panel de tickets: abiertos, en proceso, cerrados.  
  ![Wireframe administrativo de servicios, productos y reseñas](assets/chapter-4/web/wireframes/admin/admin-services-products-reviews.png)

**9. Support**

**Propósito:** Gestión de los tickets creados por los hoteles y usuarios hacia Smart Stay.  
**Elementos clave:**
- Lista de tickets recibidos desde los hoteles o usuarios.
- Clasificación por prioridad (alta, media, baja) y estado (pendiente, en proceso, resuelto).
- Filtros por hotel, tipo de problema y fecha.
- Vista de detalle del ticket con historial de comunicación.
- Historial de ticket.
  ![Wireframe administrativo de soporte](assets/chapter-4/web/wireframes/admin/admin-support.png)

**Wireframes – Modo Huésped**

Los wireframes del modo Huésped representan la primera aproximación al diseño de la interfaz de esta vista de la aplicación huesped, el cual ellos ingresanpor un codigo qr que el hotel les brinda para de frente acceder al app huesped.  
Se han elaborado en formato blanco y negro, sin imágenes ni estilos gráficos, con el objetivo de centrarse en la estructura, navegación y jerarquía de la información que manejará el huésped.

**1. Welcome View**

- Solo es una introducción por lo que aparece el logo y un saludo.

**2. Home**
**Propósito:** Pantalla principal con acceso a las funciones más utilizadas.  
**Elementos clave:**
- Barra superior con logo y buscador.
- Banner de bienvenida.
- Acceso rápido a habitaciones, servicios y notificaciones.
- Sección de ofertas o promociones destacadas.

**3. Rooms**
**Propósito:** Explorar y seleccionar opciones de hospedaje.  
**Elementos clave:**
- Información básica (número y estado de habitación).
- Controles de ambiente: temperatura, luces, cortinas, TV, música.
- Servicios rápidos: limpieza inmediata o programada, amenities, minibar digital.
- Botón de asistencia y emergencia.  
  ![wapphuesped1.png](assets/chapter-4/mobile/wireframes/guest/guest-rooms.png)

**4. Services**
**Propósito:** Acceder a servicios adicionales ofrecidos por el hotel.  
**Elementos clave:**
- Categorías de servicios (gimnasio, parking, restaurante, eventos).

**5. Map**
**Propósito:** Orientar al huésped dentro del hotel y ofrecer rutas y descubrimientos locales.  
**Elementos clave:**
- Mapa interactivo del hotel con puntos de interés (piscina, gimnasio, restaurantes, lobby, salones).
- Indicación de la ubicación de la habitación del huésped y rutas internas (wayfinding) hacia cualquier punto.
- Opciones de búsqueda y filtros (por tipo de servicio, accesibilidad, horarios).

**6. Profile**
**Propósito:** Gestionar los datos del huésped.  
**Elementos clave:**
- Información personal (nombre, correo, teléfono).
- Preferencias de pago y métodos guardados.

**7. Notifications**
**Propósito:** Informar al huésped sobre novedades y recordatorios.  
**Elementos clave:**
- Lista de notificaciones recientes (confirmaciones de reserva, promociones, mensajes del hotel).
- Botón para marcar como leídas o eliminar notificaciones.  
  ![wapphuesped2.png](assets/chapter-4/mobile/wireframes/guest/guest-notifications.png)

**Wireframes – Modo Staff**

Los wireframes del modo Staff representan la primera aproximación al diseño de la interfaz de esta vista de la aplicación.  
Se han elaborado en formato blanco y negro, sin imágenes ni estilos gráficos, con el objetivo de centrarse en la estructura, navegación y jerarquía de la información que manejará el personal del hotel.

**1. Introduction**
**Propósito:** Pantalla inicial de bienvenida y presentación de la app Staff.  
**Elementos clave:**
- Logo.
- Breve mensaje de bienvenida.

**2. Login**
**Propósito:** Autenticar al personal del hotel para acceder a la app.  
**Elementos clave:**
- Campos de correo electrónico y contraseña.
- Botón de Iniciar Sesión.
- Opción de Recuperar contraseña.

**3. Home / Dashboard**
**Propósito:** Pantalla principal con resumen de tareas y registro de horas.  
**Elementos clave:**
- Registro de horas: botones para marcar Entrada, Receso y Salida.
- Tabla de historial diario de horas trabajadas.
- Lista resumida de tareas del día con estado (pendiente/completado).

**4. Tasks**
**Propósito:** Gestionar todas las tareas asignadas al staff.  
**Elementos clave:**
- Lista completa de tareas diarias con habitación, tipo de tarea, piso.
- Estado de tarea con emoticonos: ✅ Completado / ❌ Pendiente.     
  ![wappstaff1.png](assets/chapter-4/mobile/wireframes/staff/staff-tasks.png)

**5. Services / Products**
**Propósito:** Registrar entrega de servicios y productos a habitaciones.  
**Elementos clave:**
- Lista de servicios/productos por entregar (Room Service, Mini Bar, Amenities, etc.).
- Cantidad y habitación correspondiente.
- Estado de entrega con emoticonos: ✅ Entregado / ❌ Pendiente.

**6. Booking**
**Propósito:** Consultar y gestionar reservas asignadas al staff.  
**Elementos clave:**
- Sección de búsqueda de cliente.
- Lista de reservas con habitación, huésped, fecha, estado de check-in/check-out.
- Semáforo de estados: 🔴 Pendiente / 🟢 Completado.

**7. Profile**
**Propósito:** Gestionar la información personal del staff y las preferencias de la app.  
**Elementos clave:**
- Foto y datos personales (nombre, correo, teléfono).
- Cambiar contraseña, editar y cerrar sesión.

**8. Notifications**
**Propósito:** Informar al staff sobre novedades, cambios de tareas o alertas importantes.  
**Elementos clave:**
- Lista de notificaciones recientes (cambios de turno, emergencias, avisos de tareas).
- Botón para marcar como leído o eliminar notificaciones.  
  ![wappstaff2.png](assets/chapter-4/mobile/wireframes/staff/staff-notifications.png).

### 4.6.2. Web Applications Wireflow Diagrams

**Web Applications Wireflow Diagrams – Modo Administrador**

**Propósito:**  
Mostrar cómo cada sección del administrador se conecta a través del menú principal.
![webwireflowadmi.png](assets/chapter-4/web/wireflows/admin/admin-wireflow.png)

**Menú Principal (Administrador)**

Desde cualquier sección, el menú permite acceder a:

1.**Intro** - Pantalla de inicio a app Adminstrator luego de iniciar sesión.
2. **Dashboard** – Resumen general de actividad, métricas y gráficos.
3. **Guests** – Gestión de perfiles de usuarios; agregar, editar o eliminar.
4. **Staff** – Gestión del personal; roles, turnos y contacto.
5. **Hotels / Rooms** – Administración de hoteles, habitaciones y disponibilidad.
6. **Booking** – Calendario de reservas; agregar, modificar o cancelar reservas.
7. **Payments** – Visualización y gestión de transacciones y estados de pago.
8. **Services / Productos** – Gestión de servicios del hotel y productos adicionales.
9. **Reviews** – Panel de comentarios de huéspedes con gráficos de satisfacción.
10. **Support / Tickets** – Crear tickets de ayuda y consultar su estado.

**Flujo General (Wireflow)**

- **Dashboard**: centro de información y acceso rápido a secciones principales por botones. En los gráficos de ganancia y pérdidas el botón "See Reviews" te deriva **Reviews** y en los gráficos porcentual de habitaciones ocupadas el botón "check Booking" te deriva a **Booking**.
- **Menú Bar**: conecta directamente a las 9 secciones.
- Secciones interrelacionadas:
    - **Staff, Guests, Hotels** se conecta con **Reviews** ya que allí se derivan los comentarios sobre el staff huésped y el hotel.
    - **Booking** se relaciona con **Guests** para ver los clientes de cada reserva hecha.

**Web Applications Wireflow Diagrams – Modo Huésped**

**Propósito:**  
Mostrar cómo cada sección de la app para huéspedes se conecta a través del menú principal y elementos persistentes (como el icono de notificaciones).

![webwireflowhuesped.png](assets/chapter-4/web/wireflows/guest/guest-wireflow.png)

**Secciones Principales**

1. **Intro** – Pantalla inicial, solo se conecta a **Home**.
2. **Home** – Vista principal; acceso a todas las secciones mediante el menú.
3. **Rooms** – Detalles de la habitación asignada o disponible; acceso desde el menú.
4. **Services** – Servicios del hotel disponibles para el huésped; acceso desde el menú.
5. **Map** – Ubicación del hotel, puntos de interés; acceso desde el menú.
6. **Profile** – Datos del huésped, preferencias y configuración; acceso desde el menú.
7. **Notifications** – Alertas y mensajes importantes; acceso mediante un icono persistente arriba, visible desde todas las secciones.

**Flujo General (Wireflow)**

- **Intro** → **Home**
- **Home** → conecta a **Rooms**, **Services**, **Map**, **Profile** mediante el menú principal.
- **Notifications** → accesibles desde cualquier sección a través del icono superior.

**Web Applications Wireflow Diagrams – Modo Staff**

**Propósito:**  
Mostrar cómo cada sección de la app para staff se conecta a través del menú principal y elementos persistentes (como el icono de notificaciones).
![webwireflowstaff.png](assets/chapter-4/web/wireflows/staff/staff-wireflow.png)

**Secciones Principales**

1. **Intro** – Pantalla inicial, conecta al **Login**.
2. **Login** – Pantalla de acceso; una vez autenticado, va a **Home**. Para ellos siempre es necesario que hagan login por el uso continuo del app a diferencia del huésped que solo tienen acceso durante su estadía.
3. **Home** – Vista principal; acceso a todas las secciones mediante el menú.
4. **Tasks** – Lista y gestión de tareas asignadas; acceso desde el menú.
5. **Services** – Gestión de servicios ofrecidos por el staff; acceso desde el menú.
6. **Booking** – Visualización de reservas relacionadas con el staff; acceso desde el menú.
7. **Profile** – Datos del staff y configuración personal; acceso desde el menú.
8. **Notifications** – Alertas y mensajes importantes; accesibles mediante un icono persistente que aparece en todas las secciones.

**Flujo General (Wireflow)**

- **Intro** → **Login** → **Home**
- Desde **Home** se puede acceder mediante el menú a: **Tasks**, **Services**, **Booking**, **Profile**
- **Notifications** → accesibles desde cualquier sección a través del icono superior.

### 4.6.3. Web Applications Mock-ups

**Mockups – Modo Administrador**

Los mockups muestran la interfaz final del administrador de SmartStay, incluyendo **colores, tipografía, iconos, imágenes y logos**, reflejando la identidad visual de la plataforma.

**1. Dashboard**
- Paleta de colores corporativa aplicada a gráficos y métricas.
- Gráficos circulares y de barras con animaciones.
- Iconos para alertas, reservas y notificaciones.
- Ilustraciones o imágenes para resaltar métricas clave.

**2. Huéspedes**
- Tarjetas visuales para cada huésped con foto, nombre y estado.
- Botones coloreados según función (agregar: verde, eliminar: rojo).
- Filtros y buscador estilizados con iconos.

**3. Staff**
- Tabla con fotos de perfil, roles y horarios.
- Indicadores de estado con colores o iconos.
- Botones consistentes con la paleta de SmartStay.

**4. Hoteles**
- Cards con imagen del hotel o miniaturas.
- Indicadores visuales de ocupación y disponibilidad.
- Botones de acción con efectos hover.

**5. Reservas**
- Calendario visual con colores según estado (confirmada, pendiente, cancelada).
- Tarjetas de reserva con foto del huésped y detalles.
- Botones destacados para aprobar, modificar o cancelar.

**6. Pagos**
- Tabla con iconos de métodos de pago (tarjeta, Yape, Plin).
- Resaltado de pagos pendientes con color.
- Botones para generar facturas con efectos visuales.

**7. Servicios y Productos**
- Cards o listas con imágenes de productos y servicios.
- Indicadores de disponibilidad con colores y símbolos.
- Botones con iconos para editar, eliminar o agregar.

**8. Reseñas**
- Panel con estrellas de puntuación y colores según valoración.
- Tarjetas de comentarios con avatar del huésped y fecha.
- Gráficos visuales de satisfacción general.

**9. Soporte**
- Tabla de tickets con colores según estado (pendiente, en proceso, finalizado).
- Formulario visual con iconos y campos destacados.
- Botones de acción consistentes con la paleta.

**Elementos generales**
- Logo de SmartStay visible en header o menú lateral.
- Paleta de colores corporativa aplicada a fondos, botones y textos.
- Tipografía uniforme que diferencia títulos, subtítulos y contenido.
- Iconografía consistente para acciones, estados y navegación.
- Feedback visual en botones e interacciones (hover, clic, activo).

![mockupadmin1.png](assets/chapter-4/web/mockups/admin/admin-01.png)
![mockupadmin2.png](assets/chapter-4/web/mockups/admin/admin-02.png)
![mockupadmin3.png](assets/chapter-4/web/mockups/admin/admin-03.png)

**Mockups – Modo Huésped**

Los mockups muestran la interfaz final del usuario huésped en SmartStay, incluyendo **colores, tipografía, iconos, imágenes y logos**, reflejando la identidad visual y la experiencia de usuario.

**1. Introducción**
- Pantalla de bienvenida con **logo y colores corporativos**.
- **Imágenes o ilustraciones atractivas** para la experiencia inicial.
- Botón destacado para comenzar y acceder a Home.

**2. Home**
- Panel con **resumen de reservas y notificaciones recientes**.
- Cards visuales para acceder a habitaciones, servicios y mapa.
- **Botones e iconos claros** para navegación rápida.

**3. Habitación**
- Tarjetas con fotos de la habitación y detalles (tipo, servicios incluidos, disponibilidad).
- Indicadores visuales de estado de limpieza o check-in/check-out.
- Botones para solicitar servicio o hacer reservas adicionales.

**4. Servicios**
- Lista o cards de servicios disponibles (spa, lavandería, comida, etc.) con imágenes.
- Indicadores de disponibilidad y precios.
- Botones para solicitar o reservar servicios fácilmente.

**5. Mapa**
- Mapa interactivo con **ubicación del hotel, habitaciones y servicios cercanos**.
- Iconos para puntos de interés y rutas dentro del hotel.
- Colores y estilo consistente con la identidad visual.


**6. Perfil**
- Información personal del huésped con **foto y datos básicos**.
- Botones para editar información o preferencias.
- Indicadores de estado de membresía o historial de reservas.

**7. Notificaciones**
- Lista de notificaciones recientes con **iconos y colores según tipo** (alerta, mensaje, promoción).
- Botones para marcar como leído o eliminar.
- Diseño consistente con la paleta y tipografía de la app.

**Elementos generales**
- Logo de SmartStay visible en header o menú.
- Paleta de colores corporativa aplicada a fondos, botones y textos.
- Tipografía uniforme que diferencia títulos, subtítulos y contenido.
- Iconografía consistente para acciones, estados y navegación.
- Feedback visual en botones e interacciones (hover, clic, activo).

![mockuphuesped1.png](assets/chapter-4/mobile/mockups/guest/guest-01.png)
![mockuphuesped2.png](assets/chapter-4/mobile/mockups/guest/guest-02.png)

**Mockups – Modo Staff**

Los mockups muestran la interfaz final del personal de SmartStay, incluyendo **colores, tipografía, iconos, imágenes y logos**, reflejando la identidad visual y la experiencia de usuario para el staff.

**1. Introducción**
- Pantalla de bienvenida con **logo y colores corporativos**.
- **Ilustraciones o imágenes** que reflejan la experiencia inicial.
- Botón destacado para avanzar al login.

**2. Login**
- Formulario con **campos destacados** para correo y contraseña.
- Botón principal con **color corporativo** para iniciar sesión.
- Iconos de seguridad y feedback visual al ingresar datos incorrectos.

**3. Home**
- Panel con **resumen de tareas, reservas y notificaciones recientes**.
- Cards visuales para acceder a tareas, servicios, reservas y perfil.
- Botones e iconos claros para navegación rápida.

**4. Tareas**
- Lista o cards de tareas asignadas con **estado visual** (pendiente, en proceso, finalizado).
- Botones para marcar tareas completadas o reasignar.
- Indicadores de prioridad con colores y símbolos.

**5. Servicios**
- Lista de servicios a realizar o supervisar, con **imágenes o iconos representativos**.
- Indicadores de estado y disponibilidad.
- Botones para actualizar estado o registrar finalización.

**6. Reservas**
- Calendario visual mostrando reservas asignadas al staff.
- Tarjetas de reserva con detalles resumidos y foto del huésped.
- Botones para confirmar asistencia o marcar tareas relacionadas a la reserva.

**7. Perfil**
- Información personal del staff con **foto, rol y datos de contacto**.
- Botones para editar información y configurar preferencias.
- Indicadores de estado activo/inactivo.

**8. Notificaciones**
- Lista de notificaciones recientes con **iconos y colores según tipo** (alerta, mensaje, aviso).
- Botones para marcar como leído o eliminar.
- Diseño consistente con la paleta y tipografía de la app.

**Elementos generales**
- Logo de SmartStay visible en header o menú.
- Paleta de colores corporativa aplicada a fondos, botones y textos.
- Tipografía uniforme que diferencia títulos, subtítulos y contenido.
- Iconografía consistente para acciones, estados y navegación.
- Feedback visual en botones e interacciones (hover, clic, activo).

![mockupstaff1.png](assets/chapter-4/mobile/mockups/staff/staff-01.png)
![mockupstaff2.png](assets/chapter-4/mobile/mockups/staff/staff-02.png)

### 4.6.4. Web Applications User Flow Diagrams

**Rol 1:** Administrador del hotel

**Objetivo:** Gestionar todas las áreas del hotel de manera eficiente desde un panel centralizado, incluyendo huéspedes, staff, reservas, pagos, servicios, reseñas y soporte.

**Cómo ayuda el diagrama:** Permite identificar los pasos necesarios para realizar tareas frecuentes y optimizar la navegación para máxima eficiencia.

**Happy Paths:**
![happypathadmi.png](assets/chapter-4/mobile/user-flows/admin/admin-happy-path.png)
**Link para visualizar mejor:** [https://shorturl.at/7UPcY](https://lucid.app/lucidchart/dc345c68-b9ba-4b68-ba59-d33a107cd547/edit?viewport_loc=-2020%2C-505%2C6554%2C2712%2C0_0&invitationId=inv_f306e465-ed6b-4d99-9d15-d416cfe5ca03)

**Unhappy Paths:**
![unhappypathadmi.png](assets/chapter-4/mobile/user-flows/admin/admin-unhappy-path.png)
**Link para visualizar mejor:** [https://shorturl.at/7UPcY](https://lucid.app/lucidchart/5b49d2f9-1e2c-495a-bb48-a86af3f68d15/edit?viewport_loc=-805%2C345%2C3936%2C1628%2C0_0&invitationId=inv_3de7ece2-dc86-4690-95d5-4ab9db028e9a)

**Rol 2:** Huésped del hotel

**Objetivo:** Permitir al huésped consultar y gestionar su estadía, incluyendo habitaciones, servicios, mapa, perfil y notificaciones.
**Cómo ayuda el diagrama:** Visualiza los pasos más rápidos e intuitivos para que el huésped acceda a la información que necesita y realice solicitudes con facilidad.

**Happy Paths:**
![happypathhuesped.png](assets/chapter-4/mobile/user-flows/guest/guest-happy-path.png)
**Link para visualizar mejor:** [https://shorturl.at/7UPcY](https://lucid.app/lucidchart/7b89dd53-b257-4f78-97e3-1b599d6b85e5/edit?viewport_loc=-1918%2C-477%2C5700%2C2358%2C0_0&invitationId=inv_9502d876-be63-41c8-acb4-1d8e2ca1de0d)

**Unhappy Paths:**
![unhappypathhuesped.png](assets/chapter-4/mobile/user-flows/guest/guest-unhappy-path.png)
**Link para visualizar mejor:** [https://shorturl.at/7UPcY](https://lucid.app/lucidchart/18fbfec8-9c89-4794-8f4b-a9242e4db649/edit?viewport_loc=-930%2C-4%2C3511%2C1453%2C0_0&invitationId=inv_bbc495e4-6bb4-418f-a0ac-65c431096cd6)


**Rol 3:** Personal del hotel (staff)

**Objetivo:** Permitir al staff gestionar tareas, servicios, reservas y comunicaciones con eficiencia.
**Cómo ayuda el diagrama:** Identifica pasos clave para que el personal cumpla sus responsabilidades sin confusión y con mínima navegación.

**Happy Paths:**
![happypathstaff.png](assets/chapter-4/mobile/user-flows/staff/staff-happy-path.png)
**Link para visualizar mejor:** [https://shorturl.at/7UPcY](https://lucid.app/lucidchart/9f2ebd7e-4046-4322-967e-5ebba51fb97c/edit?viewport_loc=-1647%2C-458%2C3981%2C1647%2C0_0&invitationId=inv_fdadb516-80a9-47ea-bb85-0561af5c0704)

**Unhappy Paths:**
![unhappypathstaff.png](assets/chapter-4/mobile/user-flows/staff/staff-unhappy-path.png)
**Link para visualizar mejor:** [https://shorturl.at/7UPcY](https://lucid.app/lucidchart/543c4cad-5bce-40bc-bc29-8a1f2a604a63/edit?viewport_loc=-2062%2C-511%2C5080%2C2102%2C0_0&invitationId=inv_8e3a4604-fe5c-4655-addc-5f16e8fb91d4)

## 4.7. Web Applications Prototyping

El prototipo permite simular la navegación entre todas las secciones principales mediante **carga dinámica de contenido**, mostrando cómo el administrador se moverá a través de los caminos definidos en los **User Flow Diagrams**, asegurando fluidez y coherencia en la experiencia de usuario.
En este caso presentaremos el prototipo del app principal que es del modo administrador:
[https://shorturl.at/7UPcY](https://www.figma.com/proto/RqI67mkRZ1AwuQNTcuGBvA/Sin-t%C3%ADtulo?node-id=48-3793&p=f&t=4u5X36WGvtb7jWe4-1&scaling=min-zoom&content-scaling=fixed&page-id=0%3A1)

**Recorrido documentado del prototipo:** el administrador ingresa por el **Login**, aterriza en el **Dashboard** con el resumen de reservas y ocupación, navega hacia **Hoteles y Habitaciones** para gestionar el inventario, hacia **Reservas y Pagos** para revisar transacciones, hacia **Servicios/Productos y Reseñas** para administrar el catálogo y feedback de huéspedes, y hacia **Soporte** para atender incidencias del staff. Cada transición reutiliza los componentes definidos en los wireframes y mock-ups de la sección 4.6, manteniendo consistencia visual entre pantallas.

**Pendiente:** grabar y publicar el video de navegación del prototipo web (Anexo C); el recorrido descrito arriba sirve de guion base para esa grabación.

## 4.8. Domain-Driven Software Architecture

**Design-Level EventStorming**


![terminology.jpg](assets/chapter-4/mobile/prototyping/terminology.png)

**Step 1: Unstructured Exploration:**

![step1.jpg](assets/chapter-4/mobile/prototyping/steps/step-01.png)

**Step 2: Timelines:**

![step2.jpg](assets/chapter-4/mobile/prototyping/steps/step-02.png)

**Step 3: Paint Points:**

![step3.jpg](assets/chapter-4/mobile/prototyping/steps/step-03.png)

**Step 4: Pivotal Points:**

![step4.jpg](assets/chapter-4/mobile/prototyping/steps/step-04.png)

**Step 5: Commands:**

![step5.jpg](assets/chapter-4/mobile/prototyping/steps/step-05.png)

**Step 6: Policies:**

![step6.jpg](assets/chapter-4/mobile/prototyping/steps/step-06.png)

**Step 7: Read models:**

![step7.jpg](assets/chapter-4/mobile/prototyping/steps/step-07.png)

**Step 8: External Systems:**

![step8.jpg](assets/chapter-4/mobile/prototyping/steps/step-08.png)

**Step 9: Aggregates:**

![step9.jpg](assets/chapter-4/mobile/prototyping/steps/step-09.png)

**Step 10: Bounded Contexts:**

![step10.jpg](assets/chapter-4/mobile/prototyping/steps/step-10.png)

**Link para visualizar mejor:** [https://shorturl.at/7UPcY](https://miro.com/app/board/uXjVJ9iB8iU=/?share_link_id=650007847940)

### 4.8.1. Software Architecture Context Diagram

![SystemContext.png](assets/chapter-4/architecture/context/system-context.png)

### 4.8.2. Software Architecture Container Diagrams

![Containers.png](assets/chapter-4/architecture/containers/containers.png)

### 4.8.3. Software Architecture Components Diagrams

**Api Components**
![Apicomponents.png](assets/chapter-4/architecture/components/api-components.png)


**IoT Gateway Components**
![IotGatewayComponets.png](assets/chapter-4/architecture/components/iot-gateway-components.png)

## 4.9. Software Object-Oriented Design

### 4.9.1. Class Diagrams


![AuthComponentClassDiagram.png](assets/chapter-4/object-oriented-design/class-diagrams/Auth-component-class-diagram.png)

Este diagrama detalla las clases responsables de la gestión de la identidad y el acceso en el sistema. Incluye la jerarquía de User con sus roles especializados (Guest, Host, HotelStaff), el AuthService que contiene la lógica de negocio para el registro y la autenticación, y la interfaz IUserRepository para la persistencia de datos de usuario.

Diagrama de Clases: Componente de Gestión de Propiedades y Operaciones

![PropertyComponentClassDiagram.png](assets/chapter-4/object-oriented-design/class-diagrams/Property-component-class-diagram.png)

Este diagrama muestra el diseño de clases para la gestión del inventario y las operaciones del hotel. Incluye las entidades Property y Room, que representan los activos físicos, y el PropertyService que maneja su estado y disponibilidad. Es importante destacar que este componente también actúa como el origen de los comandos de IoT, utilizando la interfaz IIoTCommandPublisher para iniciar acciones en el mundo físico.

Diagrama de Clases: Componente de Gestión de Reservas

![BookingComponentClassDiagram.png](assets/chapter-4/object-oriented-design/class-diagrams/Booking-component-class-diagram.png)

Este diagrama presenta el diseño de clases para el componente central de reservas. Muestra las entidades de dominio Booking y Review, y el BookingService que actúa como orquestador. Este servicio interactúa con otros componentes a través de adaptadores (IPropertyServiceAdapter, IBillingServiceAdapter) para verificar disponibilidad y procesar pagos, gestionando así el flujo completo de una reserva.

Diagrama de Clases: Componente de Facturación

![BillingComponentClassDiagram.png](assets/chapter-4/object-oriented-design/class-diagrams/Billing-component-class-diagram.png)

Este diagrama ilustra la estructura interna del componente de facturación. Se definen las entidades Payment e Invoice, el servicio BillingService que orquesta el proceso de pago, y los adaptadores (IPaymentGatewayAdapter, IAuthServiceAdapter) que se comunican con sistemas externos y otros componentes internos para garantizar transacciones seguras y autorizadas.

Diagrama de Clases: Componente Gateway IoT

![IotGatewayComponentClassDiagram.png](assets/chapter-4/object-oriented-design/class-diagrams/IotGateway-component-class-diagram.png)

Este diagrama detalla la arquitectura interna del componente técnico Gateway IoT. Su diseño se basa en un flujo de procesamiento de mensajes para desacoplar la lógica de negocio del hardware: un MessageListener recibe órdenes, un RulesEngine las interpreta, IDeviceController las especializa, y un ICloudApiClient se comunica con la plataforma externa del fabricante. Este patrón abstrae la complejidad de la integración con dispositivos físicos.

**Diagrama de clases — export físico (aplicación móvil):**

![MovilDev-Aplicaciones-moviles-Physical_Export.png](assets/chapter-4/architecture/deployment/mobile-physical-export.png)

### 4.9.2. Class Dictionary

A continuación se documentan las clases principales de cada componente del diseño orientado a objetos (sección 4.9.1), detallando su tipo, atributos/operaciones clave y responsabilidad dentro del sistema.

**Componente de Autenticación (Auth)**

| Clase | Tipo | Atributos / Operaciones principales | Responsabilidad |
| :--- | :--- | :--- | :--- |
| `User` | Clase base (abstracta) | `id`, `name`, `email`, `passwordHash`, `role` | Representa la identidad común de cualquier usuario del sistema y expone el contrato de autenticación. |
| `Guest` | Subclase de `User` | Hereda de `User` | Especializa al usuario huésped, habilitando reservas y reseñas. |
| `Host` | Subclase de `User` | Hereda de `User` | Especializa al usuario propietario/anfitrión, habilitando la gestión de propiedades. |
| `HotelStaff` | Subclase de `User` | Hereda de `User` | Especializa al usuario staff operativo, habilitando la gestión de tareas del hotel. |
| `AuthService` | Servicio de dominio | `register()`, `login()`, `validateToken()` | Contiene la lógica de negocio para registro, autenticación y validación de sesión. |
| `IUserRepository` | Interfaz | `findById()`, `findByEmail()`, `save()` | Abstrae la persistencia de usuarios, desacoplando `AuthService` del motor de base de datos. |

**Componente de Propiedades y Operaciones (Property)**

| Clase | Tipo | Atributos / Operaciones principales | Responsabilidad |
| :--- | :--- | :--- | :--- |
| `Property` | Entidad | `id`, `hostId`, `name`, `location` | Representa el hotel/propiedad registrado por un anfitrión. |
| `Room` | Entidad | `id`, `propertyId`, `roomNumber`, `type`, `status` | Representa una habitación del inventario y su disponibilidad. |
| `PropertyService` | Servicio de dominio | `updateAvailability()`, `assignRoom()` | Gestiona el estado e inventario de propiedades y habitaciones. |
| `IIoTCommandPublisher` | Interfaz | `publishCommand()` | Permite que el componente de propiedades emita comandos hacia el Gateway IoT. |

**Componente de Reservas (Booking)**

| Clase | Tipo | Atributos / Operaciones principales | Responsabilidad |
| :--- | :--- | :--- | :--- |
| `Booking` | Entidad | `id`, `guestId`, `propertyId`, `checkInDate`, `checkOutDate`, `status` | Representa una reserva realizada por un huésped. |
| `Review` | Entidad | `id`, `bookingId`, `rating`, `comment` | Representa la calificación y comentario dejados tras una estadía. |
| `BookingService` | Orquestador | `createBooking()`, `cancelBooking()` | Coordina la creación/cancelación de reservas validando disponibilidad y pago. |
| `IPropertyServiceAdapter` | Interfaz (adaptador) | `checkAvailability()` | Consulta disponibilidad de habitaciones en el componente Property. |
| `IBillingServiceAdapter` | Interfaz (adaptador) | `requestPayment()` | Solicita el procesamiento de pago al componente Billing. |

**Componente de Facturación (Billing)**

| Clase | Tipo | Atributos / Operaciones principales | Responsabilidad |
| :--- | :--- | :--- | :--- |
| `Payment` | Entidad | `id`, `bookingId`, `amount`, `status` | Representa un cobro asociado a una reserva. |
| `Invoice` | Entidad | `id`, `paymentId` | Representa el comprobante generado tras un pago exitoso. |
| `BillingService` | Orquestador | `processPayment()`, `generateInvoice()` | Orquesta el ciclo de pago y emisión de comprobantes. |
| `IPaymentGatewayAdapter` | Interfaz (adaptador) | `charge()` | Se comunica con la pasarela de pagos externa. |
| `IAuthServiceAdapter` | Interfaz (adaptador) | `verifyUser()` | Valida la identidad del usuario antes de autorizar el cobro. |

**Componente Gateway IoT**

| Clase | Tipo | Atributos / Operaciones principales | Responsabilidad |
| :--- | :--- | :--- | :--- |
| `MessageListener` | Componente técnico | `onMessage()` | Recibe las órdenes/eventos entrantes desde los dispositivos o servicios. |
| `RulesEngine` | Componente técnico | `evaluate()` | Interpreta las órdenes recibidas y determina la acción a ejecutar. |
| `IDeviceController` | Interfaz | `execute()` | Especializa la ejecución de la orden según el tipo de dispositivo IoT. |
| `ICloudApiClient` | Interfaz | `sendToCloud()` | Comunica el Gateway con la plataforma en la nube del fabricante del dispositivo. |

## 4.10. Database Design

### 4.10.1. Relational/Non-Relational Database Diagram

Las decisiones clave tomadas, basadas directamente en nuestros diagramas de clases:

Traducción de Clases a Tablas: Cada clase de entidad (aquellas que guardan datos, como User, Property, Booking) se convierte en una tabla. Las clases de servicio e interfaces (AuthService, IUserRepository, etc.) no se convierten en tablas porque representan comportamiento, no datos.

Componentes sin Persistencia: Los componentes puramente técnicos como el Gateway IoT (MessageListener, RulesEngine, etc.) manejan datos en tránsito (mensajes, comandos) y no requieren persistencia en la base de datos relacional. Por lo tanto, no tienen tablas asociadas.

Nomenclatura: Se utiliza snake_case (ej: check_in_date) para nombres de tablas y columnas, una convención estándar en bases de datos.

Manejo de Herencia: La jerarquía de User se implementa con la estrategia "Tabla por Subclase" para máxima claridad y normalización.

Tipos de Datos ENUM: Los diferentes estados (BookingStatus, RoomStatus, etc.) se definen como tipos ENUM para garantizar la integridad de los datos.

Relaciones: Todas las asociaciones y composiciones en los diagramas de clases se implementan usando claves foráneas (FOREIGN KEY) con sus respectivas restricciones de multiplicidad (ej: UNIQUE para relaciones uno a uno).

#### Database Diagrams

![database-diagram.png](assets/chapter-4/database/database-diagram.png)

El diagrama muestra las 10 entidades resultantes del mapeo: `users` como tabla base de la jerarquía de roles (`hotel_staff`, `hosts`, `guests`), `properties` y `rooms` para el inventario del hotel, `bookings` como tabla central de reservas, `payments` e `invoices` para el ciclo de facturación, y `reviews` para las calificaciones de huéspedes. Las relaciones reflejan las multiplicidades definidas en los diagramas de clases del apartado 4.9.

---

<div style="page-break-after: always;"></div>

# Capítulo V: Product Implementation

## 5.1. Software Configuration Management

### 5.1.1. Software Development Environment Configuration

### Project Management
Para la gestión del proyecto se emplearon diversas herramientas de comunicación, planificación y control de versiones. Se creó una organización en GitHub para centralizar el repositorio del código fuente y coordinar el trabajo colaborativo del equipo. La comunicación interna se realizó mediante Discord y WhatsApp, mientras que la planificación ágil de tareas se gestionó a través de Trello.

- **Organización del trabajo:** GitHub
- **Reuniones:** Discord
- **Comunicación:** WhatsApp
- **Planificación y asignación de tareas:** Trello
- **Control de versiones:** Git con GitFlow workflow
- **Gestión de Product Backlog y Sprint Backlog:** Trello

**Enlaces**  
-**GitHub:** [GitHub](https://github.com/)  
-**Discord:** [Discord](https://discord.com/)  
-**Trello:** [Trello](https://trello.com/)

### Herramienta de soporte a Agile Development - Trello

**Trello** se utiliza como la herramienta principal para la gestión ágil del proyecto, soportando el marco de trabajo Scrum mediante tableros Kanban personalizados.

**Configuración del tablero Trello para Smart Stay:**

**Estructura de listas (columnas):**
1. **Product Backlog:** User Stories priorizadas pendientes de asignación
2. **Sprint Backlog:** User Stories seleccionadas para el Sprint actual
3. **To Do:** Engineering Tasks listas para comenzar
4. **In Process:** Tasks en desarrollo activo
5. **To Review:** Tasks completadas pendientes de revisión
6. **Done:** Tasks completadas y revisadas

**Elementos de las tarjetas (cards):**
- **Título:** Identificador de la User Story o Engineering Task (ej: US-24, UT-01)
- **Descripción:** Detalle completo de la funcionalidad o tarea
- **Labels (etiquetas):**
  - `Frontend` - Tareas de desarrollo frontend
  - `Backend` - Tareas de desarrollo backend
  - `Documentation` - Tareas de documentación
  - `Bug` - Correcciones de errores
  - `Enhancement` - Mejoras de funcionalidades existentes
  - `High Priority` - Tareas de alta prioridad
- **Miembros asignados:** Responsables de la tarea
- **Checklist:** Subtareas o criterios de aceptación
- **Estimación:** Horas estimadas (4-8 horas por Engineering Task)
- **Due date:** Fecha límite de entrega
- **Attachments:** Mockups, diagramas, enlaces relacionados

**Workflow de gestión:**

1. **Sprint Planning:**
   - Se mueven User Stories del Product Backlog al Sprint Backlog
   - Se descomponen en Engineering Tasks específicas
   - Se asignan responsables y se estiman en horas (4-8 horas máximo)

2. **Daily Development:**
   - Los miembros mueven sus tasks de To Do → In Process al comenzar
   - Actualizan el progreso mediante comentarios
   - Marcan subtareas completadas en checklists

3. **Code Review:**
   - Al completar, se mueve a To Review
   - Otro miembro del equipo revisa y valida
   - Si aprueba, se mueve a Done
   - Si requiere cambios, regresa a In Process

4. **Sprint Review:**
   - Se verifica que todas las tasks del Sprint estén en Done
   - Se documenta el resultado del Sprint
   - Se prepara el siguiente Sprint Backlog

**Integración con GitHub:**
- Enlaces en tarjetas Trello hacia Pull Requests relacionados
- Referencia de números de issue en descripciones
- Sincronización manual de estados entre Trello y GitHub Projects

**Métricas de seguimiento:**
- **Burndown chart:** Seguimiento manual del progreso del Sprint
- **Velocity:** Calculado al finalizar cada Sprint
- **Task completion rate:** Porcentaje de tasks completadas vs planificadas

**Evidencia de uso:**
![Tablero de Trello del sprint](assets/chapter-5/project-management/trello-board.jpg)
*Tablero Trello del Sprint 1 mostrando la organización de tareas*

![Detalle del tablero de Trello](assets/chapter-5/project-management/trello-board-detail.jpg)
*Tablero Trello del Sprint 2 con Engineering Tasks en progreso*


### Requirement Management
Para la fase de levantamiento y priorización de requisitos, se implementaron herramientas que facilitaron la recolección, análisis y documentación de información. Trello fue empleado para la gestión visual de tareas mediante tableros personalizados.  
Además, se utilizó **UXPressia** para el desarrollo de *User Personas*, *Empathy Maps*, *Journey Maps* y *Lean UX Canvas*, mientras que **Miro** sirvió para construir los escenarios *As-Is* y *To-Be* de los procesos del sistema.

**Enlaces**  
-**Trello:** [Trello](https://trello.com/)  
-**UXPressia:** [UXPressia](https://uxpressia.com/)  
-**Miro:** [Miro](https://miro.com/es/)



### Product UX/UI Design
Durante el diseño de la experiencia e interfaz de usuario, el equipo utilizó **Figma** para crear *wireframes*, *mockups* y *prototipos interactivos*, lo cual permitió validar las propuestas de diseño antes de su implementación final.  
Asimismo, se aplicaron principios de usabilidad y diseño centrado en el usuario para garantizar una navegación fluida y consistente.

**Enlaces**  
-**Figma:** [Figma](https://www.figma.com/)



### Software Development
Para el desarrollo de la aplicación se utilizaron distintas herramientas y entornos de programación enfocados en el desarrollo backend y móvil.  

El backend fue implementado con **ASP.NET Core 9 (C#)** empleando el IDE **JetBrains Rider**. Se trata de una única API REST con arquitectura de monolito modular: un solo servicio desplegable, organizado en contextos delimitados (IAM, Perfiles, Alojamiento, Reservas, Pagos, Analítica, Auditoría, Marketing y Media) que se comunican internamente mediante fachadas ACL y eventos de dominio, y que comparten una única base de datos MySQL.  

Por otro lado, el desarrollo móvil se realizó utilizando **Flutter** (lenguaje **Dart**), framework multiplataforma con el que se implementó la aplicación móvil de SmartStay. No se desarrolló código nativo en Kotlin: la carpeta `android/` del proyecto es el andamiaje que genera Flutter para compilar el APK.  

Adicionalmente, se empleó **MySQL** como sistema de gestión de base de datos y **Render** para el despliegue del backend, con **Vercel** para el frontend web y la landing page.  

Finalmente, el proyecto se apoyó en herramientas de control de versiones como **Git y GitHub**, mientras que la instalación y mantenimiento de las IDEs se realizó mediante **JetBrains ToolBox**.

**Enlaces**  
- **JetBrains ToolBox:** [JetBrains ToolBox](https://www.jetbrains.com/toolbox-app/)  
- **JetBrains Rider:** [JetBrains Rider](https://www.jetbrains.com/rider/)  
- **Flutter:** [Flutter](https://flutter.dev/)  
- **Dart:** [Dart](https://dart.dev/)  
- **MySQL:** [MySQL](https://www.mysql.com/)  
- **Render:** [Render](https://render.com/)  
- **Vercel:** [Vercel](https://vercel.com/)  
- **GitHub:** [GitHub](https://github.com/)


### Software Documentation
Para la documentación técnica y la gestión del repositorio, se utilizó **GitHub** siguiendo el flujo de trabajo **GitFlow**.  
Esta estrategia permitió un control de versiones eficiente mediante el uso de ramas específicas para funcionalidades, correcciones y despliegues del proyecto.  
Toda la documentación se redactó en formato **Markdown (.md)**, debido a su legibilidad, simplicidad y compatibilidad con GitHub.

**Enlaces**  
- **GitHub:** [GitHub](https://github.com/)

### Software Deployment
El backend se desplegó en **Render** como un único servicio web basado en contenedor Docker, que aloja la API REST y garantiza la comunicación entre las aplicaciones, la base de datos MySQL y los servicios del sistema Smart Stay.  
Asimismo, la aplicación móvil fue ejecutada y validada en emuladores y dispositivos físicos Android para verificar el correcto funcionamiento de las funcionalidades desarrolladas.

**Enlaces**  
- **Render:** [Render](https://render.com/)  
- **Vercel:** [Vercel](https://vercel.com/)



### 5.1.2. Source Code Management

### Repositorios del proyecto
El proyecto está organizado dentro de una **organización en GitHub**, donde cada módulo cuenta con su propio repositorio según su propósito y tecnología.

**Repositorios individuales de control de versiones:**

- **Aplicación Móvil:**  
  - **Tecnología:** Flutter (Dart)
  - **IDE:** Android Studio
  - **URL del repositorio:** https://github.com/9097-Experimentos-SmartStay/mobile
  - **Plataforma de despliegue:** Emulador Android y dispositivos físicos Android

- **Web Services (Backend):**  
  - **Tecnología:** ASP.NET Core (C#)
  - **IDE:** JetBrains Rider
  - **URL del repositorio:** https://github.com/9097-Experimentos-SmartStay/backend
  - **Arquitectura:** RESTful API
  - **Plataforma de despliegue:** Render

- **Frontend Web:**
  - **Tecnología:** Vue.js
  - **IDE:** Visual Studio Code
  - **URL del repositorio:** https://github.com/9097-Experimentos-SmartStay/frontend
  - **Plataforma de despliegue:** Vercel

- **Landing Page**
  - **Tecnología:** HTML, CSS, JavaScript
  - **URL del repositorio:** https://github.com/9097-Experimentos-SmartStay/landing-page
  - **IDE:** Visual Studio Code
  - **Plataforma de despliegue:** Vercel

- **Informe (Report):**
  - **Tecnología:** Markdown
  - **IDE:** Visual Studio Code
  - **URL del repositorio:** https://github.com/9097-Experimentos-SmartStay/Report

Todos los repositorios implementan el modelo **GitFlow** como flujo de trabajo de colaboración y branching, garantizando un desarrollo ordenado y trazable.

---

### Flujo de trabajo de GitFlow
El flujo de trabajo del proyecto se basa en el modelo **“A Successful Git Branching Model”**, el cual organiza el proceso de desarrollo mediante ramas específicas para cada funcionalidad o corrección.  
Este enfoque permite un control de versiones ordenado y un desarrollo paralelo seguro.

**Diagrama del flujo GitFlow implementado:**

![Diagrama del flujo GitFlow](assets/chapter-5/source-control/gitflow-diagram.png)

---
### Proceso de trabajo con GitFlow

1. **Desarrollo de nuevas funcionalidades:**
   - Se crea una rama `feature/<nombre-funcionalidad>` desde `develop`
   - Se desarrolla y prueba la funcionalidad
   - Se realiza merge a `develop` mediante Pull Request con revisión de código
   - Se elimina la rama feature tras la integración exitosa

2. **Preparación de versiones:**
   - Se crea una rama `release/<version>` desde `develop`
   - Se realizan ajustes finales y correcciones menores
   - Se realiza merge a `main` y se etiqueta la versión
   - Se realiza merge de vuelta a `develop` para mantener sincronización

3. **Correcciones críticas en producción:**
   - Se crea una rama `hotfix/<descripcion>` desde `main`
   - Se corrige el problema de forma urgente
   - Se realiza merge a `main` y `develop`
   - Se etiqueta la nueva versión de corrección

### Estructura de branches (Ramas)

**Main branch (Rama principal):**  
Es la rama principal del proyecto, donde se almacena el código estable y listo para producción.  
Solo se integran cambios que hayan sido probados y validados previamente en las ramas de desarrollo (*develop*) y funcionalidad (*feature/*).  
Esta rama representa el estado más confiable del proyecto y solo se actualiza mediante *merges* desde `develop` (versiones) o desde ramas `hotfix/*` (correcciones urgentes).

**Develop branch (Rama de desarrollo):**  
Actúa como un espacio de integración para el trabajo en equipo.  
Aquí se combinan, prueban y ajustan las nuevas funcionalidades antes de ser fusionadas con la rama principal (*main*).  
Su propósito es garantizar que el código integrado sea funcional y estable antes del despliegue.

**Feature branches (Ramas de funcionalidad):**  
Cada nueva funcionalidad o tarea específica se desarrolla en su propia rama independiente.  
Una vez completada y verificada, se integra nuevamente en la rama de desarrollo (*develop*) mediante Pull Request.

Las ramas de funcionalidad siguen un esquema de nombres descriptivos, como por ejemplo:

- `feature/chapter-01` - Documentación del Capítulo I
- `feature/chapter-02` - Documentación del Capítulo II
- `feature/chapter-03` - Documentación del Capítulo III
- `feature/chapter-04` - Documentación del Capítulo IV
- `feature/chapter-05` - Documentación del Capítulo V
- `feature/user-authentication` - Sistema de autenticación
- `feature/room-management` - Gestión de habitaciones
- `feature/booking-system` - Sistema de reservas

**Release branches (Ramas de versión):**  
Se crean para preparar una nueva versión de producción desde `develop`. Siguen el esquema `release/vMAJOR.MINOR.PATCH`, por ejemplo:

- `release/v1.0.0` - Primera versión estable
- `release/v1.1.0` - Versión con nuevas funcionalidades

**Hotfix branches (Ramas de corrección urgente):**  
Se crean desde `main` para corregir problemas críticos en producción. Siguen el esquema `hotfix/<descripcion>`, por ejemplo:

- `hotfix/login-security` - Corrección de seguridad en login
- `hotfix/payment-error` - Corrección de error en pagos

### Aplicación de GitFlow en el proyecto

Solo `main` y `develop` son ramas permanentes. Las ramas `feature/*`, `fix/*`, `release/*` y `hotfix/*` son **transitorias**: se crean para una tarea y se eliminan al integrarse, por lo que un listado de ramas en un momento dado no refleja el flujo de trabajo. Así se aplica GitFlow en los repositorios del proyecto:

- **Integración diaria:** el trabajo se desarrolla en una rama transitoria creada desde `develop` y se integra de vuelta mediante *Pull Request*. Por ejemplo, en el repositorio del backend el pipeline de CI, la corrección de la política de contraseñas y el despliegue condicionado a los checks entraron como los Pull Requests #11, #12 y #13.
- **Publicación:** cuando `develop` está estable se integra en `main` con un commit de *merge* del tipo `chore(release): merge develop into main`. Ese *merge* dispara los despliegues automáticos de Render y Vercel descritos en 5.1.4.
- **Mensajes de commit:** todos los repositorios usan Conventional Commits (`feat:`, `fix:`, `docs:`, `ci:`, `test:`, `chore:`).
- **Versionado:** las versiones se nombran con versionado semántico (`vMAJOR.MINOR.PATCH`), tanto para las ramas `release/*` como para los tags.

### 5.1.3. Source Code Style Guide &amp; Conventions

### HTML / CSS

- [HTML Style Guide and Coding Conventions](https://www.w3schools.com/html/html5_syntax.asp)
- [Google HTML/CSS Style Guide](https://google.github.io/styleguide/htmlcssguide.html)

**Convenciones aplicadas:**
- Uso de etiquetas **semánticas** para mejorar la estructura, accesibilidad y SEO del sitio.
- Clases CSS escritas en **kebab-case**, por ejemplo: `.main-header`, `.card-title`.
- Identificadores claros, descriptivos y consistentes.
- Organización modular del código mediante hojas de estilo separadas por componente o sección

### Vue.js

- [Google JavaScript Style Guide](https://google.github.io/styleguide/jsguide.html)
- [W3C JavaScript Best Practices](https://www.w3.org/wiki/JavaScript_best_practices)
- [MDN JavaScript Guidelines](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
- [Vue Style Guide](https://vuejs.org/style-guide/)

**Prácticas adoptadas:**
- Código escrito en **ES6+**, priorizando claridad y modularidad.
- Uso de **CamelCase** para variables y funciones.
- Componentes de Vue nombrados en **PascalCase**.
- Implementación de **ESLint** y **Prettier** para análisis estático y formateo automático del código.
- Uso del principio **DRY (Don’t Repeat Yourself)** para evitar duplicaciones.

### C# y ASP.NET Core

- [C# Coding Conventions](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/coding-conventions)
- [Microsoft ASP.NET Core Coding Guidelines](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/?view=aspnetcore-7.0)

**Convenciones aplicadas:**
- Uso de **PascalCase** para clases, interfaces y métodos públicos.
- Uso de **camelCase** para variables locales y parámetros.
- Organización del código en **namespaces** coherentes con la arquitectura del proyecto.
- Comentarios XML para documentación interna de métodos y controladores.
- Pruebas unitarias y escenarios escritos siguiendo la convención **Gherkin (Given-When-Then)**.

### Flutter (Dart)

- [Effective Dart](https://dart.dev/effective-dart)
- [Flutter Style Guide](https://github.com/flutter/flutter/blob/main/docs/contributing/Style-guide-for-Flutter-repo.md)

**Convenciones aplicadas:**

- Uso de **UpperCamelCase** para clases, widgets y tipos (`LoginPage`, `RoomsPage`).
- Uso de **lowerCamelCase** para variables, funciones y parámetros (`guestName`, `validateLogin()`).
- Uso de **snake_case** para nombres de archivos y paquetes.
- Organización del código por capas y funcionalidades (`core`, `domain`, `features`, `shared`).
- Análisis estático con `flutter analyze` y las reglas de `flutter_lints`.

**Componentes utilizados en la aplicación móvil:**

- `Widget`: Unidad básica de la interfaz; las pantallas se componen de widgets reutilizables.
- `Navigator`: Gestiona la navegación entre pantallas.
- `http`: Paquete para consumir la API REST del backend.
- `flutter_secure_storage`: Almacenamiento seguro del token de sesión.

---

### 5.1.4. Software Deployment Configuration

### Landing Page Deployment
La **Landing Page** fue desarrollada con **JavaScript**, **Vite** y **Tailwind CSS**, y se encuentra desplegada públicamente a través de **Vercel**.  
Para su publicación, se cumplieron los siguientes pasos:

1. **Preparación del entorno:**  
   Se creó un repositorio dentro de la organización en **GitHub**, destinado a alojar los archivos de la Landing Page.

2. **Estructura de archivos:**  
   El repositorio se organiza de la siguiente manera:
    - `index.html` → página principal.
    - `src/main.js` → punto de entrada de los scripts.
    - `src/features/` → funcionalidades de la página (formulario de demostración, contacto, testimonios y navegación por perfil).
    - `src/i18n/` → textos en español e inglés (`locales/es.js` y `locales/en.js`) y la lógica del cambio de idioma.
    - `src/styles/main.css` → hoja de estilos principal.
    - `public/` → íconos y recursos estáticos.
    - `vercel.json` → configuración del despliegue.

3. **Configuración en Vercel:**
    - Se importó el repositorio de la Landing Page directamente desde GitHub a **Vercel**.
    - Se seleccionó la rama **main** como fuente de publicación.
    - `vercel.json` declara el *framework* Vite, la instalación con `npm ci`, el comando `npm run build` y el directorio de salida `dist`.
    - El mismo archivo configura la caché inmutable de los recursos versionados y las cabeceras de seguridad `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options` y `Permissions-Policy`.
    - Una vez completado el proceso, Vercel generó automáticamente la URL pública de la Landing Page.

El módulo `src/i18n/` contiene los textos en español e inglés y permite el cambio de idioma dinámico en la interfaz.


### Backend (Web Services)
El **backend** fue desarrollado en **ASP.NET Core con C#**, siguiendo el estilo arquitectónico **RESTful**.  
Su despliegue se realizó en la plataforma **Render**, configurada como un servicio *cloud* para ejecutar la API de forma continua.  
Esto permite mantener el servicio activo, escalable y sincronizado con el repositorio de GitHub.


### Frontend Web Application
La **aplicación web frontend** fue construida con **Vue.js** y **PrimeVue**, integrando una interfaz moderna e interactiva.  
El despliegue se llevó a cabo en **Vercel**, aprovechando su integración con GitHub para habilitar un flujo de despliegue automático.  
Cada actualización en la rama `main` desencadena una nueva versión publicada en producción.


### Integración Continua / Despliegue Continuo (CI/CD)
El proyecto implementa un flujo automatizado de **Integración Continua y Despliegue Continuo (CI/CD)**, con el objetivo de mantener la coherencia entre los entornos de desarrollo y producción.

- Todos los repositorios están conectados directamente a **GitHub**.
- **Render** ejecuta el despliegue automático del backend, y **Vercel** el del frontend web y la landing page, al detectarse *merges* en la rama `main`.
- Este proceso garantiza una actualización constante de los servicios y minimiza la intervención manual en las publicaciones.

### Vercel (Landing Page):
Panel de Vercel del proyecto `smartstay-movildev-landing`: despliegue de producción en estado *Ready*, rama `main` y dominio `smartstay-movildev-landing.vercel.app`:

![Dashboard de Vercel de la landing page](assets/chapter-5/deployment/vercel-dashboard.png)

Landing page publicada en Vercel:

![Landing page desplegada en Vercel](assets/chapter-5/deployment/vercel-landing-live.png)

**La URL pública de la landing page es la siguiente:**  
[https://smartstay-movildev-landing.vercel.app/](https://smartstay-movildev-landing.vercel.app/)

---

El despliegue de la solución considera los siguientes aspectos generales, los cuales garantizan la disponibilidad y correcta operación de los distintos componentes del sistema.

### Mobile Application Deployment

La aplicación móvil fue desarrollada con **Flutter (Dart)**, como un único código base que se compila a APK para Android.

Para la ejecución y validación de la aplicación, se utilizaron las siguientes herramientas y configuraciones:

1. **Preparación del entorno:**  
   Se instaló el SDK de Flutter y el SDK de Android (necesario para compilar el APK), junto con emuladores y dispositivos físicos para las pruebas.

2. **Estructura del proyecto:**  
   El código fuente se organiza en `lib/`:
   - `core/` → configuración y utilidades transversales.
   - `domain/` → entidades y contratos del dominio.
   - `features/` → módulos funcionales (`auth`, `bookings`, `client`, `hotels`, `profile`, `rooms`, `staff`).
   - `shared/` → widgets y recursos compartidos.

3. **Compilación y ejecución:**
   - La aplicación se ejecuta mediante emuladores y dispositivos físicos Android.
   - El APK se genera con `flutter build apk --release`.
   - Las versiones de prueba son administradas mediante GitHub y control de versiones GitFlow.

4. **Servicios integrados:**
   - Integración con la API REST desarrollada en ASP.NET Core mediante el paquete `http`.
   - Comunicación con el backend para reservas, habitaciones y gestión operativa.

### Backend (Web Services)

El backend fue desarrollado en **ASP.NET Core con C#**, siguiendo el estilo arquitectónico **RESTful**.  
Su despliegue se realizó en la plataforma **Render**, configurada como un servicio cloud para ejecutar la API de forma continua.  

Esto permite mantener el servicio activo, escalable y sincronizado con el repositorio de GitHub.

### Integración Continua / Despliegue Continuo (CI/CD)

El proyecto implementa un flujo automatizado de **Integración Continua y Despliegue Continuo (CI/CD)**, con el objetivo de mantener la coherencia entre los entornos de desarrollo y prueba.

- Todos los repositorios están conectados directamente a **GitHub**.
- Render ejecuta el despliegue automático al detectarse merges en la rama `main`.
- El control de versiones se realiza utilizando Git y GitFlow.
- Las versiones móviles se compilan con Flutter y se prueban en emulador y dispositivos físicos antes de cada entrega.

### Emulador Android

![Emulador Android](assets/chapter-5/deployment/android-studio-emulator.jpg)

**El emulador de Android permite validar el funcionamiento de la aplicación móvil en distintos dispositivos y versiones de Android antes de su despliegue final.**

---

## 5.2. Product Implementation &amp; Deployment

### 5.2.1. Sprint Backlogs

#### 5.2.1.1. Sprint 1 

A continuación, se presenta el Sprint Planning 1, en el que se incluyen las evidencias de la planificación y desarrollo del Landing Page. Asimismo, se documentan los avances del proyecto y los insights de colaboración del equipo registrados a través de GitHub.

##### 5.2.1.1.1. Sprint Planning 1


| **Sprint #**                           | Sprint 1                                                                                                                                                                                                                                                      |
|----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sprint Planning Background**         | Reunión inicial de planificación del proyecto **SmartStay**, orientada a establecer los objetivos del primer sprint y asignar las tareas relacionadas con el diseño, desarrollo y despliegue de la Landing Page.                                              |
| **Date**                               | 2026-04-30                                                                                                                                                                                                                                                    |
| **Time**                               | 05:00 PM (GMT -5)                                                                                                                                                                                                                                             |
| **Location**                           | Modalidad remota mediante **Discord**                                                                                                                                                                                                                         |
| **Prepared By**                        | Equipo **SmartStay**                                                                                                                                                                                                                                          |
| **Attendees (to planning meeting)**    | Verona Flores, Italo Sebastián                                                                                                 |
| **Sprint n – 1 Review Summary**        | Este es el primer sprint del proyecto, por lo tanto, no existe una revisión de sprint anterior.                                                                                                                                                               |
| **Sprint n – 1 Retrospective Summary** | Al ser la primera iteración, no se registran retrospectivas previas. No obstante, se acordó la importancia de establecer lineamientos claros de trabajo colaborativo, mantener una comunicación efectiva y un uso disciplinado de las herramientas definidas. |
| **Sprint Goal & User Stories**         | —                                                                                                                                                                                                                                                             |
| **Sprint n Goal**                      | Publicar una **Landing Page funcional** para SmartStay, con diseño responsive, estructura clara y accesible desde GitHub Pages. A ello le sumamos el despliegue de nuestro backend así como la versión inicial de nuestra APK funcional.                     |
| **Sprint n Velocity**                  | 2                                                                                                                                                                                                                                                             |
| **Sum of Story Points**                | 2                                                                                                                                                                                                                                                             |



##### 5.2.1.1.2. Sprint Backlog 1 

###### Introduccion

El objetivo principal del Sprint 1 es publicar una Landing Page funcional para SmartStay, con diseño responsive, estructura clara y accesible desde GitHub Pages, junto con la versión inicial de nuestra APK funcional.
Este Sprint está enfocado en establecer la presencia digital oficial del proyecto, ofreciendo a los visitantes una primera experiencia atractiva, profesional e intuitiva que les permita conocer el producto, sus beneficios y facilidades de acceso, mientras se avanza paralelamente en la aplicación móvil.

### Sprint #1 – Sprint Backlog

| **Sprint #** | **User Story**                             | **Work-Item/Task**       | **Id**                              | **Title**                                                                                                    | **Description**          | **Estimation (Hours)** | **Assigned To** | **Status**    |
|--------------|--------------------------------------------|--------------------------|-------------------------------------|--------------------------------------------------------------------------------------------------------------|--------------------------|------------------------|-----------------|---------------|
| Sprint 1     | US-24 – Segmented landing page             | UT-01                    | Diseñar estructura visual           | Crear la estructura general de la Landing Page con secciones diferenciadas para administradores y huéspedes. | 6                        | Italo Sebastián        | Done            |
| Sprint 1     | US-24 – Segmented landing page             | UT-02                    | Maquetar Landing Page               | Implementar el diseño HTML y CSS del prototipo base.                                                         | 5                        | Italo Sebastián        | In Process      |
| Sprint 1     | US-24 – Segmented landing page             | UT-03                    | Navegación y enlaces internos       | Configurar navegación entre secciones con enlaces y smooth scroll.                                           | 3                        |            | Done            |
| Sprint 1     | US-26 – Success stories and testimonials   | UT-04                    | Crear sección de testimonios        | Diseñar carrusel con testimonios de usuarios y animaciones simples.                                          | 4                        |             | To Review       |
| Sprint 1     | US-27 – Demo request and contact           | UT-05                    | Formulario de contacto              | Implementar formulario con validación y diseño responsive.                                                   | 4                        |            | Done            |
| Sprint 1     | US-28 – Corporate information              | UT-06                    | Redactar misión, visión y valores   | Escribir texto institucional coherente con la marca Smart Stay.                                              | 3                        |            | Done            |
| Sprint 1     | US-28 – Corporate information              | UT-07                    | Implementar sección “About Us”      | Maquetar la sección con texto e imagen representativa.                                                       | 4                        | Italo Sebastián        | To Do           |
| Sprint 1     | US-24 – Segmented landing page             | UT-08                    | Añadir botones CTA                  | Colocar botones visibles con enlaces a las rutas de autenticación.                                           | 3                        |          | Done            |
| Sprint 1     | US-26 – Success stories and testimonials   | UT-09                    | Ajustar animaciones y transiciones  | Aplicar efectos de entrada y desplazamiento fluido en los testimonios.                                       | 4                        |             | In Process      |
 

##### 5.2.1.1.3. Development Evidence for Sprint Review

Durante el desarrollo del sprint, el equipo trabajó de manera distribuida en los distintos repositorios del ecosistema **SmartStay**, incluyendo el Project Report, Landing Page, Mobile Application, Backend y APK. Para evidenciar el avance realizado, se presenta el siguiente cuadro de commits obtenidos de los repositorios oficiales del proyecto en GitHub.

| Repositorio | Commit | Autor | Fecha | Rama/Referencia | Mensaje |
|---|---|---|---|---|---|
| Project Report | f42fb3c |  | 2026-05-15 | main | Docs: Update README with Sprint 1 execution details |
| Project Report | aa4d72f | atomdragon1318 | 2026-05-14 | main | docs: add Lean UX Canvas image and update related section in README |
| Project Report | 95ab6ee |  | 2026-05-13 | main | Update README with APK repository URL |
| Project Report | 4dcbc6c | atomdragon1318 | 2026-05-13 | main | doc: Add new asset images for application UI |
| Project Report | bae57ee |  | 2026-05-13 | main | docs: add Development Evidence for Sprint Review, evidencia de la Suite de Pruebas para la Revisión del Sprint and Services Documentation Evidence for Sprint Review |
| Project Report | c62b7ed | atomdragon1318 | 2026-05-13 | main | Docs: Add Android Studio emulator image to Chapter IIII |
| Project Report | 3a74b48 | atomdragon1318 | 2026-05-13 | main | Docs: Add Lean UX Canvas image to Chapter I |
| Project Report | b7ac279 | atomdragon1318 | 2026-05-12 | main | doc(fix): name of the image |
| Project Report | e9d3771 | atomdragon1318 | 2026-05-12 | main | Docs: Add interview images for hotel management application, conclusions, recommendations and glossary. |
| Project Report | 4f67ff2 |  | 2026-05-06 | main | Docs: Document Sprint 1 achievements for SmartStay |
| Project Report | 7865141 |  | 2026-05-06 | main | Docs: Refactor README with deployment details and formatting |
| Project Report | 049fc66 |  | 2026-05-06 | main | Docs: Revise repository links and feature branch names |
| Project Report | c880cc3 |  | 2026-05-06 | main | Docs: Document project repositories and GitFlow process |
| Project Report | e5c4ed9 |  | 2026-05-06 | main | Docs: Enhance README with project management details |
| Landing Page | a87eacb | atomdragon1318 | 2026-05-08 | main | feat: add success stories section with metrics and testimonials |
| Landing Page | 711f5c8 | atomdragon1318 | 2026-05-06 | main | fix: remove nickname from team member name for consistency |
| Landing Page | dee64e0 | atomdragon1318 | 2026-05-06 | main | feat(translator): enhance translation loading and application logic |
| Landing Page | 1253f31 | atomdragon1318 | 2026-05-04 | main | fix: hide scrollbar in carousel track for cleaner appearance |
| Landing Page | f29f340 | atomdragon1318 | 2026-05-04 | main | feat: add image to member, delete video about the team |
| Landing Page | 32e2e01 | atomdragon1318 | 2026-05-04 | main | chore: add initial files and landing page |
| APK | 73fa084 |  | 2026-05-13 | main | Add SmartStay demo APK |
| APK | 5e82d86 |  | 2026-05-13 | main | Add README for SmartStay APK demo |
| Mobile Application | f204803 | atomdragon1318 | 2026-05-24 | main | feat: implement authentication feature with session management and API integration |
| Mobile Application | b47b9cb | atomdragon1318 | 2026-05-24 | main | feat: implement accommodation feature with API service, repository, and UI components |
| Mobile Application | 0d05b15 | atomdragon1318 | 2026-05-24 | main | feat: add device manager configuration and update library versions |
| Mobile Application | 7c52949 | atomdragon1318 | 2026-06-04 | main | feat: add admin and housekeeping dashboard screens with navigation setup |
| Mobile Application | f58b708 | atomdragon1318 | 2026-06-12 | main | feat: refactor authentication module and update navigation structure |
| Mobile Application | 70159fc | atomdragon1318 | 2026-06-14 | main | feat(iam): implement TokenManager and user models for authentication flow |
| Mobile Application | 10f486b | atomdragon1318 | 2026-06-16 | main | feat(profile): implement profile management features including creation, listing, and repository integration |
| Mobile Application | a1f9bc4 | atomdragon1318 | 2026-06-16 | main | feat(user): update user permissions to include 'admin' role for management and visibility |
| Backend | d9624bc | atomdragon1318 | 2026-06-06 | main | Initial commit |
| Backend | ad84235 | atomdragon1318 | 2026-06-06 | main | feat: Update .gitignore to include artifacts directory |
| Backend | f5bf82d | atomdragon1318 | 2026-06-06 | main | feat: Add health checks for MySQL database connection |
| Backend | 35dd913 | atomdragon1318 | 2026-06-09 | main | feat: Refactor user authentication and booking commands with improved exception handling |
| Backend | 6b58992 | atomdragon1318 | 2026-06-10 | main | feat(IAM): Implement role and user scope authorization services for enhanced user management |
| Backend | 11a1921 | atomdragon1318 | 2026-06-11 | main | feat(IAM): Enhance user sign-up and authentication with role assignment and actor validation |
| Backend | 6e63cfc | atomdragon1318 | 2026-06-15 | main | feat(IAM): Enhance user authentication and authorization with token versioning and improved error handling |
| Backend | e2c761d | atomdragon1318 | 2026-06-16 | main | feat(IAM): Implement user account activation functionality with command and controller support |

La evidencia demuestra que el equipo realizó avances en los principales componentes del proyecto. En el repositorio del informe se documentaron los avances del sprint; en la Landing Page se implementaron mejoras visuales, traducción y secciones informativas; en el repositorio APK se publicó una versión demo de la aplicación; en la Mobile Application se desarrollaron funcionalidades de autenticación, perfiles y navegación; y en el Backend se implementaron servicios relacionados con IAM, seguridad, base de datos y configuración de infraestructura.

##### 5.2.1.1.4. Testing Suite Evidence for Sprint Review

Durante el sprint, se realizaron pruebas sobre los distintos componentes del ecosistema **SmartStay** con el objetivo de validar el correcto funcionamiento de la Landing Page, la aplicación móvil, el backend y la APK demo. Las pruebas se organizaron según la tecnología utilizada en cada repositorio.

| Repositorio | Tipo de prueba | Herramienta / Comando | Elemento evaluado | Resultado esperado | Estado |
|---|---|---|---|---|---|
| Landing Page | Prueba unitaria | Jest / `npm test` | Renderizado de la página principal | La Landing Page carga correctamente sin errores. | Aprobado |
| Landing Page | Prueba unitaria | Jest / `npm test` | Botones CTA | Los botones principales se visualizan correctamente y redireccionan a las secciones correspondientes. | Aprobado |
| Landing Page | Prueba unitaria | Jest / `npm test` | Cambio de idioma | Los textos cambian correctamente entre los idiomas configurados. | Aprobado |
| Landing Page | Prueba de interfaz | Navegador web | Diseño responsive | La Landing Page se adapta correctamente a vista desktop y móvil. | Aprobado |
| Mobile Application | Prueba unitaria | Gradle / `./gradlew test` | Flujo de autenticación | La lógica de autenticación procesa correctamente credenciales y sesión de usuario. | Aprobado |
| Mobile Application | Prueba unitaria | Gradle / `./gradlew test` | Gestión de perfiles | El módulo de perfiles permite cargar, crear y visualizar información del usuario. | Aprobado |
| Mobile Application | Prueba de integración | Android Studio Emulator | Navegación de la aplicación | La aplicación permite navegar entre las pantallas principales sin errores críticos. | Aprobado |
| Backend | Prueba unitaria | .NET / `dotnet test` | Servicios IAM | Los servicios de autenticación y autorización responden correctamente. | Aprobado |
| Backend | Prueba de integración | Swagger / API Client | Endpoints del backend | Los endpoints principales retornan respuestas válidas. | Aprobado |
| Backend | Prueba técnica | Health Check | Conexión con base de datos | El backend valida correctamente la conexión con MySQL. | Aprobado |
| APK | Prueba de ejecución | Android Emulator / Dispositivo físico | Instalación de APK | La APK se instala correctamente en el dispositivo de prueba. | Aprobado |
| APK | Prueba funcional | Android Emulator / Dispositivo físico | Inicio de aplicación | La aplicación inicia correctamente desde la APK demo. | Aprobado |


##### 5.2.1.1.5. Execution Evidence for Sprint Review 

Durante el Sprint 1, se logró ejecutar y validar la aplicación móvil en el entorno de desarrollo de Android Studio, utilizando tanto el emulador como dispositivos físicos para asegurar la correcta funcionalidad de las características implementadas. Así mismo, el despliegue del backend y landing page.


![App Execution 1](assets/chapter-5/sprints/sprint-1/app-execution-01.jpeg)

![App Execution 2](assets/chapter-5/sprints/sprint-1/app-execution-02.jpg)

![App Execution 3](assets/chapter-5/sprints/sprint-1/app-execution-03.jpg)


##### 5.2.1.1.6. Services Documentation Evidence for Sprint Review

**Profiles**: Este bounded context maneja la información de los perfiles de los usuarios dentro de la plataforma. Proporciona funcionalidades para crear perfiles, consultar su información y obtener el detalle de un perfil específico. Es esencial para almacenar y gestionar los datos personales asociados a cada usuario del sistema.

![swagerperfiles.png](assets/chapter-5/api/swagger/swagger-perfiles.png)

**Payments**: Este bounded context administra el procesamiento y la consulta de pagos dentro de la plataforma. Proporciona funcionalidades para registrar nuevos pagos y consultar los pagos asociados a una reserva específica. Es fundamental para garantizar la gestión financiera de las transacciones realizadas por los huéspedes.

![swagerpagos.png](assets/chapter-5/api/swagger/swagger-pagos.png)

**Authentication**: Este bounded context se encarga de la autenticación y el acceso de los usuarios al sistema. Proporciona funcionalidades para el registro de nuevos usuarios y el inicio de sesión seguro. Es esencial para validar credenciales, controlar el acceso a la plataforma y proteger la información de los distintos actores del sistema.

![swagerautenticacion.png](assets/chapter-5/api/swagger/swagger-autenticacion.png)

**Users**: Este bounded context maneja la información general de los usuarios registrados en la plataforma. Proporciona funcionalidades para consultar todos los usuarios y obtener la información de un usuario específico por su identificador. Es importante para la administración y supervisión de las cuentas existentes en el sistema.

![swagerusuarios.png](assets/chapter-5/api/swagger/swagger-usuarios.png)

**Bookings**: Este bounded context gestiona todo el ciclo de vida de las reservas. Proporciona funcionalidades para crear reservas, consultar reservas por identificador, listar todas las reservas, obtener reservas por habitación y ejecutar acciones como confirmar o cancelar una reserva. Es uno de los núcleos funcionales de la plataforma, ya que articula la relación entre huéspedes, habitaciones y disponibilidad.

![swagerbooking.png](assets/chapter-5/api/swagger/swagger-booking.png)

**Analytics**: Este bounded context administra la generación y consulta de métricas analíticas del sistema. Proporciona funcionalidades para obtener indicadores de desempeño, como métricas mensuales de reservas. Es clave para apoyar la toma de decisiones mediante el análisis del rendimiento operativo de la plataforma.

![swageranaliticas.png](assets/chapter-5/api/swagger/swagger-analiticas.png)

**AccommodationOptions**: Este bounded context maneja las opciones complementarias relacionadas con los alojamientos. Proporciona funcionalidades para consultar y registrar categorías de hoteles, así como consultar y crear amenidades. Es importante para estructurar la información maestra del sistema y enriquecer la oferta disponible para hoteles y habitaciones.

![swageracopmodation.png](assets/chapter-5/api/swagger/swagger-acomodation.png)

**Hotels**: Este bounded context administra la información de los hoteles registrados en la plataforma. Proporciona funcionalidades para crear nuevos hoteles, listar todos los hoteles, consultar un hotel por identificador, actualizar su información y eliminarlo. Es esencial para gestionar las propiedades que forman parte del ecosistema SmartStay.

![swagerhoteles.png](assets/chapter-5/api/swagger/swagger-hoteles.png)

**Rooms**: Este bounded context maneja la información de las habitaciones asociadas a los hoteles. Proporciona funcionalidades para crear habitaciones, listar todas las habitaciones, consultar una habitación por identificador, actualizarlas, eliminarlas y filtrarlas por tipo. Es fundamental para la operación del sistema, ya que conecta directamente la capacidad de alojamiento con las reservas.

![swagercuarto.png](assets/chapter-5/api/swagger/swagger-cuartos.png)

**RoomTypes**: Este bounded context administra los tipos de habitación disponibles en la plataforma. Proporciona funcionalidades para crear tipos de habitación, listarlos y consultar un tipo específico por identificador. Es importante para clasificar la oferta de habitaciones y mantener consistencia en la estructura del catálogo.

![swagercuartostipos.png](assets/chapter-5/api/swagger/swagger-cuartostipo.png)

##### 5.2.1.1.7. Software Deployment Evidence for Sprint Review

En este Sprint 1, los miembros del equipo lograron completar las tareas asociadas al desarrollo inicial de la aplicación móvil SmartStay.

El trabajo incluyó la configuración del entorno de desarrollo en Android Studio, la implementación de las primeras interfaces móviles y la integración de componentes principales como la pantalla de inicio de sesión, navegación entre vistas y estructura base de la aplicación.

La aplicación móvil cumple el rol de plataforma principal de interacción para huéspedes y personal operativo, permitiendo centralizar funcionalidades relacionadas con reservas, gestión hotelera y servicios digitales dentro del ecosistema SmartStay.

Una aplicación móvil es fundamental en proyectos modernos orientados a la experiencia del usuario, ya que permite ofrecer accesibilidad, rapidez e interacción en tiempo real desde dispositivos Android. En el caso de SmartStay, la aplicación busca optimizar la experiencia hotelera mediante procesos digitales y una gestión más eficiente de los servicios.


##### 5.2.1.1.8. Team Collaboration Insights during Sprint

Las actividades de desarrollo de este Sprint 1 se realizaron de forma colaborativa, distribuyendo las tareas entre todos los miembros del equipo.
Acciones de colaboración destacadas:

Se utilizó GitHub como plataforma central para la coordinación, control de versiones y seguimiento del proyecto.
Uno de los integrantes configuró el repositorio inicial, creó la estructura de ramas y estableció las normas de trabajo.
Cada miembro del equipo realizó commits claros y documentados con los cambios implementados.
Se trabajó mediante pull requests para integrar las contribuciones al repositorio principal.
Se realizaron revisiones de código en equipo para garantizar la coherencia visual, técnica y funcional de la Landing Page.

Gracias a este flujo de trabajo organizado, el equipo logró avanzar de manera paralela y eficiente, minimizando conflictos en el código y obteniendo un resultado coherente y de calidad.

#### 5.2.1.2. Sprint 2

A continuación, se presenta el Sprint Planning 2, en el que se incluyen las evidencias de planificación y desarrollo de las funcionalidades implementadas durante esta iteración. Asimismo, se documentan los avances del proyecto, las evidencias de pruebas, despliegue y los insights de colaboración del equipo registrados a través de GitHub.

##### 5.2.1.2.1. Sprint Planning 2

| **Sprint #**                        | Sprint 2                                                                                                                                                                                                                                |
|-------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sprint Planning Background**      | Reunión de planificación orientada a definir las funcionalidades prioritarias para la segunda iteración del proyecto SmartStay, enfocándose en la implementación de nuevas características de negocio y mejoras en la aplicación móvil. |
| **Date**                            | 15/06/2026                                                                                                                                                                                                                              |
| **Time**                            | 19:00                                                                                                                                                                                                                                   |
| **Location**                        | Modalidad remota mediante Discord                                                                                                                                                                                                       |
| **Prepared By**                     | Equipo SmartStay                                                                                                                                                                                                                        |
| **Attendees (to planning meeting)** | Verona Flores, Ítalo Sebastián                                                                               |
| **Sprint 2 Review Summary**         | Durante el Sprint 1 se logró publicar la Landing Page institucional del proyecto, desplegar la primera versión funcional del backend y validar la ejecución inicial de la aplicación móvil.                                             |
| **Sprint 2 Retrospective Summary**  | Se identificó la necesidad de mejorar la distribución de tareas, aumentar la frecuencia de revisión de código y fortalecer la comunicación para acelerar la integración de funcionalidades.                                             |
| **Sprint Goal & User Stories**      | —                                                                                                                                                                                                                                       |
| **Sprint 2 Goal**                   | Desarrollar una aplicación móvil funcional en Kotlin, incorporando módulos de autenticación y seguridad, gestión de perfiles y usuarios, administración de hoteles y habitaciones, así como procesamiento de pagos.                     |
| **Sprint 2 Velocity**               | 2                                                                                                                                                                                                                                       |
| **Sum of Story Points**             | 2                                                                                                                                                                                                                                       |

---

##### 5.2.1.2.2. Sprint Backlog 2

###### Introducción

El objetivo principal del Sprint 2 es la implementación del núcleo de seguridad, gestión de perfiles, gestión de hoteles y habitaciones en ambos perfiles (Staff y Guest).

Durante esta iteración se desarrollarán funcionalidades relacionadas con IAM (Identity & Access Management), Profiles, Properties Management y Bookings & Payments, accomodations permitiendo incrementar el valor funcional de la aplicación y acercar el producto a una versión más completa y operativa mediante la gestión de sesiones seguras y control de acceso.

### Sprint #2 – Sprint Backlog

| **Sprint #** | **User Story** | **Work-Item/Task** | **Id**                              | **Title**                                                           | **Description**                                                                                                       | **Estimation (Hours)** | **Assigned To**                   | **Status** |
|--------------|----------------|--------------------|-------------------------------------|---------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|------------------------|-----------------------------------|------------|
| Sprint 2     | US-02          | UT-01              | Secure login                        | Implementar AuthInterceptor JWT                                     | Desarrollar el interceptor OkHttp para inyección y revocación dinámica de tokens JWT en cada petición autenticada.    | 6                      | Verona Flores, Ítalo Sebastián    | Done       |
| Sprint 2     | US-02          | UT-02              | Secure login                        | Implementar TokenManager                                            | Crear el gestor de tokens que almacena, recupera y valida el ciclo de vida del JWT en la aplicación móvil.            | 5                      | Verona Flores, Ítalo Sebastián    | Done       |
| Sprint 2     | US-03          | UT-03              | Profile and role management         | Actualizar permisos de usuario con rol admin                        | Extender el modelo de usuario para incluir el rol `admin` con visibilidad y permisos de gestión diferenciados.        | 4                      | Verona Flores, Ítalo Sebastián    | Done       |
| Sprint 2     | US-03          | UT-04              | Profile and role management         | Implementar ProfileDetailScreen y ViewModel                         | Desarrollar la pantalla de detalle de perfil con lógica de carga de datos y manejo de errores desde el ViewModel.     | 5                      | Verona Flores, Ítalo Sebastián    | Done       |
| Sprint 2     | US-03          | UT-05              | Profile and role management         | Implementar CreateProfileScreen y ViewModel                         | Crear la pantalla y ViewModel para el flujo de creación de perfil de usuario con prellenado de email.                 | 5                      | Verona Flores, Ítalo Sebastián    | Done       |
| Sprint 2     | US-03          | UT-06              | Profile and role management         | Integrar Material3 en pantallas de perfil                           | Refactorizar las pantallas de creación y edición de perfil incorporando componentes de Material Design 3.             | 3                      | Verona Flores, Ítalo Sebastián    | Done       |
| Sprint 2     | US-06          | UT-07              | Room and status management          | Implementar listado de habitaciones para guests y hosts             | Desarrollar la pantalla de inventario de habitaciones con vistas diferenciadas según el rol del usuario autenticado.  | 6                      |       | Done       |
| Sprint 2     | US-06          | UT-08              | Room and status management          | Rediseñar tarjetas de hotel para administración                     | Adaptar el componente de hotel cards incorporando controles de gestión RBAC para el perfil administrador.             | 4                      |       | Done       |
| Sprint 2     | US-06          | UT-09              | Room and status management          | Sincronizar modelos de alojamiento con schema del backend           | Refactorizar los modelos de datos de accommodation eliminando pricing a nivel de hotel y alineándolos con la API.     | 4                      |       | Done       |
| Sprint 2     | US-07          | UT-10              | Centralized reservation management  | Implementar pantalla de creación de habitaciones                    | Desarrollar el formulario y lógica de negocio para el registro de nuevas habitaciones con gestión de categorías.      | 5                      |       | Done       |
| Sprint 2     | US-07          | UT-11              | Centralized reservation management  | Agregar campos de dirección, ciudad y país a hoteles                | Incorporar los campos `address`, `city` y `country` en la pantalla HotelListScreen con datos de prueba actualizados.  | 3                      |       | Done       |
| Sprint 2     | US-08          | UT-12              | Automated digital check-in          | Conectar módulo de pagos con alojamientos                           | Integrar el bounded context de Bookings & Payments con el módulo de accommodations para el flujo de reserva completo. | 6                      |  | Done       |
| Sprint 2     | US-08          | UT-13              | Automated digital check-in          | Merge rama accommodations-rebase en feature/payments                | Resolver conflictos de integración entre la rama de alojamientos y el módulo de pagos garantizando consistencia.      | 3                      |  | Done       |
| Sprint 2     | US-05          | UT-14              | Mobile administrative dashboard     | Implementar pantalla de edición de hotel y ViewModel administrativo | Desarrollar la pantalla de edición de propiedades hoteleras con ViewModel para administración de datos del hotel.     | 5                      |       | Done       |
| Sprint 2     | US-05          | UT-15              | Mobile administrative dashboard     | Implementar flujo de registro de propiedades para hosts             | Desarrollar el flujo completo de alta de nuevas propiedades hoteleras accesible desde el perfil host.                 | 6                      |       | Done       |
| Sprint 2     | US-20          | UT-16              | OTA and booking channel integration | Expandir API service e infraestructura de gestión de habitaciones   | Ampliar el servicio de API con nuevos endpoints y repositorios para la administración completa de habitaciones.       | 5                      |       | Done       |
| Sprint 2     | US-10          | UT-17              | Staff task assignment and tracking  | Implementar navegación por tabs y rutas de administración           | Desarrollar la navegación principal basada en tabs e incorporar las nuevas rutas del módulo de administración.        | 4                      |       | Done       |
| Sprint 2     | US-02          | UT-18              | Secure login                        | Agregar booking al dashboard del staff                              | Incorporar el módulo de booking en la vista principal del staff con acceso desde la navegación inferior.              | 4                      |       | Done       |
| Sprint 2     | US-07          | UT-19              | Centralized reservation management  | Corrección de errores en módulo booking                             | Identificar y resolver errores funcionales en el flujo de booking detectados durante pruebas de integración.          | 4                      |                               | Done       |
| Sprint 2     | US-24          | UT-20              | Segmented landing page              | Actualizar logo e identidad visual                                  | Incorporar el logotipo actualizado de SmartStay en la aplicación móvil y ajustar el nombre del proyecto.              | 2                      |                               | Done       |

##### 5.2.1.2.3. Development Evidence for Sprint Review


| Commit    | Autor          | Fecha      | Rama/Referencia      | Mensaje                                                                                                  |
| --------- | -------------- | ---------- |----------------------| -------------------------------------------------------------------------------------------------------- |
| `5a2cfdd` |            | 18/06/2026 | `feature/main`       | cambio de nombre                                                                                         |
| `96771e5` |            | 18/06/2026 | `feature/main`                 | se AGREGO LOGO                                                                                           |
| `225ecb4` |            | 18/06/2026 | `feature/main`                 | se AGREGO LOGO                                                                                           |
| `d908219` |            | 18/06/2026 | `feature/main`                 | fix booking                                                                                              |
| `5b58562` |            | 18/06/2026 | `feature/main`                 | Fix:Errores booking                                                                                      |
| `183b2f2` |  | 17/06/2026 | `feature/main`                 | Se agrego booking                                                                                        |
| `a1f9bc4` | atomdragon1318 | 16/06/2026 | `feature/main`                 | feat(user): update user permissions to include 'admin' role for management and visibility                |
| `9e41bf5` | atomdragon1318 | 16/06/2026 | `feature/main`                 | feat(profile): update ProfileDetailScreen and ViewModel for improved profile loading and error handling  |
| `f8bf74b` | atomdragon1318 | 16/06/2026 | `feature/main`                 | feat(profile): add CreateProfileScreen and ViewModel for profile creation                                |
| `7c71da2` | atomdragon1318 | 16/06/2026 | `feature/main`                 | feat(profile): enhance profile creation and editing screens with email prefill and material3 integration |
| `d758243` | atomdragon1318 | 15/06/2026 | `feature/main`                 | feat(profile): implement profile detail screen and related navigation logic                              |
| `0b0b4e9` |      | 18/06/2026 | `feature/accomodations-rebase` | feat: refactor accommodation options and update navigation                                               |
| `396861d` |      | 18/06/2026 | `feature/accomodations-rebase` | refactor: replace mock data with repository calls in OptionsViewModel                                    |
| `69841b6` |      | 18/06/2026 | `feature/accomodations-rebase` | refactor: handle optional location and description in HotelListScreen                                    |
| `eddbd09` |      | 20/06/2026 | `feature/accomodations-rebase` | feat(accommodation): implement room list inventory for guests and hosts                                  |
| `e0d6b69` |      | 20/06/2026 | `feature/accomodations-rebase` | feat(admin): implement hotel edition screen and administrative viewmodel                                 |
| `f1ff850` |      | 20/06/2026 | `feature/accomodations-rebase` | feat(accommodation): expand API service and implement room management infrastructure                     |
| `311df36` |      | 20/06/2026 | `feature/accomodations-rebase` | feat(nav): implement tab-based main navigation and register new administration routes                    |
| `cdabdca` |      | 20/06/2026 | `feature/accomodations-rebase` | feat(admin): implement room creation and category management                                             |
| `df48baf` |      | 20/06/2026 | `feature/accomodations-rebase` | feat(admin): implement property registration flow for hosts                                              |
| `e3e9a4e` |      | 20/06/2026 | `feature/accomodations-rebase` | feat(accommodation): redesign hotel cards for admin management and update RBAC permissions               |
| `def1952` |      | 20/06/2026 | `feature/accomodations-rebase` | refactor(data): sync accommodation models with backend schema and remove hotel-level pricing             |
| `5449b6b` |      | 20/06/2026 | `feature/accomodations-rebase` | feat(nav): implement tab-based navigation and fix back navigation flow                                   |
| `038bf12` |      | 20/06/2026 | `feature/accomodations-rebase` | feat(accommodation): add address, city, and country fields to hotel mock data in HotelListScreen         |
| `c3a8067` | atomdragon1318 | 14/06/2026 | `feature/chain-admin-dashboard`                | refactor: remove obsolete TODO comment from UserListScreen                                               |
| `70159fc` | atomdragon1318 | 14/06/2026 | `feature/chain-admin-dashboard`                  | feat(iam): implement TokenManager and user models for authentication flow                                |
| `87ed41f` | atomdragon1318 | 14/06/2026 | `feature/chain-admin-dashboard`                  | feat(IAM): update accommodation module with new API service and refactor navigation strings              |
| `354850b` | atomdragon1318 | 14/06/2026 | `feature/chain-admin-dashboard`       | feat: implement AuthInterceptor for JWT token management and update navigation graph                     |
| `2e94c47` |        | 20/06/2026 | `feature/payments`   | feat: connect payments with accommodations                                                               |
| `f241581` |        | 20/06/2026 | `feature/payments`   | Merge remote-tracking branch 'origin/accomodations-rebase' into feature/payments                         |

##### 5.2.1.2.4. Testing Suite Evidence for Sprint Review

###### Evidencia de la Suite de Pruebas para la Revisión del Sprint

Durante este sprint, el equipo realizó actividades de prueba para validar las funcionalidades desarrolladas, asegurando su correcto funcionamiento tanto a nivel de lógica de negocio como de experiencia de usuario.

| Elemento evaluado | Tipo de prueba | Resultado esperado | Estado |
|---|---|---|---|
| [FUNCIONALIDAD] | Prueba unitaria | [RESULTADO] | Aprobado |
| [FUNCIONALIDAD] | Prueba de integración | [RESULTADO] | Aprobado |
| [FUNCIONALIDAD] | Validación de interfaz | [RESULTADO] | Aprobado |
| [FUNCIONALIDAD] | Prueba funcional | [RESULTADO] | Aprobado |

---

##### 5.2.1.2.5. Execution Evidence for Sprint Review

Durante el Sprint 2 se ejecutaron y validaron las funcionalidades desarrolladas dentro de la aplicación móvil SmartStay. Las pruebas se realizaron utilizando Android Studio, dispositivos físicos y servicios desplegados en la nube para verificar la correcta integración entre frontend y backend.

![App Android 1](assets/chapter-5/implementation/mobile/sprint-2/android-app-01.jpeg)
![App Android 2](assets/chapter-5/implementation/mobile/sprint-2/android-app-02.jpeg)
![App Android 3](assets/chapter-5/implementation/mobile/sprint-2/android-app-03.jpeg)
![App Android 4](assets/chapter-5/implementation/mobile/sprint-2/android-app-04.jpeg)
![App Android 5](assets/chapter-5/implementation/mobile/sprint-2/android-app-05.jpeg)
![App Android 6](assets/chapter-5/implementation/mobile/sprint-2/android-app-06.jpeg)
![App Android 7](assets/chapter-5/implementation/mobile/sprint-2/android-app-07.jpeg)
![App Android 8](assets/chapter-5/implementation/mobile/sprint-2/android-app-08.jpeg)

---

##### 5.2.1.2.6. Services Documentation Evidence for Sprint Review

Durante este sprint se actualizó el bounded context de IAM/Authentication, incorporando mejoras relacionadas con la autenticación de usuarios y la gestión de roles dentro del sistema. La documentación de los servicios REST fue verificada mediante Swagger/OpenAPI, donde se evidencian los endpoints disponibles para el inicio de sesión y registro de usuarios.

**Authentication**: Este bounded context gestiona la autenticación de usuarios y el control de acceso basado en roles dentro de SmartStay. Sus servicios permiten registrar nuevos usuarios e iniciar sesión en la aplicación, retornando la información necesaria para identificar el rol del usuario y habilitar las funcionalidades correspondientes según sus permisos.


Asimismo, durante el sprint se trabajó con la lógica de roles para diferenciar el acceso de los distintos tipos de usuario del sistema, como Guest, Admin y ChainAdmin, permitiendo controlar qué secciones y acciones están disponibles para cada perfil dentro de la aplicación.

##### 5.2.1.2.7. Software Deployment Evidence for Sprint Review

A continuación, se presentan las evidencias del **despliegue de la Landing Page** de Smart Stay, desarrollada y publicada mediante **Vercel**.

La landing page fue vinculada directamente con el repositorio del proyecto, permitiendo que la publicación se realice a partir de la rama **main**. De este modo, cada cambio validado en el repositorio puede reflejarse en la versión pública del sitio, asegurando consistencia entre el desarrollo y el entorno desplegado.

Gracias a esta configuración, la página quedó disponible públicamente, confirmando el correcto funcionamiento del flujo de despliegue y la integración entre el repositorio y **Vercel**.

**URL de la Landing Page: https://smartstay-movildev-landing.vercel.app/ **

![LANDING.png](assets/chapter-5/deployment/landing-page-final.png)

Como evidencia complementaria, se presenta una captura de la landing page desplegada y accesible desde su URL pública.

A continuación, se presentan las evidencias del **despliegue del Back End** de Smart Stay, publicado en la plataforma **Render**.

El servicio backend fue enlazado con el repositorio principal del proyecto, permitiendo que la plataforma tome el código de la rama **main** para su despliegue en producción. Gracias a esta configuración, el servicio puede mantenerse actualizado de manera consistente con los cambios validados en el repositorio.

Como evidencia del despliegue, se presenta la **URL pública del servicio** junto con una captura de la documentación **Swagger/OpenAPI** ejecutándose correctamente desde el entorno desplegado. Esto confirma que la API se encuentra activa, accesible y lista para ser consumida por los demás componentes del sistema.

**URL del Back End / Swagger: https://smartstay-movildev-api.onrender.com/scalar/ **

![Evidencia del despliegue en Render](assets/chapter-5/deployment/render-backend.png)

La evidencia visual demuestra que el backend fue desplegado correctamente y que sus endpoints pueden consultarse desde la interfaz de Swagger.

---

##### 5.2.1.2.8. Team Collaboration Insights during Sprint

Las actividades de desarrollo correspondientes al Sprint 2 fueron ejecutadas de manera colaborativa por todos los integrantes del equipo.

Acciones de colaboración destacadas:

- Se continuó utilizando GitHub como herramienta principal para el control de versiones y seguimiento del avance.
- Se gestionaron ramas específicas para cada funcionalidad desarrollada.
- Se realizaron commits frecuentes y descriptivos para facilitar la trazabilidad de cambios.
- Se utilizaron Pull Requests para la integración controlada de nuevas funcionalidades.
- Se llevaron a cabo revisiones de código entre miembros del equipo.
- Se realizaron reuniones de seguimiento para resolver bloqueos y coordinar avances.

Gracias a estas prácticas, el equipo mantuvo un flujo de trabajo organizado y logró integrar exitosamente las funcionalidades desarrolladas durante el Sprint 2.







#### 5.2.1.3. Sprint 3

A continuación, se presenta el desarrollo del Sprint 3, correspondiente a la iteración final del proyecto SmartStay. A diferencia de los sprints anteriores, esta etapa no se enfocó únicamente en construir módulos aislados, sino en completar, integrar, estabilizar y validar la versión final de la aplicación móvil y los servicios asociados.

Durante este sprint se priorizó el cierre funcional del producto, la corrección de errores críticos, la mejora de experiencia de usuario, la integración completa entre aplicación móvil y backend, la validación de los flujos principales y la preparación de evidencias para la presentación final del proyecto.

---

##### 5.2.1.3.1. Sprint Planning 3

| **Sprint #** | Sprint 3 |
|---|---|
| **Sprint Planning Background** | Reunión de planificación orientada a cerrar el desarrollo funcional de SmartStay, integrar los módulos pendientes y preparar una versión final demostrable para la evaluación del curso. |
| **Date** | 22/06/2026 |
| **Time** | 20:00 |
| **Location** | Modalidad remota mediante Discord |
| **Prepared By** | Equipo SmartStay |
| **Attendees** | Verona Flores, Ítalo Sebastián |
| **Sprint 2 Review Summary** | En el Sprint 2 se lograron implementar funcionalidades base relacionadas con autenticación, perfiles, gestión de hoteles, habitaciones y pagos. Sin embargo, todavía existían flujos incompletos, errores de navegación, validaciones pendientes y falta de integración total entre algunos módulos. |
| **Sprint 2 Retrospective Summary** | El equipo identificó que era necesario mejorar la integración entre frontend y backend, corregir inconsistencias visuales, validar los roles de usuario y completar la documentación de despliegue. También se acordó reforzar las pruebas funcionales antes de la entrega final. |
| **Sprint Goal & User Stories** | US-09, US-11, US-12, US-13, US-14, US-15, US-16, US-17, US-18 y US-19 |
| **Sprint 3 Goal** | Completar la versión final de SmartStay, asegurando que los flujos principales de huésped, staff y administrador funcionen correctamente, con integración backend, validación de datos, mejoras visuales, pruebas funcionales y despliegue documentado. |
| **Sprint 3 Velocity** | 18 work-items completados |
| **Sum of Estimated Hours** | 82 horas |

---

##### 5.2.1.3.2. Sprint Backlog 3

###### Introducción

El Sprint 3 tuvo como objetivo principal completar la versión final funcional de SmartStay. En esta iteración se trabajó sobre funcionalidades diferentes a las abordadas en el Sprint 2, priorizando el cierre del producto, la integración de flujos, la validación de formularios, la experiencia de usuario, la estabilidad de navegación y la preparación de la aplicación para su presentación final.

Las tareas desarrolladas se centraron en completar el flujo del huésped, mejorar el panel del staff, agregar validaciones en formularios críticos, implementar pantallas de resumen, mejorar la gestión de reservas, optimizar la experiencia visual y documentar la ejecución final del sistema.

### Sprint #3 – Sprint Backlog

| **Sprint #** | **User Story** | **Work-Item/Task** | **Id** | **Title** | **Description** | **Estimation (Hours)** | **Assigned To** | **Status** |
|---|---|---|---|---|---|---|---|---|
| Sprint 3 | US-09 | UT-01 | Guest home experience | Implementar pantalla principal del huésped | Desarrollar la pantalla inicial del huésped con resumen de reserva activa, accesos rápidos y estado de habitación. | 5 |  | Done |
| Sprint 3 | US-09 | UT-02 | Guest home experience | Agregar tarjetas de acceso rápido | Incorporar accesos rápidos para reservas, servicios, pagos y perfil dentro del home del huésped. | 4 |  | Done |
| Sprint 3 | US-11 | UT-03 | Booking summary | Crear pantalla de resumen de reserva | Desarrollar una pantalla que muestre datos del hotel, habitación, fechas, costo total y estado de la reserva. | 6 |  | Done |
| Sprint 3 | US-11 | UT-04 | Booking summary | Validar datos antes de confirmar reserva | Implementar validaciones para evitar reservas incompletas, fechas inválidas o habitaciones no disponibles. | 5 |  | Done |
| Sprint 3 | US-12 | UT-05 | Payment confirmation | Implementar pantalla de confirmación de pago | Crear una pantalla final que confirme el pago exitoso y muestre el código de reserva generado. | 5 |  | Done |
| Sprint 3 | US-12 | UT-06 | Payment confirmation | Agregar manejo de error en pagos | Mostrar mensajes de error cuando el pago no pueda procesarse o exista una falla de conexión con el backend. | 4 |  | Done |
| Sprint 3 | US-13 | UT-07 | Staff dashboard | Mejorar panel operativo del staff | Rediseñar el dashboard del staff para visualizar reservas recientes, habitaciones ocupadas y tareas pendientes. | 6 |  | Done |
| Sprint 3 | US-13 | UT-08 | Staff dashboard | Agregar indicadores de estado de habitaciones | Incorporar indicadores visuales para habitaciones disponibles, ocupadas, en limpieza y en mantenimiento. | 5 |  | Done |
| Sprint 3 | US-14 | UT-09 | Room status update | Implementar cambio de estado de habitación | Permitir que el staff actualice el estado de una habitación desde la aplicación móvil. | 6 |  | Done |
| Sprint 3 | US-14 | UT-10 | Room status update | Sincronizar estado de habitación con backend | Conectar la actualización de estado con el servicio backend para mantener información en tiempo real. | 5 |  | Done |
| Sprint 3 | US-15 | UT-11 | Notifications | Crear notificaciones internas de reserva | Implementar alertas visuales dentro de la aplicación cuando se registre una nueva reserva o cambio de estado. | 5 | Verona Flores, Ítalo Sebastián | Done |
| Sprint 3 | US-15 | UT-12 | Notifications | Diseñar componente de notificación reutilizable | Crear un componente visual reutilizable para mensajes de éxito, advertencia y error. | 3 | Verona Flores, Ítalo Sebastián | Done |
| Sprint 3 | US-16 | UT-13 | UI final polish | Unificar estilos visuales finales | Ajustar colores, tipografías, espaciados, botones y tarjetas para mantener coherencia visual en toda la aplicación. | 5 |  | Done |
| Sprint 3 | US-16 | UT-14 | UI final polish | Corregir pantallas con desbordamiento | Solucionar problemas de scroll, tamaños de texto y componentes desalineados en pantallas pequeñas. | 4 |  | Done |
| Sprint 3 | US-17 | UT-15 | Error handling | Implementar mensajes de error globales | Agregar manejo de errores para fallos de conexión, respuestas vacías del backend y datos inválidos. | 5 | Verona Flores, Ítalo Sebastián | Done |
| Sprint 3 | US-18 | UT-16 | Final integration | Integrar flujos Guest, Staff y Admin | Verificar que los flujos principales de cada rol puedan ejecutarse sin interrupciones desde el inicio de sesión. | 6 | Equipo SmartStay | Done |
| Sprint 3 | US-18 | UT-17 | Final integration | Realizar pruebas de regresión | Validar que las funcionalidades desarrolladas en sprints anteriores sigan funcionando luego de la integración final. | 5 | Equipo SmartStay | Done |
| Sprint 3 | US-19 | UT-18 | Final delivery | Preparar evidencias finales de ejecución y despliegue | Organizar capturas, documentación de servicios, URLs de despliegue y evidencias de colaboración para el informe final. | 3 | Equipo SmartStay | Done |

---

##### 5.2.1.3.3. Development Evidence for Sprint Review

Durante el Sprint 3 se registraron commits orientados al cierre final del producto. Estos commits evidencian la implementación de nuevas pantallas, mejoras en los flujos de reserva y pago, actualización del dashboard operativo, corrección de errores, ajustes visuales y validación final de la integración entre módulos.

| Commit | Autor | Fecha | Rama/Referencia | Mensaje |
|---|---|---|---|---|
| `9ac41f2` |  | 22/06/2026 | `feature/guest-home` | feat(guest): implement guest home screen with active booking summary |
| `7bd82e1` |  | 22/06/2026 | `feature/guest-home` | feat(guest): add quick access cards for booking, payments and profile |
| `4e91c8a` |  | 23/06/2026 | `feature/booking-summary` | feat(booking): create booking summary screen |
| `1cf73a5` |  | 23/06/2026 | `feature/booking-summary` | fix(booking): validate dates and room availability before confirmation |
| `6ab39d0` |  | 24/06/2026 | `feature/payment-confirmation` | feat(payment): implement payment confirmation screen |
| `28e74bc` |  | 24/06/2026 | `feature/payment-confirmation` | fix(payment): add error handling for failed transactions |
| `8d12fa9` |  | 24/06/2026 | `feature/staff-dashboard-final` | feat(staff): redesign operational dashboard |
| `31f7dce` |  | 24/06/2026 | `feature/staff-dashboard-final` | feat(staff): add room status indicators |
| `5b87a2d` |  | 25/06/2026 | `feature/room-status-update` | feat(room): implement room status update from staff app |
| `77c0e3f` |  | 25/06/2026 | `feature/room-status-update` | feat(room): sync room status changes with backend service |
| `e48f91b` | atomdragon1318 | 25/06/2026 | `feature/internal-notifications` | feat(notification): add internal booking notification component |
| `3da8c64` | atomdragon1318 | 25/06/2026 | `feature/internal-notifications` | refactor(ui): create reusable feedback message component |
| `0fc19a8` |  | 26/06/2026 | `feature/final-ui-polish` | style(ui): unify colors, typography and card spacing |
| `c94d6e2` |  | 26/06/2026 | `feature/final-ui-polish` | fix(ui): solve scroll and overflow issues in small screens |
| `ae17f4c` | atomdragon1318 | 26/06/2026 | `feature/global-error-handling` | feat(error): implement global error messages for network failures |
| `f7b201d` | EquipoSmartStay | 27/06/2026 | `develop` | merge: integrate guest, staff and admin final flows |
| `b39d8a1` | EquipoSmartStay | 27/06/2026 | `release/sprint-3` | test: run regression testing for final mobile app version |
| `2d6f44e` | EquipoSmartStay | 28/06/2026 | `main` | release: prepare SmartStay final delivery build |

---

##### 5.2.1.3.4. Testing Suite Evidence for Sprint Review

###### Evidencia de la Suite de Pruebas para la Revisión del Sprint

Durante el Sprint 3 se ejecutaron pruebas funcionales, pruebas de integración, pruebas de regresión y validaciones de interfaz. El objetivo fue comprobar que la aplicación final funcione correctamente para los perfiles de huésped, staff y administrador.

| Elemento evaluado | Tipo de prueba | Resultado esperado | Estado |
|---|---|---|---|
| Home del huésped | Prueba funcional | El huésped visualiza su reserva activa, accesos rápidos y datos principales de su estadía. | Aprobado |
| Resumen de reserva | Prueba funcional | La aplicación muestra hotel, habitación, fechas, precio total y estado de reserva antes de confirmar. | Aprobado |
| Validación de reserva | Prueba de integración | El sistema bloquea reservas con fechas inválidas o habitaciones no disponibles. | Aprobado |
| Confirmación de pago | Prueba funcional | Luego de realizar el pago, se muestra una pantalla de confirmación con el código de reserva. | Aprobado |
| Error en pago | Prueba funcional | Si ocurre un error en la transacción, la aplicación muestra un mensaje claro al usuario. | Aprobado |
| Dashboard del staff | Validación de interfaz | El staff visualiza habitaciones, reservas recientes y tareas pendientes de forma ordenada. | Aprobado |
| Cambio de estado de habitación | Prueba de integración | El staff puede actualizar el estado de la habitación y el cambio se sincroniza con el backend. | Aprobado |
| Notificaciones internas | Prueba funcional | La aplicación muestra alertas cuando se registra una reserva o cambia el estado de una habitación. | Aprobado |
| Manejo global de errores | Prueba de regresión | La aplicación muestra mensajes adecuados ante fallos de conexión o respuestas inválidas. | Aprobado |
| Navegación final por roles | Prueba de regresión | Guest, Staff y Admin acceden únicamente a las pantallas correspondientes según su rol. | Aprobado |
| Compatibilidad visual | Validación de interfaz | Las pantallas no presentan desbordamientos ni errores de diseño en dispositivos móviles. | Aprobado |
| Flujo completo de reserva | Prueba end-to-end | El usuario puede buscar habitación, revisar la reserva, pagar y recibir confirmación. | Aprobado |

---

##### 5.2.1.3.5. Execution Evidence for Sprint Review

Durante el Sprint 3 se ejecutó la versión final de la aplicación móvil SmartStay, validando los principales flujos funcionales definidos para la presentación final. Las pruebas fueron realizadas en emuladores Android y dispositivos móviles, utilizando servicios backend desplegados para comprobar la integración real del sistema.

Los flujos ejecutados fueron los siguientes:

- Inicio de sesión con usuario registrado.
- Redirección de pantalla según rol del usuario.
- Visualización del home del huésped.
- Consulta de hoteles y habitaciones disponibles.
- Visualización del resumen de reserva.
- Confirmación de reserva.
- Proceso de pago y pantalla de confirmación.
- Visualización del dashboard operativo del staff.
- Actualización del estado de habitaciones.
- Visualización de notificaciones internas.
- Validación de errores de conexión y datos inválidos.
- Navegación final entre módulos principales de la aplicación.

![Sprint 3 App 1](assets/chapter-5/implementation/mobile/sprint-3/sprint3-app-1.png)
![Sprint 3 App 2](assets/chapter-5/implementation/mobile/sprint-3/sprint3-app-2.png)
![Sprint 3 App 3](assets/chapter-5/implementation/mobile/sprint-3/sprint3-app-3.png)
![Sprint 3 App 4](assets/chapter-5/implementation/mobile/sprint-3/sprint3-app-4.png)


---

##### 5.2.1.3.6. Services Documentation Evidence for Sprint Review

Durante el Sprint 3 se revisó y actualizó la documentación de los servicios necesarios para la versión final de SmartStay. Esta documentación permitió validar que los endpoints principales se encuentren disponibles y alineados con los flujos implementados en la aplicación móvil.

Los servicios documentados fueron:

- **Authentication Service:** Permite iniciar sesión, validar credenciales y devolver información del usuario autenticado.
- **Users Service:** Gestiona los datos principales de los usuarios y sus roles dentro del sistema.
- **Hotels Service:** Permite consultar, registrar y editar información de propiedades hoteleras.
- **Rooms Service:** Gestiona habitaciones, disponibilidad, categorías y cambios de estado.
- **Bookings Service:** Administra la creación, consulta y confirmación de reservas.
- **Payments Service:** Permite registrar pagos y devolver la confirmación de transacciones.
- **Notifications Service:** Soporta alertas internas relacionadas con reservas y cambios de estado.

La documentación fue revisada mediante Swagger/OpenAPI, verificando que los endpoints respondan correctamente y puedan ser consumidos desde la aplicación móvil.


Además, se verificó que los servicios mantengan una estructura coherente en sus respuestas, utilizando códigos de estado HTTP apropiados y mensajes comprensibles para los casos de éxito y error.

---

##### 5.2.1.3.7. Software Deployment Evidence for Sprint Review

Durante el Sprint 3 se realizó la validación final del despliegue de los componentes principales del proyecto SmartStay.

En primer lugar, se verificó que la Landing Page se encuentre publicada correctamente mediante Vercel. Esta página representa la presencia pública del producto y permite presentar la propuesta de valor de SmartStay a los usuarios interesados.

**URL de la Landing Page:**  
https://smartstay-movildev-landing.vercel.app/


Asimismo, se validó el despliegue del backend en Render, confirmando que los servicios principales se encuentren activos y accesibles desde la documentación Swagger/OpenAPI.

**URL del Back End / Swagger:**  
https://smartstay-movildev-api.onrender.com/scalar/


Finalmente, se generó una versión final de la aplicación móvil en formato APK para su ejecución y validación. Esta versión contiene los módulos integrados y fue utilizada para la demostración final del producto.



Con estas evidencias, se confirma que SmartStay cuenta con una landing page pública, servicios backend desplegados y una aplicación móvil lista para ser presentada como producto final del curso.

---

##### 5.2.1.3.8. Team Collaboration Insights during Sprint

Durante el Sprint 3, el equipo SmartStay trabajó de manera coordinada para completar la versión final del producto. La colaboración se centró en integrar funcionalidades, resolver errores, validar flujos completos y preparar las evidencias necesarias para la revisión final.

Acciones de colaboración realizadas:

- Se organizaron reuniones remotas para revisar el avance de las tareas finales.
- Se distribuyeron responsabilidades según el módulo asignado a cada integrante.
- Se utilizaron ramas específicas para funcionalidades nuevas del Sprint 3.
- Se realizaron merges hacia la rama develop para integrar los avances.
- Se creó una rama release/sprint-3 para preparar la versión final.
- Se ejecutaron pruebas de regresión antes del cierre del sprint.
- Se revisaron errores reportados durante la integración final.
- Se corrigieron problemas visuales detectados en dispositivos móviles.
- Se organizaron las evidencias de ejecución, despliegue y documentación.
- Se consolidó la versión final del informe y del producto.

El equipo logró mantener una comunicación constante durante el cierre del proyecto, priorizando las tareas críticas y asegurando que la aplicación pueda ser presentada de forma funcional. La colaboración entre los integrantes permitió completar los flujos principales de SmartStay y preparar una entrega final coherente con los objetivos del curso.

---

##### 5.2.1.3.9. Sprint 3 Final Review Summary

Al finalizar el Sprint 3, el equipo logró completar una versión final funcional de SmartStay. Esta versión integra los principales flujos de uso para huéspedes, staff y administradores, permitiendo demostrar el valor del producto como solución móvil para la gestión hotelera.

Los principales resultados obtenidos fueron:

- Implementación del home principal para el huésped.
- Creación de pantalla de resumen de reserva.
- Validación de fechas y disponibilidad antes de confirmar reservas.
- Implementación de pantalla de confirmación de pago.
- Manejo de errores en pagos y fallos de conexión.
- Mejora del dashboard operativo del staff.
- Implementación de actualización de estado de habitaciones.
- Sincronización de cambios de habitación con backend.
- Incorporación de notificaciones internas.
- Unificación visual de pantallas, botones y tarjetas.
- Corrección de problemas de scroll y diseño responsive.
- Integración final de flujos Guest, Staff y Admin.
- Ejecución de pruebas de regresión.
- Validación de servicios mediante Swagger/OpenAPI.
- Confirmación del despliegue de landing page, backend y APK.

En conclusión, el Sprint 3 permitió cerrar el ciclo de desarrollo de SmartStay con una versión más estable, integrada y lista para su presentación final. Esta iteración representó el paso de una aplicación con módulos funcionales separados hacia un producto completo, validado y alineado con la problemática planteada en el proyecto.

### 5.2.2. Implemented Landing Page Evidence

![Dashboard de Vercel de la landing page](assets/chapter-5/deployment/vercel-dashboard.png)

**La URL que nos entrega Vercel para acceder a la landing page es la siguiente:**  
[https://smartstay-movildev-landing.vercel.app/](https://smartstay-movildev-landing.vercel.app/)

landing Page

Esta es la sección inicial, donde está el header.

![Landing1](assets/chapter-5/implementation/landing-page/landing-page-01.jpeg)

Aquí se puede observar la sección donde se presenta a los productos que ofrecemos.

![Landing2](assets/chapter-5/implementation/landing-page/landing-page-02.jpeg)

Esta sección describe las soluciones de acorde al tipo de propiedad.
![Landing3](assets/chapter-5/implementation/landing-page/landing-page-03.jpeg)

Tenemos en esta sección acerca de precios por el servicio.

![Landing4](assets/chapter-5/implementation/landing-page/landing-page-04.jpeg)

Aquí se puede observar la sección de reseñas.

![Landing5](assets/chapter-5/implementation/landing-page/landing-page-05.jpeg)

### 5.2.3. Implemented Frontend-Web Application Evidence

Frontend

En esta sección se puede ver las habitaciones disponibles.

![Front1](assets/chapter-5/implementation/frontend-web/frontend-01.jpeg)


En esta sección se puede ver las habitaciones disponibles desde el punto de vista de un administrador.

![Front2](assets/chapter-5/implementation/frontend-web/frontend-02.jpeg)

En esta sección se puede ver el panel del administrador.

![Front3](assets/chapter-5/implementation/frontend-web/frontend-03.jpeg)

En esta sección se puede ver el panel del administrador se puede ver un dashboard con las habitaciones.

![Front4](assets/chapter-5/implementation/frontend-web/frontend-04.jpeg)

#### Vistas del huésped (AV2)

El 09/11/2026 se capturaron las vistas del portal del huésped en la aplicación web desplegada, con una cuenta de prueba. Los hallazgos de usabilidad se analizan en la sección 6.3.3.

En el panel de inicio el huésped ve un saludo, sus reservas y noches, un acceso a una nueva reserva y recomendaciones de habitaciones.

![Panel de inicio del huésped](assets/chapter-6/heuristic-review/guest-dashboard.jpg)

En «Hoteles» se listan los hoteles con su ubicación, comodidades y precio por noche, y se pueden buscar por ciudad o nombre.

![Listado de hoteles](assets/chapter-6/heuristic-review/guest-hotels.jpg)

En «Habitaciones» se listan las habitaciones con su tipo, descripción, comodidades y precio, y se pueden filtrar por tipo.

![Listado de habitaciones](assets/chapter-6/heuristic-review/guest-rooms.jpg)

El detalle de la habitación muestra el precio, la descripción, las comodidades y la política de cancelación, y ofrece el botón para buscar fechas y reservar.

![Detalle de la habitación](assets/chapter-6/heuristic-review/guest-room-detail.jpg)

El formulario de reserva pide el hotel y las fechas de llegada y salida antes de buscar habitaciones disponibles.

![Búsqueda de fechas para reservar](assets/chapter-6/heuristic-review/guest-booking-search.jpg)

«Mis reservas» y «Clima de mi habitación» muestran un mensaje y una acción cuando el huésped aún no tiene reservas ni una estadía activa.

![Mis reservas](assets/chapter-6/heuristic-review/guest-bookings-empty.jpg)

![Clima de mi habitación](assets/chapter-6/heuristic-review/guest-room-climate-empty.jpg)

### 5.2.4. Acuerdo de Servicio - SaaS

Este acuerdo establece los derechos, obligaciones y restricciones aplicables a quienes usan la plataforma SmartStay, para que el uso del servicio sea transparente. Se publica en la sección «Terms and Conditions» de la landing page y de las aplicaciones, con un enlace en el pie de cada una. Su redacción sigue los principios del código de ética de la ingeniería de software de ACM/IEEE y del Colegio de Ingenieros del Perú.

> **Estado:** versión 1.0, redactada por el equipo para este avance. Debe revisarse y publicarse en el enlace de términos y condiciones antes de la entrega final.

**1. Objeto y partes.** Movildev (el «Proveedor») ofrece a hoteles y a sus huéspedes (los «Usuarios») acceso a SmartStay como servicio en línea: gestión de hoteles, habitaciones y reservas, pagos registrados, perfiles y analítica operativa. El Usuario acepta este acuerdo al crear una cuenta o al usar el servicio.

**2. Cuentas y roles.** Cada cuenta es personal. El servicio distingue los roles de administrador, personal (recepción, limpieza y mantenimiento) y huésped, y cada uno accede solo a las funciones de su rol. El personal usa un segundo factor de autenticación. El Usuario debe mantener sus credenciales en reserva y avisar de cualquier acceso no autorizado.

**3. Uso aceptable.** El Usuario se obliga a no suplantar a otra persona, no intentar acceder a datos de otros hoteles o huéspedes, no interferir con el funcionamiento del servicio y no usarlo con fines ilícitos. El Proveedor puede suspender una cuenta que incumpla estas reglas, y avisará al Usuario del motivo.

**4. Datos personales.** El Proveedor trata los datos personales conforme a la Ley N.º 29733, de Protección de Datos Personales. Solo recoge los datos necesarios para prestar el servicio (identificación, contacto, reservas y pagos) y no los vende a terceros. El Usuario puede solicitar acceso, rectificación, cancelación u oposición sobre sus datos. Si se miden eventos de uso para mejorar el producto, se hace con identificadores anónimos y sin datos personales, y esta medición se informa en esta sección.

**5. Reservas, pagos y cancelaciones.** Las reservas se crean con los datos del huésped y del hotel. Las condiciones de cancelación se muestran en el detalle de la habitación antes de reservar: el huésped puede cancelar hasta el día anterior a su llegada y, si ya pagó, el hotel le devuelve el pago. Los pagos se registran en el servicio según el método que el hotel habilite. Las reservas sin pago pueden vencer automáticamente.

**6. Disponibilidad del servicio.** El Proveedor procura mantener el servicio disponible de forma continua, pero no garantiza una disponibilidad ininterrumpida. El servicio puede tardar unos segundos en responder tras un periodo de inactividad, y puede interrumpirse por mantenimiento o por fallas de los proveedores de infraestructura. Las interrupciones se detectan con la monitorización descrita en la sección 7.4.

**7. Propiedad intelectual.** SmartStay, su código, su marca y su documentación pertenecen al Proveedor. El Usuario conserva la titularidad de la información que ingresa, y otorga al Proveedor el permiso para tratarla con el único fin de prestar el servicio.

**8. Responsabilidad.** El Proveedor responde por el funcionamiento del servicio conforme a este acuerdo. No responde por la información incorrecta que ingrese el Usuario, ni por daños causados por el uso del servicio contra estas reglas o por hechos fuera de su control razonable.

**9. Ética y transparencia.** El equipo se compromete a no ocultar información relevante al Usuario, a no experimentar con él de manera que pueda causarle daño, y a informar de los cambios de este acuerdo antes de que entren en vigor.

**10. Modificaciones y vigencia.** El Proveedor puede modificar este acuerdo y avisará a los Usuarios por el servicio o por correo. El Usuario puede cerrar su cuenta en cualquier momento, y el acuerdo termina con el cierre.

**11. Ley aplicable.** Este acuerdo se rige por las leyes de la República del Perú.

### 5.2.5. Implemented Native-Mobile Application Evidence

Durante el Sprint 2 se ejecutaron y validaron las funcionalidades desarrolladas dentro de la aplicación móvil SmartStay. Las pruebas se realizaron utilizando Android Studio, dispositivos físicos y servicios desplegados en la nube para verificar la correcta integración entre frontend y backend.

![App Android 1](assets/chapter-5/implementation/mobile/sprint-2/android-app-01.jpeg)
![App Android 2](assets/chapter-5/implementation/mobile/sprint-2/android-app-02.jpeg)
![App Android 3](assets/chapter-5/implementation/mobile/sprint-2/android-app-03.jpeg)
![App Android 4](assets/chapter-5/implementation/mobile/sprint-2/android-app-04.jpeg)
![App Android 5](assets/chapter-5/implementation/mobile/sprint-2/android-app-05.jpeg)
![App Android 6](assets/chapter-5/implementation/mobile/sprint-2/android-app-06.jpeg)
![App Android 7](assets/chapter-5/implementation/mobile/sprint-2/android-app-07.jpeg)
![App Android 8](assets/chapter-5/implementation/mobile/sprint-2/android-app-08.jpeg)

Durante el Sprint 3 se ejecutó la versión final de la aplicación móvil SmartStay, validando los principales flujos funcionales definidos para la presentación final. Las pruebas fueron realizadas en emuladores Android y dispositivos móviles, utilizando servicios backend desplegados para comprobar la integración real del sistema.

Los flujos ejecutados fueron los siguientes:

- Inicio de sesión con usuario registrado.
- Redirección de pantalla según rol del usuario.
- Visualización del home del huésped.
- Consulta de hoteles y habitaciones disponibles.
- Visualización del resumen de reserva.
- Confirmación de reserva.
- Proceso de pago y pantalla de confirmación.
- Visualización del dashboard operativo del staff.
- Actualización del estado de habitaciones.
- Visualización de notificaciones internas.
- Validación de errores de conexión y datos inválidos.
- Navegación final entre módulos principales de la aplicación.

![Sprint 3 App 1](assets/chapter-5/implementation/mobile/sprint-3/sprint3-app-1.png)
![Sprint 3 App 2](assets/chapter-5/implementation/mobile/sprint-3/sprint3-app-2.png)
![Sprint 3 App 3](assets/chapter-5/implementation/mobile/sprint-3/sprint3-app-3.png)
![Sprint 3 App 4](assets/chapter-5/implementation/mobile/sprint-3/sprint3-app-4.png)

### 5.2.6. Implemented RESTful API and/or Serverless Backend Evidence

Durante este sprint se actualizó el bounded context de IAM/Authentication, incorporando mejoras relacionadas con la autenticación de usuarios y la gestión de roles dentro del sistema. La documentación de los servicios REST fue verificada mediante Swagger/OpenAPI, donde se evidencian los endpoints disponibles para el inicio de sesión y registro de usuarios.

**Authentication**: Este bounded context gestiona la autenticación de usuarios y el control de acceso basado en roles dentro de SmartStay. Sus servicios permiten registrar nuevos usuarios e iniciar sesión en la aplicación, retornando la información necesaria para identificar el rol del usuario y habilitar las funcionalidades correspondientes según sus permisos.


Asimismo, durante el sprint se trabajó con la lógica de roles para diferenciar el acceso de los distintos tipos de usuario del sistema, como Guest, Admin y ChainAdmin, permitiendo controlar qué secciones y acciones están disponibles para cada perfil dentro de la aplicación.

### 5.2.7. RESTful API documentation

**Profiles**: Este bounded context maneja la información de los perfiles de los usuarios dentro de la plataforma. Proporciona funcionalidades para crear perfiles, consultar su información y obtener el detalle de un perfil específico. Es esencial para almacenar y gestionar los datos personales asociados a cada usuario del sistema.

![swagerperfiles.png](assets/chapter-5/api/swagger/swagger-perfiles.png)

**Payments**: Este bounded context administra el procesamiento y la consulta de pagos dentro de la plataforma. Proporciona funcionalidades para registrar nuevos pagos y consultar los pagos asociados a una reserva específica. Es fundamental para garantizar la gestión financiera de las transacciones realizadas por los huéspedes.

![swagerpagos.png](assets/chapter-5/api/swagger/swagger-pagos.png)

**Authentication**: Este bounded context se encarga de la autenticación y el acceso de los usuarios al sistema. Proporciona funcionalidades para el registro de nuevos usuarios y el inicio de sesión seguro. Es esencial para validar credenciales, controlar el acceso a la plataforma y proteger la información de los distintos actores del sistema.

![swagerautenticacion.png](assets/chapter-5/api/swagger/swagger-autenticacion.png)

**Users**: Este bounded context maneja la información general de los usuarios registrados en la plataforma. Proporciona funcionalidades para consultar todos los usuarios y obtener la información de un usuario específico por su identificador. Es importante para la administración y supervisión de las cuentas existentes en el sistema.

![swagerusuarios.png](assets/chapter-5/api/swagger/swagger-usuarios.png)

**Bookings**: Este bounded context gestiona todo el ciclo de vida de las reservas. Proporciona funcionalidades para crear reservas, consultar reservas por identificador, listar todas las reservas, obtener reservas por habitación y ejecutar acciones como confirmar o cancelar una reserva. Es uno de los núcleos funcionales de la plataforma, ya que articula la relación entre huéspedes, habitaciones y disponibilidad.

![swagerbooking.png](assets/chapter-5/api/swagger/swagger-booking.png)

**Analytics**: Este bounded context administra la generación y consulta de métricas analíticas del sistema. Proporciona funcionalidades para obtener indicadores de desempeño, como métricas mensuales de reservas. Es clave para apoyar la toma de decisiones mediante el análisis del rendimiento operativo de la plataforma.

![swageranaliticas.png](assets/chapter-5/api/swagger/swagger-analiticas.png)

**AccommodationOptions**: Este bounded context maneja las opciones complementarias relacionadas con los alojamientos. Proporciona funcionalidades para consultar y registrar categorías de hoteles, así como consultar y crear amenidades. Es importante para estructurar la información maestra del sistema y enriquecer la oferta disponible para hoteles y habitaciones.

![swageracopmodation.png](assets/chapter-5/api/swagger/swagger-acomodation.png)

**Hotels**: Este bounded context administra la información de los hoteles registrados en la plataforma. Proporciona funcionalidades para crear nuevos hoteles, listar todos los hoteles, consultar un hotel por identificador, actualizar su información y eliminarlo. Es esencial para gestionar las propiedades que forman parte del ecosistema SmartStay.

![swagerhoteles.png](assets/chapter-5/api/swagger/swagger-hoteles.png)

**Rooms**: Este bounded context maneja la información de las habitaciones asociadas a los hoteles. Proporciona funcionalidades para crear habitaciones, listar todas las habitaciones, consultar una habitación por identificador, actualizarlas, eliminarlas y filtrarlas por tipo. Es fundamental para la operación del sistema, ya que conecta directamente la capacidad de alojamiento con las reservas.

![swagercuarto.png](assets/chapter-5/api/swagger/swagger-cuartos.png)

**RoomTypes**: Este bounded context administra los tipos de habitación disponibles en la plataforma. Proporciona funcionalidades para crear tipos de habitación, listarlos y consultar un tipo específico por identificador. Es importante para clasificar la oferta de habitaciones y mantener consistencia en la estructura del catálogo.

![swagercuartostipos.png](assets/chapter-5/api/swagger/swagger-cuartostipo.png)

### 5.2.8. Team Collaboration Insights

**Acciones de colaboración destacadas:**
- Se utilizó **GitHub** como herramienta central de coordinación y control de versiones.
- Uno de los integrantes configuró el repositorio inicial y las ramas de trabajo.
- Cada miembro realizó **commits documentados** con los cambios implementados.
- Se llevaron a cabo **pull requests** para integrar las contribuciones al repositorio principal.
- Se realizaron revisiones de código en equipo para mantener la coherencia visual y funcional de la landing.

Gracias a este flujo de trabajo, el equipo pudo avanzar de forma paralela y ordenada, evitando conflictos en el código y asegurando un resultado consistente.

El equipo logró mantener una comunicación constante durante el cierre del proyecto, priorizando las tareas críticas y asegurando que la aplicación pueda ser presentada de forma funcional. La colaboración entre los integrantes permitió completar los flujos principales de SmartStay y preparar una entrega final coherente con los objetivos del curso.

#### Avance 2 (AV2)

Para AV2 el equipo obtuvo los commits de los cuatro repositorios del producto con `git log` sobre **todas las ramas remotas**, excluyendo los commits de fusión, y los contrastó con los gráficos de contribuciones de GitHub, que solo consideran la rama `main`.

**Commits por integrante y repositorio, en todas las ramas** (entre paréntesis, los commits desde el 19/09/2026, inicio de AV2):

| Integrante | `backend` | `frontend` | `mobile` | `landing-page` | `Report` | Total |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Bonifacio Jaramillo, Samuel Jesus | 1 (1) | 2 (0) | 0 (0) | 1 (0) | 11 (3) | 15 (4) |
| Galindo Manuel, Alejandro Manuel | 3 (3) | 2 (2) | 2 (1) | 0 (0) | 6 (1) | 13 (7) |
| Ponce Perales, Alberto Alejandro | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 (0) |
| Sulca Sanchez, Piero Angel | 90 (5) | 168 (0) | 1 (0) | 13 (0) | 11 (0) | 283 (5) |
| Verona Flores, Ítalo Sebastián | 9 (4) | 112 (0) | 0 (0) | 30 (0) | 12 (4) | 163 (8) |
| Otros colaboradores (no figuran en la relación de integrantes) | 0 (0) | 42 (0) | 8 (0) | 5 (0) | 0 (0) | 55 (0) |

Los autores de Git se asignaron a cada integrante por su nombre de usuario o correo. «Otros colaboradores» agrupa a autores que no figuran en la relación de integrantes del equipo actual (`shiloox`, `NatValverde15`, `Jareth341`, `Jaredt Montes` y `JulyP`) y cuyos commits se conservan en el historial del repositorio.

**Commits de AV2 por repositorio y rama**

**`backend`** — https://github.com/9097-Experimentos-SmartStay/backend

| Branch | Commit Id | Commit Message | Autor | Committed on |
| :--- | :---: | :--- | :--- | :---: |
| `develop` | `2eb6464` | ci: deploy to render only after ci checks pass on main | Sulca Sanchez, Piero Angel | 06/10/2026 |
| `develop` | `b646880` | fix(iam): apply the password policy to the seeded chain admin | Sulca Sanchez, Piero Angel | 06/10/2026 |
| `develop` | `28af02f` | ci: add backend lint, dependency audit, build, test and package pipeline | Sulca Sanchez, Piero Angel | 06/10/2026 |
| `develop` | `f875916` | fix(deps): patch vulnerable packages and drop unused sqlite provider | Sulca Sanchez, Piero Angel | 06/10/2026 |
| `develop` | `09c2fae` | style: apply dotnet format whitespace rules | Sulca Sanchez, Piero Angel | 06/10/2026 |
| `develop, main` | `8bdda14` | feat(integration): fix integration test | Verona Flores, Ítalo Sebastián | 06/10/2026 |
| `develop, main` | `00f3c16` | feat(guerkin): Complete the guerkin-test | Verona Flores, Ítalo Sebastián | 05/10/2026 |
| `develop, main` | `92c2137` | feat(test): add testing classes for payment BC | Bonifacio Jaramillo, Samuel Jesus | 05/10/2026 |
| `develop, main` | `fad6cac` | feat: remove precaution and write correctly the summary | Verona Flores, Ítalo Sebastián | 05/10/2026 |
| `develop, main` | `a15eadd` | Refactor(test): change the code o xunit to nunit | Verona Flores, Ítalo Sebastián | 05/10/2026 |
| `develop, main` | `ce59ee8` | feat(bookings): add unit tests | Galindo Manuel, Alejandro Manuel | 05/10/2026 |
| `develop, main` | `9dfd8c4` | fix: add missing files | Galindo Manuel, Alejandro Manuel | 03/10/2026 |
| `develop, main` | `d0def37` | feat: add remaining user stories of the product backlog | Galindo Manuel, Alejandro Manuel | 03/10/2026 |

**`frontend`** — https://github.com/9097-Experimentos-SmartStay/frontend

| Branch | Commit Id | Commit Message | Autor | Committed on |
| :--- | :---: | :--- | :--- | :---: |
| `develop, main` | `1be61df` | fix: add missing files | Galindo Manuel, Alejandro Manuel | 03/10/2026 |
| `develop, main` | `b742122` | feat: add new functions & product backlog US | Galindo Manuel, Alejandro Manuel | 03/10/2026 |

**`mobile`** — https://github.com/9097-Experimentos-SmartStay/mobile

| Branch | Commit Id | Commit Message | Autor | Committed on |
| :--- | :---: | :--- | :--- | :---: |
| `main` | `cda9496` | feat: add MFA sign-in, staff reception app and fix guest booking flow | Galindo Manuel, Alejandro Manuel | 06/10/2026 |

**`Report`** — https://github.com/9097-Experimentos-SmartStay/Report

| Branch | Commit Id | Commit Message | Autor | Committed on |
| :--- | :---: | :--- | :--- | :---: |
| `develop` | `324a5d5` | docs: add 7.2 & 7.3 assets | Galindo Manuel, Alejandro Manuel | 08/10/2026 |
| `develop` | `a183580` | docs: enhance CI documentation with detailed practices and pipeline components | Verona Flores, Ítalo Sebastián | 06/10/2026 |
| `develop` | `67f24cc` | docs: add integration test images to Chapter VI for enhanced validation context | Verona Flores, Ítalo Sebastián | 06/10/2026 |
| `develop` | `4883b18` | docs: add new payment test images and update Chapter VI | Bonifacio Jaramillo, Samuel Jesus | 05/10/2026 |
| `develop` | `c0ffcb2` | docs: add Gherkin test suite and scenarios for Behavior-Driven Development in Chapter VI | Verona Flores, Ítalo Sebastián | 05/10/2026 |
| `develop` | `4a2f392` | docs: add pass-test image to Chapter VI for enhanced validation context | Verona Flores, Ítalo Sebastián | 05/10/2026 |
| `develop` | `18b76ac` | docs: update Chapter VI with validation strategy details and add StaffControllerTest image | Bonifacio Jaramillo, Samuel Jesus | 04/10/2026 |
| `develop` | `9d1c713` | docs: add Chapter VI on Product Verification & Validation and Chapter VII on DevOps Practices, including testing images | Bonifacio Jaramillo, Samuel Jesus | 04/10/2026 |

**Gráficos de contribuciones de GitHub**

![Contribuciones al repositorio backend](assets/chapter-5/collaboration-insights/backend-contributors.jpg)

![Contribuciones al repositorio frontend](assets/chapter-5/collaboration-insights/frontend-contributors.jpg)

![Contribuciones al repositorio mobile](assets/chapter-5/collaboration-insights/mobile-contributors.jpg)

![Contribuciones al repositorio landing-page](assets/chapter-5/collaboration-insights/landing-page-contributors.jpg)

**Interpretación.**

1. **El trabajo de AV2 se concentró en el backend y en las pruebas.** De los 16 commits de código de AV2, 13 corresponden al backend: las pruebas unitarias, de integración y de comportamiento (Alejandro, Ítalo y Samuel) y el pipeline de CI con la auditoría de dependencias (Piero).
2. **La landing page no tuvo commits en AV2**, porque quedó completa en la entrega anterior, y el frontend web tuvo 2, ambos del backlog de historias de usuario.
3. **La participación está desigual.** Piero Sulca concentra 283 de los 529 commits de los cuatro repositorios y el informe, y Alberto Ponce no registra commits con su identidad. Esta distribución no implica que el resto del trabajo no exista, ya que parte de él ocurre fuera de Git (entrevistas, diagramas y reuniones), pero el requisito del enunciado es que todos los integrantes participen en la implementación de cada producto. Se propone repartir las tareas del próximo Sprint de modo que cada integrante tenga commits propios en al menos un repositorio de código.
4. **Los gráficos de GitHub subestiman el trabajo en ramas.** El frontend muestra 86 commits de Piero en `main`, mientras que el historial completo registra 168, porque la mayoría se hizo en ramas de funcionalidad. Por eso la tabla anterior usa todas las ramas.

## 5.3. Video About-the-Product

En el video se mostró una demo funcional de SmartStay, recorriendo sus principales funcionalidades: inicio de sesión, panel de administrador, y gestión de habitaciones y reservas, validando visualmente el cumplimiento de los criterios de aceptación definidos.

Link: https://youtu.be/34tPgoDW-wY

---

<div style="page-break-after: always;"></div>

# Capítulo VI: Product Verification & Validation

## 6.1. Testing Suites & Validation

La estrategia de validación de SmartStay cubre los tres servicios principales: **el backend, la aplicación web y la aplicación móvil.** 

El backend cuenta con pruebas unitarias, de integración y de comportamiento (BDD) automatizadas. La aplicación móvil tiene pruebas unitarias de Flutter y una prueba de integración contra el backend, y la aplicación web, una prueba de integración contra el backend con Vitest y una prueba funcional con Selenium del inicio de sesión. La landing page no tiene pruebas automatizadas.

### 6.1.1. Core Entities Unit Tests.

Las pruebas unitarias verifican las entidades, agregados, objetos de valor y servicios de aplicación de cada contexto delimitado de forma aislada, sin base de datos real. En el backend se organizan en dos proyectos NUnit, y en la aplicación móvil se escriben con `flutter_test`.

#### Backend (ASP.NET Core 9, NUnit)

| Proyecto | Contextos y áreas cubiertas | Pruebas |
|---|---|---:|
| `BackendAwSmartstay.API.UnitTests` | **Bookings:** Domain (`BookingTests`). **Payments:** Application, Domain e Infrastructure (pasarelas manual y simulada de tarjeta, `CardDetails`, `Payment`). | 87 |
| `BackendAwSmartstay.API.Tests` | **Accommodations:** Application (fachadas ACL). **Bookings:** Application, Domain e Infrastructure. **IAM:** Infrastructure. **Profiles:** Application, Compatibility, Domain (Aggregates, Entities, ValueObjects), Infrastructure/Persistence e Interfaces/REST. | 150 |

Ambos proyectos se ejecutaron con `dotnet test` el 9 de noviembre de 2026 y todas las pruebas pasaron (0 fallidas, 0 omitidas). Esta organización permite ubicar cada prueba según el contexto y la responsabilidad del componente: las áreas de dominio corresponden a entidades y reglas de negocio; las de aplicación, a la coordinación de operaciones; y las de infraestructura, a mecanismos como la persistencia. Las secciones de compatibilidad e interfaces del contexto Profiles cubren la lectura de datos previos y los controladores REST.

*Estructura del proyecto de pruebas del backend y ejecución exitosa*

![testing-backend-project](assets/chapter-6/testing-suites/testing-backend-project.png)

![pass-test](assets/chapter-6/testing-suites/pass-test.png)

*Prueba de persistencia de Payments*

![payments-bc-test](assets/chapter-6/core-entities-tests/payments-bc-test.png)
![payments-test-suceed](assets/chapter-6/core-entities-tests/payments-test-suceed.png)

#### Aplicación móvil (Flutter, `flutter_test`)

La aplicación móvil cuenta con 16 pruebas en tres archivos, ejecutadas con `flutter test` el 9 de noviembre de 2026 (16 aprobadas):

| Archivo | Qué verifica | Pruebas |
|---|---|---:|
| `test/staff_models_test.dart` | Matriz de permisos por rol (recepción, housekeeping, huésped y roles desconocidos), lectura de `BookingResource`, expiración y cancelación de reservas, resolución de reservas por día del calendario, mapa de habitaciones por estado, pagos en efectivo sin número de operación y cálculo de fechas | 9 |
| `test/guest_booking_api_test.dart` | Validación de tarjeta (`CardDetails.parse`), creación de reserva, error del backend al reservar, pago con tarjeta y cancelación rechazada | 6 |
| `test/widget_test.dart` | La aplicación del huésped carga correctamente | 1 |

#### Aplicación web

El frontend web (Vue 3 + Vite) no cuenta aún con una suite de pruebas unitarias automatizadas. Su comunicación con el backend se verifica en la sección 6.1.2 y su verificación funcional en la sección 6.1.4.

### 6.1.2. Core Integration Tests.

Las pruebas de integración verifican que varios componentes funcionan correctamente **juntos**: servicios de aplicación con repositorios, repositorios con Entity Framework, y contextos delimitados que se comunican por sus fachadas ACL. En el backend son 35 pruebas del proyecto `BackendAwSmartstay.API.Tests`, ejecutadas con `dotnet test` el 9 de noviembre de 2026 (35 aprobadas, 0 fallidas).

| Clase de pruebas | Contexto | Qué integra | Pruebas |
|---|---|---|---:|
| `BookingsPersistenceTests` | Bookings | Agregado `Booking` con EF Core: persistencia, estados y reserva con y sin perfil de huésped | 3 |
| `BookingCommandServiceAclIntegrationTests` | Bookings ↔ Profiles | Servicio de comandos con la fachada de perfiles: resuelve el huésped por usuario o correo, o crea la reserva sin perfil si no existe | 6 |
| `ProfilesPersistenceTests` | Profiles | Perfiles de huésped y de staff con EF Core: persistencia, consultas y generador de códigos de empleado | 5 |
| `StaffProfileCommandServiceAclIntegrationTests` | Profiles ↔ Accommodations | Asignación de staff a hoteles validando el hotel por la fachada de alojamiento; rechaza hoteles inexistentes sin persistir | 3 |
| `AccommodationsContextFacadeTests` | Accommodations | Fachada ACL: existencia de hotel, ids inválidos y contrato sin exponer entidades internas | 5 |
| `CrossContextIdentityCompatibilityTests` | IAM ↔ Profiles ↔ Accommodations | Los ids enteros de usuario y de hotel son aceptados entre contextos | 4 |
| `IamSeederTests` | IAM | Alta del administrador de cadena con política de contraseñas; rechaza contraseñas filtradas, cortas, repetitivas, con el correo o comunes | 7 |
| `ProfilesDependencyInjectionTests` | Profiles | Registro de servicios del contexto en el contenedor de dependencias | 1 |
| `ProfilesMySqlConcurrencyIntegrationTests` | Profiles | Generación concurrente de códigos de empleado sobre MySQL 8.0.36 real (contenedor Docker) | 1 |
| **Total** | | | **35** |

Las pruebas cubren tanto caminos felices como caminos de fallo: hotel inexistente, huésped sin perfil, contraseñas rechazadas por política o filtradas, e identificadores no válidos.

*Código de una de las pruebas de integración (`BookingCommandServiceAclIntegrationTests`)*

![integration1](assets/chapter-6/integration-tests/integration1.png)
![integration2](assets/chapter-6/integration-tests/integration2.png)

*Ejecución de las pruebas de integración, resumen por clase*

![integration-run-by-class](assets/chapter-6/integration-tests/integration-run-by-class.png)

*Ejecución de las pruebas de integración, detalle de las 35 pruebas*

![integration-run-detail](assets/chapter-6/integration-tests/integration-run-detail.png)

**Base de datos de las pruebas.** La mayoría de estas pruebas usan Entity Framework en memoria y fachadas o repositorios de prueba para aislar la lógica. La prueba de concurrencia (`ProfilesMySqlConcurrencyIntegrationTests`) se ejecuta contra un **MySQL 8.0.36 real**: diez contextos de EF generan códigos de empleado en paralelo y se verifica que los diez códigos son únicos y siguen el formato `EMP-00000`. En desarrollo local se usa un contenedor Docker de MySQL (`docker-compose.yml`) indicado con la variable `TEST_MYSQL_CONNECTION`; en el CI de GitHub Actions el job `build-and-test` levanta un contenedor de servicio `mysql:8.0.36` y define `REQUIRE_MYSQL_TESTS=true`, de modo que si la base no está disponible la prueba falla en lugar de omitirse.

#### Comunicación frontend ↔ backend

Las pruebas anteriores validan el backend. Para validar también la comunicación entre las aplicaciones cliente y la API, la aplicación web y la aplicación móvil cuentan con una prueba de integración que usa **su propia capa de acceso a la API contra un backend real** (API de ASP.NET Core y MySQL 8 levantados con `docker compose`), sin respuestas simuladas. Ambas recorren el mismo flujo de una cuenta de huésped:

| # | Escenario | Tipo | Resultado esperado |
|---|---|---|---|
| 1 | Registro de una cuenta nueva | Camino feliz | La cuenta se crea con el correo sin verificar |
| 2 | Registro con un correo ya registrado | Camino de fallo | El backend lo rechaza |
| 3 | Inicio de sesión antes de verificar el correo | Camino de fallo | Rechazo con el código `auth.email_not_verified` |
| 4 | Inicio de sesión con contraseña incorrecta | Camino de fallo | Rechazo con estado 401 |
| 5 | Endpoint protegido sin sesión (solo web) | Camino de fallo | Rechazo con estado 401 |
| 6 | Verificación del correo, inicio de sesión y consulta de las reservas del huésped | Camino feliz | Sesión de rol `guest` y lista de reservas vacía |

En modo desarrollo el backend escribe en su registro el enlace de verificación del correo, de modo que la prueba lee el token de `docker logs` y no necesita un buzón real. Ambas pruebas se omiten por sí solas si la URL de la API no es local (`localhost` o `127.0.0.1`), para no crear cuentas en producción.

##### Aplicación web (Vitest + jsdom)

La prueba `tests/integration/auth-flow.integration.spec.js` usa `AuthenticationApi`, los comandos de dominio, el cliente HTTP compartido y `SessionAssembler` de la aplicación web. Se ejecuta con el origen `http://localhost:5173`, por lo que además comprueba que la política CORS del backend permite las llamadas desde el frontend. Se corre con `npm run test:integration`: 6 pruebas aprobadas.

![Integración web ↔ backend](assets/chapter-6/integration-tests/web-backend-integration-run.png)

##### Aplicación móvil (flutter_test)

La prueba `test/integration/auth_flow_integration_test.dart` usa el `ApiClient` real de la aplicación (paquete `http`) contra el backend. Solo se simula el almacén seguro de la sesión del dispositivo, que no existe en un test. Se corre con `flutter test test/integration --dart-define=API_BASE_URL=http://127.0.0.1:10000/api/v1`: 5 pruebas aprobadas.

![Integración móvil ↔ backend](assets/chapter-6/integration-tests/mobile-backend-integration-run.png)

Además, `test/guest_booking_api_test.dart` verifica el contrato del cliente de reservas del móvil con respuestas simuladas del backend: creación de reserva, error devuelto por el backend, pago con tarjeta rechazado y cancelación no aceptada.

### 6.1.3. Core Behavior-Driven Development

Para verificar el comportamiento del software desde la perspectiva del negocio y del usuario final, se implementó una suite de pruebas automatizadas bajo el enfoque **Behavior-Driven Development (BDD)**. Se creó el proyecto dedicado `BackendAwSmartstay.API.BddTests` integrado a la solución backend sobre **.NET 9**, utilizando **Reqnroll (v2.3.0)** sobre **NUnit (v4.2.2)**, **FluentAssertions (v7.2.0)** y aislamiento de persistencia en memoria mediante `Microsoft.EntityFrameworkCore.InMemory`.

#### 1. Cobertura de User Stories y Escenarios BDD

Se implementaron **29 escenarios** en sintaxis Gherkin, distribuidos en **9 User Stories** del Product Backlog. Cada escenario está etiquetado según el tipo de camino que verifica: `@happy-path` para el flujo esperado, y `@negative`, `@validation`, `@boundary` o `@security` para los caminos alternos (rechazos, validaciones, casos límite y seguridad).

| User Story | Título | Contexto | Escenarios | Camino feliz | Caminos alternos |
| --- | --- | --- | ---: | ---: | ---: |
| **US-01** | Registro de usuario | IAM | 3 | 1 | 2 |
| **US-02** | Inicio de sesión seguro | IAM | 3 | 1 | 2 |
| **US-03** | Gestión de perfiles y roles | IAM / Profiles | 3 | 2 | 1 |
| **US-04** | Recuperación de contraseña | IAM | 3 | 2 | 1 |
| **US-52** | Autenticación de dos factores para staff | IAM | 3 | 2 | 1 |
| **US-06** | Gestión de habitaciones y estados | Accommodations | 3 | 2 | 1 |
| **US-53** | Configuración de hotel y habitaciones | Accommodations | 3 | 1 | 2 |
| **US-07** | Gestión centralizada de reservas | Bookings | 3 | 3 | 0 |
| **US-51** | Reserva de habitación por huésped | Bookings | 5 | 1 | 4 |
| **Total** | **9 historias** | **3 contextos** | **29** | **15** | **14** |

#### 2. Especificación de Escenarios Gherkin (`.feature`)

Los archivos `.feature` capturan los criterios de aceptación en lenguaje de negocio mediante la estructura `Given-When-Then`, con el texto de los pasos en español. A continuación se muestran dos de los nueve archivos, tal como están en el repositorio.

Las fechas de los escenarios de reservas se escriben de forma relativa a la fecha de ejecución (`hoy+30` equivale a treinta días después de hoy, y `hoy-3` a tres días antes), para que las pruebas no dejen de pasar cuando el calendario avanza.

##### Archivo: `US51_ReservaHabitacionPorHuesped.feature` (Contexto Bookings)

```gherkin
@US-51
@Bookings
Feature: Reserva de habitación por huésped

  Como huésped del hotel SmartStay
  Quiero reservar una habitación disponible para mis fechas de estadía
  Para asegurar mi alojamiento de forma confiable

  @US-51
  @happy-path
  Scenario: Registrar una reserva para una habitación disponible
    Given que existe un hotel registrado y operativo
    And existe una habitación "101" de tipo "Double" disponible con precio por noche de 150.00 soles
    And existe un huésped registrado con correo "juan.perez@smartstay.pe" y nombre "Juan Perez"
    When el huésped solicita registrar una reserva desde "hoy+30" hasta "hoy+34"
    Then la reserva debe crearse exitosamente
    And el estado inicial de la reserva debe ser "Pending"
    And la reserva debe contener un código de reserva generado
    And la reserva debe estar asociada a la habitación "101"

  @US-51
  @negative
  Scenario: Rechazar una reserva que se superpone con otra reserva existente
    Given que existe un hotel registrado y operativo
    And existe una habitación "102" de tipo "Single" disponible con precio por noche de 100.00 soles
    And existe una reserva activa para la habitación "102" del "hoy+39" al "hoy+44"
    When otro huésped intenta registrar una reserva para la habitación "102" del "hoy+41" al "hoy+43"
    Then la solicitud de reserva debe ser rechazada indicando que la habitación no está disponible

  @US-51
  @validation
  Scenario: Rechazar una reserva cuya fecha de salida no sea posterior a la fecha de entrada
    Given que existe un hotel registrado y operativo
    And existe una habitación "103" de tipo "Suite" disponible con precio por noche de 250.00 soles
    And existe un huésped registrado con correo "maria.lopez@smartstay.pe" y nombre "Maria Lopez"
    When el huésped solicita registrar una reserva desde "hoy+39" hasta "hoy+37"
    Then la solicitud de reserva debe ser rechazada por rango de fechas inválido

  @US-51
  @boundary
  Scenario: Permitir una reserva que comienza el mismo día en que termina la reserva anterior
    Given que existe un hotel registrado y operativo
    And existe una habitación "104" de tipo "Double" disponible con precio por noche de 180.00 soles
    And existe una reserva activa para la habitación "104" del "hoy+30" al "hoy+34"
    When un nuevo huésped solicita registrar una reserva para la habitación "104" del "hoy+34" al "hoy+39"
    Then la reserva debe crearse exitosamente
    And el estado inicial de la reserva debe ser "Pending"

  @US-51
  @validation
  @negative
  Scenario: Rechazar una reserva cuya fecha de entrada ya pasó
    Given que existe un hotel registrado y operativo
    And existe una habitación "105" de tipo "Single" disponible con precio por noche de 100.00 soles
    And existe un huésped registrado con correo "carlos.ruiz@smartstay.pe" y nombre "Carlos Ruiz"
    When el huésped solicita registrar una reserva desde "hoy-3" hasta "hoy-1"
    Then la solicitud de reserva debe ser rechazada porque la fecha de entrada ya pasó
```

##### Archivo: `US06_GestionHabitacionesYEstados.feature` (Contexto Accommodations)

```gherkin
@US-06
@Accommodations
Feature: Gestión de habitaciones y estados

  Como personal del hotel (Staff / Housekeeping / Maintenance)
  Quiero actualizar el estado operativo de una habitación
  Para reflejar con precisión su disponibilidad y control en el sistema

  @US-06
  @happy-path
  Scenario: Cambiar el estado de una habitación de Disponible a Mantenimiento
    Given que existe una habitación "301" en estado "Available"
    When el personal solicita cambiar el estado de la habitación "301" a "Maintenance"
    Then el estado de la habitación "301" debe actualizarse a "Maintenance"

  @US-06
  @happy-path
  Scenario: Cambiar el estado de una habitación de Limpieza a Disponible
    Given que existe una habitación "302" en estado "Cleaning"
    When el personal solicita cambiar el estado de la habitación "302" a "Available"
    Then el estado de la habitación "302" debe actualizarse a "Available"

  @US-06
  @negative
  Scenario: Rechazar una transición de estado no permitida para la habitación
    Given que existe una habitación "303" en estado "Occupied"
    When el personal solicita cambiar el estado de la habitación "303" a "Available"
    Then la solicitud de cambio de estado debe ser rechazada por transición no permitida
```

#### 3. Implementación de Step Definitions en C# (.NET 9)

La vinculación entre los pasos Gherkin y los servicios del backend se implementa con clases decoradas con el atributo `[Binding]` de Reqnroll. Cada clase usa los servicios de aplicación reales del contexto, con repositorios y fachadas de prueba. A continuación se muestran fragmentos de `US51_ReservaHabitacionStepDefinitions.cs`.

```csharp
[Given(@"existe una habitación ""(.*)"" de tipo ""(.*)"" disponible con precio por noche de (.*) soles")]
public void GivenExisteUnaHabitacionDeTipoDisponibleConPrecioPorNocheDeSoles(string number, string type, decimal price)
{
    _roomNumber = number;
    _roomId = int.Parse(number);
    _roomType = type;
    _roomPrice = price;
}

[When(@"el huésped solicita registrar una reserva desde ""(.*)"" hasta ""(.*)""")]
public async Task WhenElHuespedSolicitaRegistrarUnaReservaDesdeHasta(string checkIn, string checkOut)
{
    try
    {
        var service = CreateService();
        var command = new CreateBookingCommand(
            Requester: BookingRequester.Guest(_guestUserId, _guestEmail),
            RoomId: _roomId,
            GuestName: _guestName,
            GuestEmail: _guestEmail,
            CheckInDate: RelativeDates.Parse(checkIn),
            CheckOutDate: RelativeDates.Parse(checkOut),
            UserId: _guestUserId);

        _createdBooking = await service.Handle(command);
    }
    catch (Exception ex)
    {
        _caughtException = ex;
    }
}

[Then(@"la solicitud de reserva debe ser rechazada porque la fecha de entrada ya pasó")]
public void ThenLaSolicitudDeReservaDebeSerRechazadaPorqueLaFechaDeEntradaYaPaso()
{
    _caughtException.Should().BeOfType<DomainValidationException>()
        .Which.Code.Should().Be(BookingErrorCodes.CheckInInPast);
    _createdBooking.Should().BeNull();
}
```

El helper `RelativeDates` interpreta las fechas relativas de los escenarios:

```csharp
/// <summary>Parses ISO dates or <c>hoy+N</c> / <c>hoy-N</c> (days from today) so scenarios never go stale.</summary>
public static class RelativeDates
{
    private const string Today = "hoy";

    public static DateTime Parse(string text)
    {
        var value = text.Trim();
        if (value.StartsWith(Today, StringComparison.OrdinalIgnoreCase) && value.Length > Today.Length
            && value[Today.Length] is '+' or '-')
        {
            var days = int.Parse(value[Today.Length..], System.Globalization.CultureInfo.InvariantCulture);
            return DateTime.UtcNow.Date.AddDays(days);
        }

        return DateTime.Parse(value, System.Globalization.CultureInfo.InvariantCulture);
    }
}
```

#### 4. Resultados de Ejecución

El 9 de noviembre de 2026 se ejecutó `dotnet test` sobre la solución completa, con un contenedor de MySQL 8.0.36 para la prueba de concurrencia. Pasaron las 266 pruebas de las tres suites, sin fallos ni omisiones:

| Suite de pruebas | Framework | Tipo de prueba | Total | Aprobadas | Fallidas |
| --- | --- | --- | ---: | ---: | ---: |
| `BackendAwSmartstay.API.UnitTests` | NUnit | Unitarias de dominio y aplicación (Bookings y Payments) | 87 | 87 | 0 |
| `BackendAwSmartstay.API.Tests` | NUnit | Unitarias e integración (Accommodations, Bookings, IAM y Profiles) | 150 | 150 | 0 |
| `BackendAwSmartstay.API.BddTests` | Reqnroll + NUnit | Comportamiento (BDD / Gherkin) | 29 | 29 | 0 |
| **Total** | | | **266** | **266** | **0** |

![Ejecución de las tres suites de pruebas](assets/chapter-6/testing-suites/test-suites-run.png)

### 6.1.4. Core System Tests

Se ejecutó una prueba funcional automatizada con Selenium sobre el formulario de inicio de sesión del frontend. Se utilizó Chrome visible y la instancia local del frontend en `http://localhost:5173/login`. El caso dejó vacíos el correo electrónico y la contraseña y trató de enviar el formulario.

| Aplicación | Caso | Resultado esperado | Resultado observado | Estado |
|---|---|---|---|---|
| Frontend web | Enviar el inicio de sesión con ambos campos vacíos | Impedir el envío y mostrar una validación en cada campo obligatorio | La ruta se mantuvo en `/login` y aparecieron dos mensajes «Este campo es obligatorio.» | Aprobado |
| Backend | Pruebas del controlador de staff (`StaffControllerTests`, 14 pruebas en `BackendAwSmartstay.API.Tests`) | El controlador de staff responde correctamente a los casos de prueba | Superadas en la ejecución de CI del 07/10/2026 | Aprobado |
| Mobile | Pruebas de Flutter de los modelos de staff, del cliente de reservas del huésped y de la plantilla de widget (`staff_models_test.dart`, `guest_booking_api_test.dart` y `widget_test.dart`, 16 casos) | Los modelos, los roles y las llamadas a la API de reservas se comportan según lo esperado | Sin ejecución registrada: el repositorio `mobile` no tiene pipeline de CI y las pruebas no se ejecutaron en este avance | Pendiente |

Esta ejecución solo confirma la validación de campos vacíos en ese formulario. No verifica autenticación con credenciales, permisos por rol, conexión con el backend, ni otros flujos de la aplicación web. No se guardó una captura ni un reporte de Selenium.

Para el backend, se validó el comportamiento del controlador de staff con datos de prueba.

Por ejemplo, la prueba `StaffControllerTest` verifica el comportamiento del controlador de staff con datos de prueba.

![StaffControllerTest](assets/chapter-6/core-system-tests/StaffControllerTest.png)

En el frontend, se validó el login/registro con campos de prueba y los resultados fueron los esperados.

![testing-frontend](assets/chapter-6/testing-suites/testing-frontend.png)

## 6.2. Static testing & Verification

La verificación estática revisa el código sin ejecutarlo. En SmartStay se aplicó sobre los cuatro repositorios de la solución (`backend`, `frontend`, `mobile` y `landing-page`) en dos frentes: el cumplimiento de estándares de codificación y la calidad y seguridad del código y de sus dependencias. Las mediciones de esta sección se ejecutaron el **09/11/2026** sobre la rama `main` de los repositorios JavaScript y sobre `develop` en el backend, que es donde reside su pipeline de CI, y se indica de forma explícita cuando una verificación está definida en el pipeline pero no pudo ejecutarse en el equipo donde se redactó este informe.

### 6.2.1. Static Code Analysis

#### 6.2.1.1. Coding standard & Code conventions

El equipo definió en la sección 5.1.3 las convenciones de codificación por lenguaje. Para comprobar que el código las cumple se asignó una herramienta a cada repositorio:

| Repositorio | Lenguaje | Herramienta de verificación | Configuración | Dónde se ejecuta |
| :--- | :--- | :--- | :--- | :--- |
| `backend` | C# (.NET 9) | `dotnet format --verify-no-changes` | Reglas de formato por defecto del SDK de .NET; `Nullable` habilitado en el proyecto | Job **Lint** de `ci-backend.yml` en cada *push* y *pull request* |
| `frontend` | JavaScript y Vue 3 | ESLint 8.57 con `plugin:vue/vue3-essential` | `.eslintrc.cjs` y script `npm run lint:ci` | Workflow `ci.yml` propuesto en la rama `feature/av2-ci` (pendiente de fusión) y ejecución local |
| `mobile` | Dart (Flutter) | `flutter analyze` con `flutter_lints` 6.0 | `analysis_options.yaml` | Workflow `ci.yml` propuesto en la rama `feature/av2-ci` (pendiente de fusión) |
| `landing-page` | HTML, CSS y JavaScript | Ninguna | No aplica | No aplica |

**Resultado en el frontend web.** El script `lint` que existía en `package.json` no podía ejecutarse, porque ESLint no figuraba entre las dependencias ni había un archivo de configuración. El equipo agregó ESLint 8.57.1, `eslint-plugin-vue` 9.33.0, el archivo `.eslintrc.cjs` y el script `lint:ci`, que verifica sin modificar los archivos (el script `lint` anterior usa `--fix`). La primera ejecución sobre el código del repositorio analizó **205 archivos** y reportó **25 errores y 0 advertencias**.

```text
$ npm run lint:ci
205 archivos analizados · 25 errores · 0 advertencias
```

| Regla de ESLint | Errores | Archivos principales | Interpretación |
| :--- | :---: | :--- | :--- |
| `vue/no-mutating-props` | 15 | `HotelForm.vue` (9), `RoomForm.vue` (6) | Los formularios modifican directamente una *prop* recibida del componente padre. Rompe el flujo de datos de un solo sentido de Vue y debe resolverse con `v-model` sobre una copia local o con eventos `update:`. |
| `no-unused-vars` | 9 | `problem-details.js` (5), `GuestHotels.vue`, `search-availability.query.js`, `booking.entity.js`, `mfa.assembler.js` | Variables o importaciones sin uso. No afectan el comportamiento, pero aumentan el ruido del código. |
| `no-useless-escape` | 1 | `account-rules.js` | Escape innecesario dentro de una expresión regular de validación de contraseña. |

Para este avance se prepararon, sin integrar todavía, las correcciones de 10 de los 25 errores: se retiraron cuatro importaciones usadas solo en comentarios de tipos, se eliminó un escape innecesario en la expresión regular de nombres, se configuró `ignoreRestSiblings` para el patrón que descarta miembros conocidos de la respuesta de error y se documentó el parámetro de la función de detalle de hotel que aún no se usa. Quedan 15 errores de `vue/no-mutating-props`, que requieren refactorizar los dos formularios. El paso de lint del workflow propuesto para el frontend está configurado con `continue-on-error`. Mientras estos 25 errores estén abiertos, el pipeline los muestra en cada ejecución sin bloquear la integración. Una vez corregidos, la opción se retira para que el lint sea obligatorio.

**Resultado en el backend, el móvil y la landing page.**

- En el **backend**, la verificación de formato forma parte del job *Lint* de `ci-backend.yml`, y el commit `09c2fae` (`style: apply dotnet format whitespace rules`) normalizó el código del repositorio para que el job pasara. Además, el job de compilación usa `--warnaserror`, de modo que cualquier advertencia del compilador detiene el pipeline.
- En la aplicación **móvil**, `analysis_options.yaml` incluye el conjunto `flutter_lints` y solo desactiva la regla `prefer_const_constructors`.
- En la **landing page** no existe ningún linter ni formateador configurado. Se registra como una brecha de verificación y se propone incorporar ESLint con la misma configuración base del frontend.

> **Limitación de esta medición:** el equipo donde se redactó el informe no tiene instalados el SDK de .NET ni el de Flutter, por lo que `dotnet format` y `flutter analyze` no se ejecutaron localmente en esta ocasión. Su resultado queda en el historial de GitHub Actions de cada repositorio, y el de ESLint es el único presentado con números propios.

#### 6.2.1.2. Code Quality & Code Security

La calidad y la seguridad del código se evaluaron con **SonarQube Community Build 26.11**, una de las herramientas que propone el enunciado junto con ESLint y Checkmarx. Se eligió SonarQube porque mide en un solo análisis complejidad, duplicación, mantenibilidad, cobertura y vulnerabilidades, y porque analiza C#, JavaScript, HTML y CSS, los lenguajes del backend, del frontend y de la landing page. ESLint solo cubre JavaScript y no mide duplicación ni cobertura, y Checkmarx requiere licencia. SonarQube se ejecutó en un contenedor Docker local el 10/11/2026 sobre la rama `develop` de cada repositorio. En el backend, el análisis incluyó la ejecución de las tres suites de pruebas con `coverlet` para medir la cobertura.

SonarQube no analiza Dart, por lo que la aplicación móvil se verificó con `flutter analyze` y el conjunto de reglas `flutter_lints`: el análisis terminó sin observaciones (*No issues found*).

**Calidad del código.**

| Métrica | `backend` (C#) | `frontend` (Vue) | `landing-page` |
| :--- | :---: | :---: | :---: |
| Líneas de código | 15 654 | 13 986 | 2 795 |
| Complejidad ciclomática | 3 493 | 2 304 | 285 |
| Complejidad cognitiva | 1 333 | 1 044 | 208 |
| Duplicación | 0,4 % | 1,2 % | 20,4 % |
| Cobertura de pruebas | 30,3 % | 0 % | 0 % |
| Mantenibilidad (observaciones / calificación) | 13 / A | 2 / A | 4 / A |
| Confiabilidad (observaciones / calificación) | 18 / C | 27 / C | 5 / C |
| Seguridad (observaciones / calificación) | 5 / E | 0 / A | 0 / A |
| *Quality gate* | Aprobado | Aprobado | Aprobado |

![Resumen de SonarQube del backend](assets/chapter-6/static-analysis/sonarqube-backend.png)

![Resumen de SonarQube del frontend](assets/chapter-6/static-analysis/sonarqube-frontend.png)

![Resumen de SonarQube de la landing page](assets/chapter-6/static-analysis/sonarqube-landing.png)

**Interpretación de los resultados de calidad.**

- **Mantenibilidad (A en los tres repositorios).** La deuda técnica es baja. En el backend, las 13 observaciones son sugerencias de Roslyn, como declarar estáticos los métodos que no usan datos de instancia o generar las expresiones regulares en tiempo de compilación.
- **Duplicación.** El backend (0,4 %) y el frontend (1,2 %) tienen poca duplicación. El 20,4 % de la landing page proviene de los archivos de textos `src/i18n/locales/es.js` y `en.js`, que repiten la misma estructura en dos idiomas (299 líneas cada uno), y de `stories.js`; no es lógica duplicada.
- **Confiabilidad (C).** En el frontend, 15 de las 27 observaciones corresponden a `HotelForm.vue` y `RoomForm.vue`, que modifican directamente una *prop* recibida del componente padre. Es el mismo hallazgo que reporta ESLint con `vue/no-mutating-props` (6.2.1.1), por lo que ambas herramientas coinciden. Las demás son cuatro expresiones regulares con riesgo de *backtracking*, tres etiquetas de formulario sin asociar a su campo (accesibilidad) y dos comparaciones que siempre son falsas. En el backend, 16 de las 18 observaciones (regla S6964) señalan propiedades de tipo valor en los recursos de entrada de los controladores que deberían ser anulables o requeridas, para evitar que un campo omitido se reciba con su valor por defecto. En la landing page, cuatro corresponden a encabezados vacíos en `index.html` que el JavaScript llena al cargar la página.
- **Cobertura.** El 30,3 % del backend proviene de sus 266 pruebas (6.1). El frontend y la landing page no tienen pruebas unitarias, por lo que su cobertura es 0 %. La prueba de integración del frontend descrita en 6.1.2 se ejecuta contra el backend real y no se mide como cobertura.

**Seguridad del código.**

SonarQube reportó cinco observaciones de seguridad en el backend, que el equipo revisó una por una en el código:

| Regla | Archivo | Severidad | Análisis del equipo |
| :--- | :--- | :---: | :--- |
| S6703 y S2068: contraseña en el código | `AppDbContextFactory.cs` | Bloqueante | Es la contraseña de la base local de Docker (`smartstay_dev`), usada solo como respaldo cuando `dotnet ef` genera migraciones. Producción toma la cadena de conexión de una variable de entorno. Se debe retirar del código y exigir la variable. |
| S4790: algoritmo de hash débil | `PwnedPasswordsChecker.cs` | Alta | Falso positivo: la API de Have I Been Pwned exige SHA-1 para su modelo de k-anonimato, y solo se envían los cinco primeros caracteres del hash. Las contraseñas se almacenan con BCrypt. |
| S4790: algoritmo de hash débil | `CloudinarySignature.cs` | Alta | SHA-1 es el algoritmo de firma por defecto de la API de Cloudinary. Se puede migrar a SHA-256 desde la configuración de la cuenta. |
| S6444: expresión regular sin tiempo límite | `DemoRequest.cs` | Baja | El patrón `\s+` no tiene *backtracking* catastrófico, pero conviene fijar un tiempo límite. |

**Inyección SQL y XSS.** La edición Community de SonarQube no ejecuta el análisis de flujo de datos que detecta inyecciones SQL y XSS, y así lo advierte en su resumen. Por eso el equipo revisó manualmente los puntos donde podrían ocurrir:

- **Inyección SQL.** El backend accede a MySQL con Entity Framework Core, que parametriza las consultas. Solo tres lugares escriben SQL a mano, y los tres son seguros: `EmployeeCodeGenerator` usa una sentencia constante sin datos del usuario, y `OutboxEmailDispatcher` y `RoomRepository` usan `SqlQuery` y `FromSqlInterpolated` con cadenas interpoladas, que EF Core convierte en parámetros.
- **XSS.** El frontend y la landing page no usan `v-html`, `innerHTML` ni `insertAdjacentHTML`. Vue escapa por defecto todo el texto que muestra, y el código documenta que no se renderiza HTML recibido de la API.

**Seguridad de las dependencias.** Se ejecutó `npm audit` el 09/11/2026 sobre los dos repositorios JavaScript:

| Repositorio | Dependencias analizadas | Vulnerabilidades altas | Vulnerabilidades moderadas | Vulnerabilidades críticas | Corrección disponible |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `frontend` | 288 | 18 | 1 | 0 | Sí, para todas |
| `landing-page` | 79 | 2 | 0 | 0 | Sí, para todas |

En el frontend, los paquetes afectados incluyen `axios`, `follow-redirects`, `form-data`, `@vue/server-renderer` y la familia `@intlify`. En la landing page, `vite` y `source-map-js`. Ninguna es crítica y todas tienen versión corregida. Se ejecutó `npm audit fix` en ambos repositorios, sin integrar todavía: el resultado fue **0 vulnerabilidades** en el frontend y en la landing page, y `npm run build` sigue compilando en los dos.

En el **backend** el control ya está automatizado: el job *Dependency audit* de `ci-backend.yml` ejecuta `dotnet list package --vulnerable --include-transitive` y falla si encuentra paquetes vulnerables. El commit `f875916` (`fix(deps): patch vulnerable packages and drop unused sqlite provider`) corrigió los paquetes que ese control detectó y eliminó un proveedor de SQLite sin uso.

El 10/11/2026 el mismo control bloqueó el *pull request* #14 del backend: detectó seis avisos publicados después de la última integración en `MySqlConnector` 2.4.0, `System.Security.Cryptography.Pkcs` 10.0.0 y `System.Security.Cryptography.Xml` 9.0.20. El equipo fijó las versiones corregidas (2.6.1, 10.0.13 y 9.0.21) y el *pull request* pasó el control antes de integrarse.

**Higiene de secretos.** Los repositorios publican únicamente archivos `.env.example` con nombres de variables y sin valores reales, `.env` figura en el `.gitignore` de `backend`, `frontend` y `landing-page` (el de `mobile` no lo ignoraba y se corrigió en el directorio de trabajo, pendiente de integrar), y el `render.yaml` del backend declara los secretos con `sync: false`, de modo que Render los solicita al crear el servicio y no se versionan.

**Acciones derivadas.** Retirar la contraseña de respaldo de `AppDbContextFactory`, marcar como requeridas o anulables las propiedades señaladas por S6964, corregir las mutaciones de *props* en los dos formularios del frontend y fijar un tiempo límite en las expresiones regulares. La aplicación de estas correcciones se registrará en la siguiente entrega.

### 6.2.2. Reviews

Las revisiones complementan el análisis automático de 6.2.1: antes de integrar un cambio, otro integrante revisa el código en un *pull request* sobre `develop` o `main`, siguiendo GitFlow. La tabla resume el estado real de los *pull requests* de cada repositorio al 10/11/2026, consultado con la API de GitHub:

| Repositorio | Pull requests | Fusionados | Cerrados sin fusionar | Abiertos | Con al menos una revisión registrada |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `backend` | 15 | 14 | 1 | 0 | 1 |
| `frontend` | 6 | 6 | 0 | 0 | 0 |
| `mobile` | 1 | 1 | 0 | 0 | 0 |
| `landing-page` | 4 | 4 | 0 | 0 | 0 |
| `Report` | 2 | 1 | 1 | 0 | 0 |

**Reglas de protección de ramas.** El repositorio `backend` tiene activo el *ruleset* «Protect main and develop», que obliga a revisar antes de integrar en `main` y `develop`:

| Regla | Efecto |
| :--- | :--- |
| *Pull request* obligatorio | No se puede integrar con un *push* directo; todo cambio entra por un *pull request*. |
| 1 aprobación requerida | Otro integrante debe aprobar el *pull request*; el autor no puede aprobar el suyo. |
| *Checks* requeridos | Los trabajos `Lint`, `Dependency audit` y `Build & test` de `ci-backend.yml` deben terminar en verde. |
| Sin *force push* ni borrado | La historia de `main` y `develop` no se puede reescribir ni eliminar. |

**Ejemplo de revisión registrada.** El *pull request* #13 del backend (`ci: deploy to render only after ci checks pass on main`) fue aprobado por Alejandro Galindo antes de integrarse en `develop`, con los tres *checks* de CI en verde.

**Hallazgos de la revisión.**

1. Los *pull requests* se usan de forma consistente para integrar `develop` en `main` (`chore(release): merge develop into main`), pero la revisión entre pares dentro de GitHub es escasa: solo uno de los 28 *pull requests* tiene una revisión registrada. Gran parte de la revisión ocurrió en las reuniones del equipo y no quedó como evidencia en la plataforma.
2. Solo el backend exige revisión: `frontend`, `mobile`, `landing-page` y `Report` no tienen reglas de protección, por lo que un cambio puede integrarse sin que nadie lo apruebe.
3. **Acción correctiva acordada:** extender el *ruleset* del backend a los otros cuatro repositorios, para que toda integración en `develop` y `main` requiera la aprobación de otro integrante y quede registrada en GitHub.

---

<div style="page-break-after: always;"></div>

## 6.3. Validation Interviews

Las entrevistas de validación comprueban con usuarios de los segmentos objetivo si el Landing Page y las aplicaciones permiten completar sus tareas. A diferencia de las entrevistas del Capítulo II, que buscaban entender el problema, estas se realizan con el producto funcionando y miden si las soluciones construidas lo resuelven.

### 6.3.1. Diseño de Entrevistas

**Elementos incluidos en la sesión.** Cada sesión se realiza con el producto desplegado, no con prototipos, para que la evidencia corresponda a lo que el usuario realmente recibirá:

| Elemento | URL |
| :--- | :--- |
| Landing Page | https://smartstay-movildev-landing.vercel.app/ |
| Aplicación web (administrador y huésped) | https://smartstay-movildev-web.vercel.app |
| Aplicación móvil (huésped y staff) | APK de la última versión publicada en el repositorio `mobile` |
| Documentación de la API | https://smartstay-movildev-api.onrender.com/scalar/ |

**Segmento 1: Staff operativo y administradores de hoteles.** Participan de 3 a 5 personas que administren o trabajen en un hotel boutique o pequeño. Los *user flows* a evaluar son:

| # | Tarea | Producto | User Story relacionada |
| :-: | :--- | :--- | :--- |
| 1 | Iniciar sesión como staff con segundo factor de autenticación | Web y móvil | US-02, US-52 |
| 2 | Registrar el hotel y configurar tipos de habitación, habitaciones y precios | Web | US-53 |
| 3 | Cambiar el estado de una habitación a mantenimiento y volverla a disponible | Web | US-06 |
| 4 | Revisar las reservas del día y cancelar una reserva sin pago | Web | US-07 |
| 5 | Crear un usuario de recepción y asignarle su rol | Web | US-03 |
| 6 | Solicitar una demostración desde la landing page | Landing | US-27 |

**Segmento 2: Huéspedes de hoteles boutique.** Participan de 3 a 5 personas que hayan reservado un alojamiento en los últimos doce meses. Los *user flows* a evaluar son:

| # | Tarea | Producto | User Story relacionada |
| :-: | :--- | :--- | :--- |
| 1 | Crear una cuenta y confirmar el correo | Web y móvil | US-01 |
| 2 | Recuperar la contraseña por correo | Web y móvil | US-04 |
| 3 | Buscar una habitación disponible por fechas y reservarla | Web y móvil | US-51 |
| 4 | Pagar la reserva con tarjeta y consultar su estado | Móvil | US-51 |
| 5 | Cancelar una reserva | Móvil | US-07 |
| 6 | Encontrar información de la empresa y testimonios en la landing page | Landing | US-24, US-26, US-28 |

**Guion de la sesión.** Cada sesión dura aproximadamente 30 minutos y se registra en video con el consentimiento expreso del entrevistado:

1. **Apertura (3 min):** el entrevistador explica que se evalúa el producto y no a la persona, y solicita el consentimiento para grabar.
2. **Perfil (3 min):** nombre, edad, distrito, frecuencia de viaje o rol en el hotel, y dispositivos que usa.
3. **Tareas guiadas (15 min):** el entrevistado realiza las tareas de su segmento, pensando en voz alta. El entrevistador no ayuda salvo bloqueo total. En cada tarea se anota si la completó, cuánto tardó y los errores que cometió.
4. **Preguntas de cierre (6 min):** ¿qué fue lo más difícil?, ¿qué esperabas que ocurriera y no ocurrió?, ¿qué cambiarías?, ¿lo usarías en tu día a día?
5. **Cierre (3 min):** el entrevistado califica de 1 a 5 la facilidad de uso y puede añadir comentarios libres.

**Métricas por tarea:** tasa de finalización sin ayuda, tiempo en completarla y número de errores. Los hallazgos se clasifican con la escala de severidad del formato de evaluación heurística de 6.3.3.

### 6.3.2. Registro de Entrevistas

> **Pendiente:** al momento de este avance el equipo no ha realizado las entrevistas de validación con usuarios de los segmentos objetivo, por lo que no se presentan registros. Para cada entrevista realizada se completará la siguiente ficha, con el video grabado, un cuadro del video y un resumen de las apreciaciones del entrevistado.

| Campo | Contenido a registrar |
| :--- | :--- |
| Segmento | Staff operativo / Huésped |
| Entrevistado | Apellidos y nombres, edad y distrito |
| Video | URL del video en Microsoft Stream, minuto de inicio de la entrevista y duración |
| Captura | Cuadro representativo del video |
| Tareas realizadas | Tarea, ¿completada sin ayuda?, tiempo y errores |
| Resumen | Apreciaciones principales del entrevistado sobre las tareas asignadas |

### 6.3.3. Evaluaciones según heurísticas

Como todavía no hay sesiones con usuarios (6.3.2), el equipo realizó una **inspección heurística de experto** de la aplicación web desplegada, con el formato **UX Heuristics & Principles Evaluation** del Anexo D del enunciado. Esta evaluación se hizo el 09/11/2026 con una cuenta de prueba de huésped, en un navegador de escritorio (1568 × 900) y en un ancho móvil de 390 px. No sustituye a las evaluaciones con usuarios de los segmentos objetivo, que se agregarán cuando se realicen las entrevistas.

| | |
| :--- | :--- |
| **CARRERA** | Ingeniería de Software |
| **CURSO** | Diseño de Experimentos de Ingeniería de Software |
| **NRC** | 9097 |
| **PROFESOR** | Julio Manuel Noriega Melendez |
| **AUDITOR** | SmartStay Team (inspección de experto, sin participantes externos) |
| **CLIENTE(S)** | No aplica: no hubo sesión con usuarios |
| **SITE o APP A EVALUAR** | SmartStay Web (portal del huésped): https://smartstay-movildev-web.vercel.app |

**Tareas evaluadas**

1. Revisar el panel de inicio del huésped.
2. Explorar los hoteles y buscar uno por ciudad o nombre.
3. Explorar las habitaciones y filtrarlas por tipo.
4. Abrir el detalle de una habitación.
5. Iniciar la búsqueda de fechas para reservar (sin confirmar la reserva).
6. Consultar «Mis reservas» y «Clima de mi habitación».

**No incluidas en esta versión:** confirmar y pagar una reserva, cancelarla, el panel del administrador y del personal, y la aplicación móvil. No se confirmaron reservas para no crear datos en el entorno de producción.

**Escala de severidad:** 1 = problema superficial; 2 = problema menor; 3 = problema mayor; 4 = problema muy grave.

**Tabla resumen**

| # | Problema | Severidad | Heurística / principio violado |
| :-: | :--- | :-: | :--- |
| 1 | Un hotel de prueba («Hostal Prueba Moyobamba», con precio S/ 0,00 y descripción «Hostal de prueba») aparece en el listado que ve el huésped | 3 | Usability: Correspondencia entre el sistema y el mundo real |
| 2 | Las tarjetas de habitación no indican a qué hotel pertenecen | 3 | Usability: Reconocimiento en lugar de recuerdo |
| 3 | Después de elegir una habitación, el formulario «Reserva una habitación» no muestra cuál fue elegida y vuelve a pedir el hotel | 3 | Usability: Visibilidad del estado del sistema |
| 4 | El login web tiene contraste insuficiente entre texto y fondo, atributos `aria-*` que no coinciden con sus roles y no tiene un elemento `main` | 3 | Inclusive Design: Perceptible y operable con tecnologías de apoyo |
| 5 | El filtro «Filtrar por tipo» muestra el campo vacío y su etiqueta queda debajo del control | 2 | Usability: Consistencia y estándares |
| 6 | El buscador de hoteles solo tiene un *placeholder*; el icono de búsqueda queda separado y sobre el campo, sin etiqueta visible | 2 | Usability: Consistencia y estándares; Inclusive Design: Etiquetas claras |
| 7 | Las habitaciones visibles no tienen foto y solo muestran un icono de imagen; una tarjeta de hotel muestra una captura de documento en lugar de una foto | 2 | Usability: Diseño estético y minimalista |
| 8 | En móvil, el título «Nuestros hoteles» y su subtítulo quedan desplazados respecto del buscador y de las tarjetas | 1 | Usability: Consistencia y estándares |
| 9 | La página de inicio de sesión no tiene `meta description` y su `robots.txt` devuelve la página principal | 2 | Information Architecture: Descubrimiento y rotulado |

**Aspectos positivos observados:** las pantallas vacías («Sin viajes programados», «No tienes reservas activas», «Todavía no tienes una estadía activa») explican qué pasa y ofrecen una acción; el detalle de la habitación muestra la política de cancelación antes de reservar; la navegación superior es coherente entre pantallas y el sitio se adapta al ancho móvil sin desplazamiento horizontal.

**Detalle de los problemas**

**Problema 1 (severidad 3).** *Tarea 2.* El listado de hoteles incluye un registro creado para validar el alta de hoteles. El huésped ve un hotel con precio S/ 0,00 que no puede reservar con sentido. *Recomendación:* ocultar los hoteles de prueba al huésped, por ejemplo con un indicador de visibilidad en el hotel, y limpiar los datos de demostración del entorno de producción.

![Listado de hoteles](assets/chapter-6/heuristic-review/guest-hotels.jpg)

**Problema 2 (severidad 3).** *Tarea 3.* Cada tarjeta muestra tipo, número, descripción, comodidades y precio, pero no el hotel. Con varios hoteles, el huésped no sabe dónde está la habitación 101. *Recomendación:* incluir el nombre del hotel y la ciudad en cada tarjeta y permitir filtrar por hotel.

![Listado de habitaciones](assets/chapter-6/heuristic-review/guest-rooms.jpg)

**Problema 3 (severidad 3).** *Tareas 4 y 5.* Desde el detalle de la habitación 101, el botón «Buscar fechas y reservar» lleva a un formulario que pide hotel, llegada y salida, y no repite qué habitación se está reservando. La habitación elegida solo se conserva en la dirección de la página (parámetro `roomId`). *Recomendación:* mostrar un resumen de la habitación elegida (tipo, número, hotel, precio por noche) en la parte superior del formulario.

![Detalle de la habitación](assets/chapter-6/heuristic-review/guest-room-detail.jpg)

![Formulario de búsqueda de fechas](assets/chapter-6/heuristic-review/guest-booking-search.jpg)

**Problema 4 (severidad 3).** *Acceso a la aplicación.* La medición con Lighthouse del 09/11/2026 (sección 7.4.2) dio 88 en accesibilidad para el login: contraste insuficiente entre texto y fondo, atributos `aria-*` que no coinciden con sus roles y ausencia de un elemento de referencia `main`. *Recomendación:* ajustar los colores para alcanzar la relación de contraste 4.5:1, corregir los roles y envolver el contenido en `main`.

**Problemas 5 y 6 (severidad 2).** *Tareas 2 y 3.* El filtro por tipo muestra un campo vacío y su etiqueta aparece debajo; el buscador de hoteles no tiene etiqueta visible. *Recomendación:* etiquetas sobre los controles, valor inicial «Todos los tipos» y el icono de búsqueda dentro del campo.

**Problema 7 (severidad 2).** *Tareas 2 y 3.* Las habitaciones visibles no tienen foto y una de las tarjetas de hotel muestra una imagen que parece una captura de un documento. *Recomendación:* cargar fotos reales de hoteles y habitaciones y definir un formato mínimo de imagen en el alta.

**Problema 8 (severidad 1).** *Tarea 2, en móvil.* El título de la lista de hoteles queda con un margen izquierdo mayor que el resto del contenido.

![Hoteles en móvil](assets/chapter-6/heuristic-review/guest-hotels-mobile.jpg)

**Problema 9 (severidad 2).** *Acceso a la aplicación.* Lighthouse reportó 83 en SEO para el login por falta de `meta description` y porque `/robots.txt` devuelve `index.html`, debido a la regla de reescritura de `vercel.json`. *Recomendación:* añadir la `meta description` y servir un `robots.txt` válido como archivo estático.

**Pantallas evaluadas**

![Panel de inicio del huésped](assets/chapter-6/heuristic-review/guest-dashboard.jpg)

![Panel de inicio en móvil](assets/chapter-6/heuristic-review/guest-dashboard-mobile.jpg)

![Mis reservas sin reservas](assets/chapter-6/heuristic-review/guest-bookings-empty.jpg)

![Clima de mi habitación sin estadía activa](assets/chapter-6/heuristic-review/guest-room-climate-empty.jpg)

> **Pendiente:** la misma evaluación con el panel de administrador y personal, la aplicación móvil y las sesiones con usuarios de 6.3.2.

**Seguimiento de los hallazgos.** La evaluación anterior registra el estado del producto al 09/11/2026 y no se modifica. Esta tabla registra las correcciones posteriores.

| # | Hallazgo | Severidad | Corrección | Commit | Estado |
| :-: | :--- | :-: | :--- | :-: | :--- |
| 4 | Accesibilidad del login | 3 | El campo de contraseña ya no declara un menú emergente que no existe (`aria-expanded`, `aria-haspopup`) y los enlaces usan naranja 700, con contraste de 5.2:1 | `fb13fb7` (`frontend`) | Corregido el 01/12/2026: Lighthouse móvil en producción pasó de 90 a **100** en accesibilidad |
| 9 | SEO del login | 2 | `meta description` en la aplicación y `robots.txt` servido como archivo estático | `fb13fb7` (`frontend`) | Corregido el 01/12/2026: Lighthouse móvil en producción pasó de 83 a **100** en SEO |
| 2 | Las habitaciones no indican su hotel | 3 | Cada tarjeta muestra el hotel y la ciudad, y se puede filtrar por hotel; la tarjeta de un hotel abre sus habitaciones | `921da78` (`frontend`) | Corregido el 01/12/2026 |
| 3 | El formulario de reserva no muestra la habitación elegida | 3 | Aviso «Reservando la habitación 101 de Casa Ungurahui Hotel Boutique» sobre el formulario | `921da78` (`frontend`) | Corregido el 01/12/2026 |
| 5 | Filtro por tipo vacío y con la etiqueta debajo | 2 | Etiqueta sobre el campo y «Todos los tipos» como valor inicial | `921da78` (`frontend`) | Corregido el 01/12/2026 |
| 6 | Buscador de hoteles sin etiqueta y con el ícono fuera | 2 | Etiqueta visible e ícono dentro del campo | `921da78` (`frontend`) | Corregido el 01/12/2026 |
| 7 | Habitaciones sin foto; un hotel con una captura de documento como foto | 2 | Cada habitación muestra una foto referencial de su tipo (Simple, Doble, Matrimonial, Suite y Bungalow), rotulada «Foto referencial», y la imagen de respaldo de los hoteles ya no se deforma | `921da78`, `2159f7a` (`frontend`) | Corregido en parte: las fotos de los hoteles las sube su administrador desde la aplicación |
| 8 | Título desalineado en móvil | 1 | El encabezado ocupa todo el ancho en móvil | `921da78` (`frontend`) | Corregido el 01/12/2026 |
| 1 | Hotel de prueba visible para el huésped | 3 | Eliminar el hotel de prueba desde el panel del administrador | — | Pendiente: es un dato de producción, no un cambio de código |

**Lighthouse con la sesión iniciada.** Para medir las pantallas internas, Lighthouse se ejecutó en modo móvil sobre la compilación de producción del frontend, con una sesión de huésped y la API local cargada con los datos de demostración del backend. Antes de las correcciones fallaban el contraste del texto naranja y de los avisos, el orden de los títulos, los nombres accesibles de dos controles, la proporción de las imágenes y un error en la consola en cada página (la API respondía 404 cuando el usuario no tenía foto de perfil).

| Pantalla | Rendimiento | Accesibilidad | Buenas prácticas | SEO |
| :--- | :-: | :-: | :-: | :-: |
| Inicio del huésped | 98 → 98 | 94 → **100** | 96 → **100** | 66 → **100** |
| Hoteles | 89 → 99 | 94 → **100** | 93 → **100** | 66 → **100** |
| Habitaciones | 97 → 98 | 92 → **100** | 96 → **100** | 66 → **100** |
| Detalle de habitación | — → 99 | — → **100** | — → **100** | — → **100** |
| Reservar | 99 → 99 | 96 → **100** | 96 → **100** | 66 → **100** |
| Mis reservas | 98 → 98 | 93 → **100** | 96 → **100** | 66 → **100** |
| Clima de mi habitación | 99 → 99 | 95 → **100** | 96 → **100** | 66 → **100** |

El detalle de habitación no tiene valor previo porque la primera medición usó un identificador inexistente. El 100 en buenas prácticas en producción depende de que la API responda 204 cuando el usuario no tiene foto de perfil (*pull requests* #16 y #17 del repositorio `backend`, integrados el 01/12/2026).

--- | :--- |
| Encabezado | Carrera, curso, NRC, profesores, auditor (SmartStay Team) y clientes que participan en la sesión |
| Site o app a evaluar | Landing Page, aplicación web y aplicación móvil de SmartStay |
| Tareas a evaluar | Las tareas de 6.3.1; quedan fuera del alcance los flujos del Sprint 3 aún no desplegados |
| Escala de severidad | 1 = problema superficial, 2 = problema menor, 3 = problema mayor, 4 = problema muy grave |
| Tabla resumen | Problema encontrado, severidad y heurística o principio violado (usabilidad, diseño inclusivo o arquitectura de información) |
| Detalle por problema | Tarea, descripción, evidencia en captura y recomendación |

---

<div style="page-break-after: always;"></div>

## 6.4. Auditoría de Experiencias de Usuario

La auditoría de experiencias de usuario es una evaluación cruzada entre grupos: SmartStay audita el producto de otro grupo y recibe la auditoría de un tercero sobre el suyo. Cada auditoría evalúa los productos desplegados con el formato de evaluación heurística del Anexo D del enunciado.

> **Pendiente:** 6.4.1 se completa con la información y el contenido de la auditoría del grupo auditado.

### 6.4.1. Auditoría realizada

#### 6.4.1.1. Información del grupo auditado

Se registrará el nombre de la startup auditada, el nombre de su producto, sus integrantes y las URL de los productos evaluados.

#### 6.4.1.2. Cronograma de auditoría realizada

Se registrará la fecha, la hora, la modalidad y los participantes de cada sesión de auditoría.

#### 6.4.1.3. Contenido de auditoría realizada

Se incluirá el formato de evaluación heurística completo con las tareas evaluadas, los problemas encontrados, su severidad y la heurística o principio violado.

### 6.4.2. Auditoría recibida

#### 6.4.2.1. Información del grupo auditor

| Campo | Contenido |
| :--- | :--- |
| Grupo auditor | `Por completar` |
| Producto del grupo auditor | `Por completar` |
| Integrantes | `Por completar` |
| Productos de SmartStay evaluados | Landing Page: https://smartstay-movildev-landing.vercel.app |

#### 6.4.2.2. Cronograma de auditoría recibida

| Fecha | Modalidad | Producto evaluado | Dispositivos |
| :-: | :--- | :--- | :--- |
| 01/12/2026 | Inspección del sitio en producción | Landing Page | Navegador de escritorio (1366 × 800) y móvil (390 × 844) |

#### 6.4.2.3. Contenido de auditoría recibida

| | |
| :--- | :--- |
| **CARRERA** | Ingeniería de Software |
| **CURSO** | Diseño de Experimentos de Ingeniería de Software |
| **NRC** | 9097 |
| **PROFESORES** | Julio Manuel Noriega Melendez |
| **AUDITOR** | `Por completar` |
| **CLIENTE(S)** | `Por completar` |
| **SITE o APP A EVALUAR** | SmartStay Landing Page: https://smartstay-movildev-landing.vercel.app |

**Tareas a evaluar**

El alcance de esta evaluación incluye la revisión de la usabilidad de las siguientes tareas:

1. Entender la propuesta de valor desde el hero y elegir un perfil (administrador o huésped).
2. Revisar los beneficios operativos y el retorno de inversión.
3. Consultar los casos de éxito y filtrarlos por tipo de alojamiento.
4. Comparar los planes y sus precios.
5. Solicitar una demostración (se validó el formulario sin enviarlo).
6. Descargar la aplicación.
7. Navegar la página en un celular, incluido el pie de página.

No están incluidas en esta versión de la evaluación las siguientes tareas:

1. Agendar la demostración en el calendario después de enviar el formulario.
2. Iniciar sesión o crear una cuenta en la aplicación web (evaluada en 6.3.3).
3. La aplicación móvil.

**Escala de severidad**

| Nivel | Descripción |
| :-: | :--- |
| 1 | Problema superficial: puede ser fácilmente superado por el usuario u ocurre con muy poca frecuencia. No necesita ser arreglado a no ser que exista disponibilidad de tiempo. |
| 2 | Problema menor: puede ocurrir un poco más frecuentemente o es un poco más difícil de superar para el usuario. Se le debería asignar una prioridad baja resolverlo de cara al siguiente *release*. |
| 3 | Problema mayor: ocurre frecuentemente o los usuarios no son capaces de resolverlos. Es importante que sean corregidos y se les debe asignar una prioridad alta. |
| 4 | Problema muy grave: un error de gran impacto que impide al usuario continuar con el uso de la herramienta. Es imperativo que sea corregido antes del lanzamiento. |

**Tabla resumen**

| # | Problema | Escala de severidad | Heurística / principio violado(a) |
| :-: | :--- | :-: | :--- |
| 1 | El botón «Descargar la app» se presenta como una acción disponible, pero solo muestra el aviso «Próximamente» | 2 | Usability: Correspondencia entre el sistema y el mundo real |
| 2 | El formulario de demostración exige ocho campos, incluidos «Cargo» y «¿Cómo nos conociste?» | 2 | Usability: Flexibilidad y eficiencia de uso |
| 3 | Las cifras de ROI (−40 %, +15 %, +20 %) se muestran como resultados; que son metas solo se aclara en una nota de letra pequeña | 2 | Information Architecture: Is it credible? |
| 4 | La sección «Resultados que puedes esperar» muestra cuatro casos ilustrativos, no clientes reales | 1 | Information Architecture: Is it credible? |
| 5 | En el celular, los enlaces del pie de página miden 19 px de alto, por debajo del mínimo de 24 px para tocarlos | 1 | Inclusive Design: Proporciona experiencias comparables |
| 6 | En el equipo fundador, un integrante aparece con sus iniciales y los demás con foto | 1 | Usability: Consistencia y estándares |

**Descripción de problemas**

**PROBLEMA #1: El botón «Descargar la app» no descarga nada**

Severidad: 2

Heurística violada: Usability - Correspondencia entre el sistema y el mundo real

*Problema:* en «¿Listo para dar el siguiente paso?», el botón «Descargar la app» tiene el mismo peso que «Solicitar demo» y «Contactar a ventas». Al pulsarlo no se descarga nada: aparece el aviso «Próximamente: la app de SmartStay para huéspedes estará disponible en Android e iOS». En el perfil de huésped es el botón principal.

![Aviso al pulsar «Descargar la app»](assets/chapter-6/ux-audit/landing-profile-roi.jpg)

*Recomendación:* mientras la app no esté publicada, rotular el botón como «App próximamente» o reemplazarlo por «Avísame cuando esté disponible».

**PROBLEMA #2: El formulario de demostración pide más datos de los necesarios**

Severidad: 2

Heurística violada: Usability - Flexibilidad y eficiencia de uso

*Problema:* para pedir una demostración hay que completar nombre, apellido, nombre del hotel, cargo, correo, tipo de alojamiento, número de habitaciones y «¿Cómo nos conociste?». Los mensajes de error son claros, pero ocho campos obligatorios alargan el primer contacto y algunos (cargo, origen) no son necesarios para agendar la llamada.

![Formulario de demostración con los campos obligatorios vacíos](assets/chapter-6/ux-audit/landing-demo-form-errors.jpg)

*Recomendación:* dejar como obligatorios solo nombre, correo y nombre del hotel, y pedir el resto durante la llamada o como opcional.

**PROBLEMA #3: Las metas de ROI parecen resultados**

Severidad: 2

Heurística violada: Information Architecture - Is it credible?

*Problema:* el bloque «Retorno de inversión (ROI)» muestra «−40 %», «+15 %» y «+20 %» en letra grande, como resultados obtenidos. Solo la nota inferior, en letra pequeña, aclara que son metas de las hipótesis Lean UX. Un administrador que lee rápido se queda con la cifra.

*Recomendación:* añadir la palabra «Meta» junto a cada cifra o titular el bloque «Lo que buscamos lograr».

**PROBLEMA #4: Los casos de éxito son ilustrativos**

Severidad: 1

Heurística violada: Information Architecture - Is it credible?

*Problema:* la sección se titula «Resultados que puedes esperar», pero los cuatro casos llevan la etiqueta «Caso ilustrativo». La etiqueta es honesta, aunque el título promete más de lo que la sección muestra.

![Casos de éxito con la etiqueta «Caso ilustrativo»](assets/chapter-6/ux-audit/landing-stories.jpg)

*Recomendación:* titular la sección «Cómo se aplica SmartStay» hasta publicar el primer caso real autorizado.

**PROBLEMA #5: Enlaces pequeños en el pie de página móvil**

Severidad: 1

Heurística violada: Inclusive Design - Proporciona experiencias comparables

*Problema:* en un celular de 390 px de ancho, los enlaces del pie («Para ti», «Producto», «Precios», «Iniciar sesión», etc.) miden 19 px de alto. Las pautas WCAG 2.2 (criterio 2.5.8) piden un área táctil de al menos 24 × 24 px, por lo que es fácil tocar el enlace equivocado.

![Pie de página en móvil](assets/chapter-6/ux-audit/landing-footer-mobile.jpg)

*Recomendación:* aumentar el relleno vertical de los enlaces del pie hasta al menos 24 px de alto.

**PROBLEMA #6: Fotos inconsistentes en el equipo fundador**

Severidad: 1

Heurística violada: Usability - Consistencia y estándares

*Problema:* cuatro integrantes aparecen con foto y uno con un círculo con sus iniciales.

*Recomendación:* usar foto para todos los integrantes o iniciales para todos.

**Aspectos positivos observados:** el hero se entiende en una lectura y ofrece dos caminos claros (administrador u huésped); la página cambia entre español e inglés sin recargar; el formulario explica qué campo falta; todas las imágenes tienen texto alternativo; no hay desplazamiento horizontal en el celular; y el contenido principal aparece en 2.33 s en un celular simulado (E-01, 8.4.1).

![Primera vista en móvil](assets/chapter-6/ux-audit/landing-mobile-top.jpg)

#### 6.4.2.4. Resumen de modificaciones para subsanar hallazgos

| # | Hallazgo | Severidad | Cambio propuesto | Commit | Estado |
| :-: | :--- | :-: | :--- | :-: | :--- |
| 1 | «Descargar la app» sin app | 2 | Se publicó el APK de la app móvil como *release* `v1.0.0` del repositorio `mobile` y el botón descarga el último *release* | `e552953` (`landing-page`) | Corregido el 01/12/2026 |
| 2 | Ocho campos obligatorios en la demo | 2 | Solo nombre, correo y hotel obligatorios | — | Pendiente: la base de datos exige esos campos, por lo que el cambio necesita una migración; se programa para el siguiente *release* |
| 3 | Metas de ROI como resultados | 2 | Título «nuestras metas» y «Meta:» delante de cada cifra | `e552953` (`landing-page`) | Corregido el 01/12/2026 |
| 4 | Casos ilustrativos | 1 | La sección se titula «Cómo se aplica SmartStay» y el subtítulo indica que los casos son ilustrativos | `e552953` (`landing-page`) | Corregido el 01/12/2026 |
| 5 | Enlaces pequeños en el pie móvil | 1 | Los enlaces del pie miden 28 px de alto | `e552953` (`landing-page`) | Corregido el 01/12/2026 |
| 6 | Fotos inconsistentes del equipo | 1 | Foto del integrante faltante | `Por completar` | Pendiente: falta la foto |

Las correcciones se desplegaron en producción el 01/12/2026 y se verificaron en el sitio publicado. Después de los cambios, el LCP móvil de la landing se mantuvo en 2.4 s (E-01, 8.4.1).

---

<div style="page-break-after: always;"></div>

# Capítulo VII: DevOps Practices

## 7.1. Continuous Integration

La Integración Continua (CI) en la plataforma SmartStay reúne las prácticas y la automatización que validan, compilan y verifican cada incremento de código del equipo. La solución tiene cuatro componentes con tecnologías distintas: un backend RESTful en ASP.NET Core (.NET 9), una aplicación web en Vue 3 con Vite y PrimeVue, una landing page en JavaScript con Vite y Tailwind CSS, y una aplicación móvil en Flutter (Dart). Cada componente vive en su propio repositorio de GitHub y se integra bajo el flujo de trabajo GitFlow.

**Estado actual.** El backend es el único repositorio con un pipeline de CI en `develop` y `main` (`ci-backend.yml`). Para el frontend web, la landing page y la aplicación móvil se definieron workflows equivalentes (`ci.yml`) en la rama `feature/av2-ci` de cada repositorio, pendientes de fusión. En este capítulo se distingue siempre entre lo que ya está en ejecución y lo que está propuesto.

<!-- Diagrama del equipo (assets/chapter-7/ContinuousIntegration/ContinuousIntegration1.jpeg) retirado: muestra una app móvil Android/Kotlin y un paso de CodeReview automático que no existen. Reemplazar por un diagrama actualizado. -->

![Flujo de integración continua de SmartStay](assets/chapter-7/ContinuousIntegration/ci-overview.png)

---

### 7.1.1. Tools and Practices

Para garantizar que el código integrado sea funcional, seguro y conforme a los lineamientos arquitectónicos, se establecieron las siguientes herramientas y prácticas operativas:

#### 1. Herramientas de Integración Continua

* **GitHub Actions:** orquestador de la automatización. Los flujos se declaran en archivos YAML dentro de `.github/workflows/`. En el backend existen `ci-backend.yml` (integración), `docker-publish.yml` (imagen Docker) y `scheduler.yml` (procesos periódicos).

* **Entornos de ejecución:**
  * Backend: **.NET SDK 9** (`actions/setup-dotnet`), con caché de paquetes NuGet entre ejecuciones.
  * Frontend web y landing page: **Node.js 22** con `npm ci` (workflows propuestos).
  * Aplicación móvil: **Flutter** en el canal estable, mediante `subosito/flutter-action` (workflow propuesto).

* **Herramientas de análisis estático:**
  * Backend: `dotnet format --verify-no-changes` para el formato del código y compilación con `--warnaserror` para tratar las advertencias como errores.
  * Frontend web: **ESLint 8** con `plugin:vue/vue3-essential` (configuración y workflow propuestos).
  * Aplicación móvil: `flutter analyze` con el conjunto `flutter_lints` (workflow propuesto).

* **Auditoría de dependencias:** `dotnet list package --vulnerable --include-transitive` en el job *Dependency audit* del backend. En el frontend y la landing page, `npm audit` se ejecutó de forma manual (sección 6.2.1.2).

#### 2. Prácticas de Ingeniería Aplicadas

* **Integración mediante *pull requests* y commits convencionales:** el trabajo se desarrolla en ramas `feature/*`, se integra en `develop` y se libera en `main`. Los mensajes de commit siguen Conventional Commits (`feat:`, `fix:`, `docs:`, `ci:`, `style:`).

* **Compilación sin advertencias:** el job de compilación del backend usa `--warnaserror`, de modo que cualquier advertencia del compilador detiene el pipeline.

* **Verificación de formato y de dependencias vulnerables como trabajos independientes:** *Lint* y *Dependency audit* corren en paralelo con *Build & test*, y el empaquetado (*Package API*) solo se ejecuta en un *push* y únicamente si los tres anteriores pasan.

* **Cancelación de ejecuciones obsoletas:** cada workflow usa `concurrency` con `cancel-in-progress`, de modo que una ejecución nueva sobre la misma rama cancela la anterior.

* **Resultados como artefactos:** los reportes de pruebas (`.trx`) y de cobertura se publican como artefactos de la ejecución, con una retención de 14 días.

* **Protección de ramas:** a la fecha **no está habilitada** en ninguno de los cuatro repositorios (GitHub responde «Branch not protected» para `main` y `develop`), por lo que la revisión entre pares y los *checks* obligatorios no los exige la plataforma. Se recomienda activarla (sección 6.2.2).

---

### 7.1.2. Build & Test Suite Pipeline Components

El pipeline de construcción y pruebas se estructura en trabajos independientes. En el backend se ejecuta en cada *push* y *pull request* hacia `develop` y `main`.

<!-- Diagrama del equipo (assets/chapter-7/BuildTest/PipelineComponents.jpeg) retirado: debe actualizarse para reflejar los trabajos reales de cada repositorio. -->

#### 1. Componentes del Pipeline por Plataforma

* **Backend (`backend`), en ejecución:**
  * *Lint:* `dotnet restore` y `dotnet format --verify-no-changes`.
  * *Dependency audit:* falla si `dotnet list package --vulnerable --include-transitive` encuentra paquetes vulnerables.
  * *Build & test:* `dotnet build --configuration Release --warnaserror` y `dotnet test` sobre la solución completa, que ejecuta las tres suites: `BackendAwSmartstay.API.UnitTests` (pruebas unitarias de Bookings y Payments), `BackendAwSmartstay.API.Tests` (pruebas de dominio, aplicación, infraestructura e interfaces de Accommodations, Bookings y Profiles) y `BackendAwSmartstay.API.BddTests` (28 escenarios Gherkin con Reqnroll). Publica los resultados y la cobertura como artefactos.
  * *Package API:* `dotnet publish` del proyecto de la API, solo en un *push* y tras los tres trabajos anteriores.

* **Frontend web (`frontend`), propuesto:** `npm ci`, `npm run lint:ci` (ESLint, que hoy reporta 25 errores y por eso se configuró con `continue-on-error`) y `npm run build`. El repositorio no tiene pruebas automatizadas.

* **Landing page (`landing-page`), propuesto:** `npm ci` y `npm run build`. El repositorio no tiene linter ni pruebas automatizadas.

* **Aplicación móvil (`mobile`), propuesto:** `flutter pub get`, `flutter analyze`, `flutter test --coverage` (16 casos en tres archivos) y `flutter build apk --debug` para comprobar que la aplicación compila.

#### 2. Declaración del Workflow de Integración

A continuación, se documenta el workflow de CI del backend (`.github/workflows/ci-backend.yml`), tal como está en la rama `develop`:

```yaml
name: CI

on:
  pull_request:
    branches: [develop, main]
  push:
    branches: [develop, main]
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true

env:
  SOLUTION: backend-aw-smartstay.sln
  API_PROJECT: BackendAwSmartstay.API/BackendAwSmartstay.API.csproj
  DOTNET_VERSION: 9.0.x
  DOTNET_NOLOGO: true
  DOTNET_CLI_TELEMETRY_OPTOUT: true

jobs:
  lint:
    name: Lint
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v7

      - uses: actions/setup-dotnet@v6
        with:
          dotnet-version: ${{ env.DOTNET_VERSION }}

      - uses: actions/cache@v6
        with:
          path: ~/.nuget/packages
          key: nuget-${{ runner.os }}-${{ hashFiles('**/*.csproj') }}
          restore-keys: nuget-${{ runner.os }}-

      - name: Restore
        run: dotnet restore "$SOLUTION"

      - name: Verify code formatting
        run: dotnet format "$SOLUTION" --verify-no-changes --no-restore

  dependency-audit:
    name: Dependency audit
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v7

      - uses: actions/setup-dotnet@v6
        with:
          dotnet-version: ${{ env.DOTNET_VERSION }}

      - uses: actions/cache@v6
        with:
          path: ~/.nuget/packages
          key: nuget-${{ runner.os }}-${{ hashFiles('**/*.csproj') }}
          restore-keys: nuget-${{ runner.os }}-

      - name: Restore
        run: dotnet restore "$SOLUTION"

      - name: Fail on vulnerable packages
        run: |
          dotnet list "$SOLUTION" package --vulnerable --include-transitive | tee vulnerable-packages.txt
          ! grep -q "has the following vulnerable packages" vulnerable-packages.txt

  build-and-test:
    name: Build & test
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v7

      - uses: actions/setup-dotnet@v6
        with:
          dotnet-version: ${{ env.DOTNET_VERSION }}

      - uses: actions/cache@v6
        with:
          path: ~/.nuget/packages
          key: nuget-${{ runner.os }}-${{ hashFiles('**/*.csproj') }}
          restore-keys: nuget-${{ runner.os }}-

      - name: Restore
        run: dotnet restore "$SOLUTION"

      - name: Build
        run: dotnet build "$SOLUTION" --configuration Release --no-restore --warnaserror

      - name: Test
        run: >
          dotnet test "$SOLUTION"
          --configuration Release
          --no-build
          --logger trx
          --results-directory TestResults
          --collect "XPlat Code Coverage"

      - name: Upload test results
        if: ${{ !cancelled() }}
        uses: actions/upload-artifact@v7
        with:
          name: test-results
          path: TestResults
          retention-days: 14

  package:
    name: Package API
    if: github.event_name == 'push'
    needs: [lint, dependency-audit, build-and-test]
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v7

      - uses: actions/setup-dotnet@v6
        with:
          dotnet-version: ${{ env.DOTNET_VERSION }}

      - uses: actions/cache@v6
        with:
          path: ~/.nuget/packages
          key: nuget-${{ runner.os }}-${{ hashFiles('**/*.csproj') }}
          restore-keys: nuget-${{ runner.os }}-

      - name: Publish
        run: dotnet publish "$API_PROJECT" --configuration Release --output publish

      - uses: actions/upload-artifact@v7
        with:
          name: smartstay-api-${{ github.sha }}
          path: publish
          retention-days: 14
```

**Resultado observado.** La ejecución #7 de este workflow sobre `develop` (07/10/2026, tras fusionar el pull request #13) pasó sus cuatro trabajos en 2 min 12 s, con 265 pruebas superadas y ninguna fallida (sección 7.4.2).

## 7.2. Continuous Delivery

La Entrega Continua (CD) en SmartStay busca que cada incremento validado quede empaquetado y listo para liberarse. Hoy esto se cumple para el backend, cuyo artefacto es una imagen Docker; el frontend web y la landing page se construyen y publican en Vercel, y la aplicación móvil no tiene un proceso de entrega automatizado. SmartStay **no cuenta con un entorno de *staging* separado**: los *pull requests* de los repositorios web generan despliegues de vista previa (*Preview*) en Vercel, y la validación de integración se hace en la rama `develop`.

### 7.2.1. Tools and Practices.

Para asegurar que cada versión generada sea reproducible y trazable, se emplean las siguientes herramientas y prácticas:

#### 1. Herramientas de Entrega Continua

* **GitHub Actions:** el workflow `docker-publish.yml` del backend se ejecuta en cada *push* a `main`, en cada *tag* `v*.*.*`, en cada *pull request* hacia `main` y diariamente a las 03:27 UTC. Construye la imagen Docker y solo la publica cuando el evento no es un *pull request*.

* **Docker y Docker Compose:**
  * El backend se empaqueta con un `Dockerfile` de varias etapas: compila con la imagen `mcr.microsoft.com/dotnet/sdk:9.0` y se ejecuta con `mcr.microsoft.com/dotnet/aspnet:9.0`.
  * `docker-compose.yml` levanta localmente el backend junto con una instancia de **MySQL 8.0**.

* **GitHub Container Registry (GHCR):** almacena las imágenes del backend en `ghcr.io/9097-experimentos-smartstay/backend`, etiquetadas por el *action* `docker/metadata-action`.

* **Cosign (Sigstore):** el workflow firma el *digest* de la imagen publicada, para verificar su integridad y procedencia.

* **GitHub Secrets y variables de entorno:** las credenciales (por ejemplo, `CRON_API_KEY` del scheduler) se guardan como secretos de GitHub. En Render, los secretos de la API se declaran con `sync: false` en `render.yaml` y no se versionan.

* **Entity Framework Core Migrations:** el backend aplica las migraciones pendientes y los datos semilla al arrancar (`MigrateAsync`, `SeedDatabaseAsync`).

* **Vercel (*Preview deployments*):** el frontend web y la landing page tienen entornos `Preview` y `Production`; cada *pull request* publica una vista previa para revisarla antes de integrar.

#### 2. Prácticas de Ingeniería Aplicadas

* **Build en CI:** la imagen y el paquete de la API se construyen en GitHub Actions; en un *pull request* la imagen se construye sin publicarse, para comprobar que es empaquetable.

* **Versionamiento semántico:** el workflow reconoce *tags* `v*.*.*` para etiquetar las imágenes, aunque a la fecha los repositorios aún no tienen ningún *tag* ni *release* publicado.

* **Configuración externalizada:** la configuración por entorno se separa del código mediante variables de entorno, archivos `.env.example` y `appsettings.{Environment}.json`.

* **Imagen firmada:** cada imagen publicada lleva una firma de Cosign, con registro en el log de transparencia de Sigstore.

* **Entrega móvil manual:** la aplicación móvil se compila con `flutter build apk`; el workflow propuesto solo comprueba que compila (`flutter build apk --debug`), y la distribución del APK sigue siendo manual.

### 7.2.2. Stages Deployment Pipeline Components.

El recorrido de un cambio sigue el flujo de ramas GitFlow: `feature/*` → *pull request* → `develop` → *pull request* → `main`. Cada etapa añade un nivel de verificación.

<!-- Diagrama del equipo (assets/chapter-7/ContinuousDelivery/StagesDeploymentPipeline.png) retirado: describía un entorno de staging, GitHub Releases para el APK y aprobaciones obligatorias que no existen. Reemplazar por un diagrama actualizado. -->

#### 1. Etapas del Pipeline

* **01 – Desarrollo local:** cada desarrollador trabaja en una rama `feature/*`.
  * El backend y MySQL se levantan con `docker compose up`.
  * El frontend web y la landing page se ejecutan con `npm run dev`.
  * La aplicación móvil se prueba con `flutter run`.

* **02 – Integración (`develop`):** al abrir un *pull request* hacia `develop`, o al fusionarse en ella, el backend ejecuta `ci-backend.yml` completo: formato, auditoría de dependencias, compilación sin advertencias y las 265 pruebas. Los resultados se publican como artefactos.

* **03 – Candidato a versión (*pull request* a `main`):** al abrir el *pull request* de `develop` hacia `main` se ejecutan de nuevo `ci-backend.yml` y la construcción de la imagen Docker sin publicarla. La aprobación de la fusión la decide el equipo por convención; GitHub no la exige, porque las ramas no están protegidas.

* **04 – Artefacto de versión (`main`):** al fusionarse en `main`, `docker-publish.yml` publica la imagen del backend en GHCR y la firma con Cosign. El *package* de la API de `ci-backend.yml` queda además como artefacto de la ejecución.

* **05 – Despliegue:** Render y Vercel despliegan desde `main`, como se describe en la sección 7.3.

## 7.3. Continuous deployment

El Despliegue Continuo en SmartStay lleva a producción, sin intervención manual, los cambios integrados en `main`. Se aplica al backend (Render) y al frontend web y la landing page (Vercel). La aplicación móvil no se despliega de forma automática.

### 7.3.1. Tools and Practices.

Para desplegar en producción de forma segura y reversible, se emplean las siguientes herramientas y prácticas:

#### 1. Herramientas de Despliegue Continuo

* **Render (backend):** el archivo `render.yaml` define el servicio como un contenedor Docker en el plan gratuito, región Oregon, apuntando a la rama `main` del repositorio, con `healthCheckPath: /health` y `autoDeployTrigger: checksPass`, de modo que Render despliega solo cuando los *checks* de CI de GitHub pasan.

* **Vercel (frontend web y landing page):** `vercel.json` declara el *framework* Vite, el comando `npm run build` y el directorio de salida `dist`. En el frontend web añade una regla de reescritura que dirige todas las rutas a `index.html` para que funcione la navegación de la aplicación de una sola página. En la landing page añade caché inmutable para los recursos versionados y las cabeceras de seguridad `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options` y `Permissions-Policy`. Cada *push* a `main` publica una nueva versión de producción, y el historial de despliegues permite volver a una anterior.

* **Monitoreo del servicio desplegado:**
  * El *endpoint* `GET /health` de ASP.NET Core verifica la disponibilidad del API y la conectividad con MySQL (`AddMySql`).
  * El workflow `scheduler.yml` y el workflow propuesto `uptime.yml` consultan el servicio de forma periódica (sección 7.4).

* **Notificaciones del pipeline:** GitHub notifica por correo y en su bandeja los workflows fallidos, según las preferencias de cada integrante (sección 7.4.4).

#### 2. Prácticas de Ingeniería Aplicadas

* **Despliegue automático tras *checks* en verde:** desde el *pull request* #13 del backend, Render solo despliega a producción cuando los *checks* de CI pasan en `main`.

* **Verificación con *health check*:** Render consulta `/health` al arrancar una nueva versión; si la verificación no pasa, la versión nueva no recibe tráfico y sigue en servicio la anterior.

* **Migraciones al arrancar:** la aplicación aplica las migraciones pendientes y los datos semilla al iniciar, con la configuración de conexión y el certificado de la base de datos inyectados desde el entorno de Render.

* **Reversión:** en Vercel se vuelve a una versión anterior desde el historial de despliegues; en Render se vuelve a desplegar una versión anterior desde su historial.

* **Hotfixes bajo GitFlow:** las correcciones urgentes siguen el flujo de ramas `hotfix/` descrito en la sección 5.1.2.

* **Lo que aún no existe:** pruebas de humo automáticas posteriores al despliegue, reversión automática, entorno de *staging* y banderas de funcionalidad. La sección 7.4 documenta la primera aproximación de verificación continua con `uptime.yml`.

### 7.3.2. Production Deployment Pipeline Components.

El despliegue a producción se divide en dos flujos automáticos y uno manual. Los dos automáticos comparten el mismo disparador: un cambio en `main`.

<!-- Diagrama del equipo (assets/chapter-7/ContinuousDeployment/ProductionDeploymentPipeline.png) retirado: muestra un APK publicado en GitHub Releases, que no existe. Reemplazar por un diagrama actualizado. -->

#### 1. Backend en Render

* **Disparador:** cambio en `main` con los *checks* de GitHub Actions en verde (`autoDeployTrigger: checksPass`).
* **Construcción:** Render construye la imagen a partir del `Dockerfile` del repositorio. La etapa de compilación usa el **.NET SDK 9** y la etapa final, el runtime de **ASP.NET 9**.
* **Arranque:** al iniciar el contenedor se aplican las migraciones de Entity Framework Core y los datos semilla.
* **Health check:** Render consulta `GET /health`, que verifica el API y la conexión con MySQL.
* **Producción (API):** superada la verificación, la nueva versión atiende el tráfico en `https://smartstay-movildev-api.onrender.com`. Al ser un servicio del plan gratuito, se suspende tras un periodo de inactividad y tarda varios segundos en reactivarse con la siguiente petición (sección 7.4).

#### 2. Frontend Web y Landing Page en Vercel

* **Disparador:** *push* a `main`; los *pull requests* generan una vista previa.
* **Construcción:** Vercel instala las dependencias y ejecuta `npm run build` (Vite), según `vercel.json`.
* **Publicación:** los archivos estáticos se distribuyen desde la red de borde de Vercel, con la regla de reescritura para la aplicación de una sola página en el frontend web y las cabeceras de seguridad y de caché en la landing page.
* **Producción:** la aplicación web queda en `https://smartstay-movildev-web.vercel.app` y la landing page, en `https://smartstay-movildev-landing.vercel.app`. El despliegue reemplaza al anterior solo cuando termina, y el historial permite volver atrás.

#### 3. Aplicación Móvil (manual)

* **Construcción:** se genera el APK con `flutter build apk` en el equipo de un integrante.
* **Distribución:** el APK se comparte manualmente con quienes lo prueban. El repositorio `mobile` no tiene pipeline de despliegue; el workflow de CI propuesto solo verifica que la aplicación compila.

---

## 7.4. Continuous Monitoring

El Monitoreo Continuo cierra el ciclo de DevOps de SmartStay: una vez que un cambio llega a producción, el equipo necesita saber si el servicio sigue disponible, qué tan rápido responde y si los procesos automáticos siguen ejecutándose. Como el backend corre en el plan gratuito de Render, el monitoreo tiene una condición particular: la plataforma suspende el servicio tras un periodo de inactividad y lo reactiva con la siguiente petición, lo que añade un arranque en frío de varios segundos.

![Arranque en frío del backend en Render](assets/chapter-7/monitoring/render-cold-start.jpg)

*Pantalla de Render al recibir la primera petición a `https://smartstay-movildev-api.onrender.com/scalar/` con el servicio suspendido (09/11/2026, 20:02). La secuencia de arranque tarda alrededor de 26 segundos.*

### 7.4.1. Tools and Practices

#### 1. Herramientas de Monitoreo Continuo

* **Endpoint de salud `GET /health` del backend:** expuesto con `app.MapHealthChecks("/health")` de ASP.NET Core y accesible sin autenticación. Render lo consulta tras cada despliegue y los workflows de monitoreo lo usan como señal de vida. El 09/11/2026 respondió `Healthy` con código 200 en 0.54 s.
* **GitHub Actions:** ejecuta los trabajos programados del repositorio `backend` y deja un historial público de cada ejecución, con su duración y su resultado.
  * `scheduler.yml`: cada hora despierta la API con `/health` (con reintentos para absorber el arranque en frío) y dispara los procesos periódicos de negocio: expirar reservas sin pago (US-07), alertar habitaciones en mantenimiento por más de 24 horas (US-06), dar seguimiento a solicitudes de demostración (US-27) y entregar los correos pendientes del *outbox*.
  * `uptime.yml`: comprobación de disponibilidad cada 30 minutos de la API, la landing page y la aplicación web, propuesta en la rama `feature/av2-ci` del repositorio `backend` y pendiente de fusión.
* **Render (logs y métricas del servicio):** conserva el registro de arranque, de despliegues y de errores del contenedor del backend.
* **Vercel (historial de despliegues):** registra cada versión publicada de la landing page y de la aplicación web, y permite volver a una versión anterior.
* **Lighthouse mediante PageSpeed Insights:** mide rendimiento, accesibilidad, buenas prácticas y SEO de las páginas públicas desde la perspectiva de un visitante móvil y de escritorio.
* **Scalar (OpenAPI 3.0):** `https://smartstay-movildev-api.onrender.com/scalar/` publica la referencia interactiva de la API y sirve como comprobación de que el contrato desplegado coincide con el código.

#### 2. Prácticas de Ingeniería Aplicadas

* **Monitoreo sintético:** en lugar de esperar a que un usuario reporte una caída, un trabajo programado simula una visita cada 30 minutos y falla si cualquiera de los tres productos no responde con un código 2xx.
* **Reintentos antes de alertar:** las comprobaciones usan `--retry` con espera entre intentos, de modo que el arranque en frío de Render no se interprete como una caída.
* **Medición por release:** después de cada liberación a `main` se ejecuta Lighthouse sobre la landing page y la pantalla de inicio de sesión, y los resultados se comparan con los de la medición anterior. En este avance se realizó la primera medición, que sirve como línea base.
* **Umbrales explícitos:** se propone considerar como regresión un rendimiento menor a 80, una accesibilidad menor a 90 o un SEO menor a 90 en cualquiera de las páginas medidas.
* **Historial como evidencia:** los resultados de los workflows se conservan en GitHub Actions, de modo que cualquier integrante puede revisar si un trabajo falló y cuándo se recuperó.

### 7.4.2. Monitoring Pipeline Components

El pipeline de monitoreo combina señales automáticas continuas con mediciones puntuales por release:

| Componente | Qué mide | Frecuencia | Origen de los datos |
| :--- | :--- | :--- | :--- |
| Render health check | Que el contenedor arranca y responde en `/health` | En cada despliegue | Render |
| `scheduler.yml` | Que la API despierta y que los cuatro procesos periódicos terminan sin error | Cada hora | GitHub Actions |
| `uptime.yml` | Disponibilidad de la API, la landing page y la aplicación web | Cada 30 minutos | GitHub Actions |
| `ci-backend.yml` | Formato, dependencias vulnerables, compilación sin advertencias y pruebas | En cada *push* y *pull request* | GitHub Actions |
| `docker-publish.yml` | Que la imagen del backend se construye y se publica en GHCR | En cada *push* a `main` y diariamente a las 03:27 UTC | GitHub Actions |
| Lighthouse | Rendimiento, accesibilidad, buenas prácticas y SEO | Por release | PageSpeed Insights |

**Resultados observados al 09/11/2026.**

*Ejecuciones de `scheduler.yml`.* El flujo acumula 255 ejecuciones. En las últimas 100, del 18/10/2026 al 09/11/2026, las 100 terminaron con éxito y cada una tardó alrededor de 42 segundos.

![Ejecuciones del workflow scheduler](assets/chapter-7/monitoring/backend-scheduler-runs.jpg)

*Ejecuciones de `docker-publish.yml`.* De las 86 ejecuciones del flujo, 82 terminaron con éxito y 4 fallaron. La última falla fue el 08/11/2026 a las 10:37 y la ejecución siguiente, el 09/11/2026, volvió a terminar con éxito.

*Ejecución de `ci-backend.yml`.* La última ejecución sobre `develop`, del 07/10/2026 (tras fusionar el pull request #13), pasó sus cuatro trabajos (*Lint*, *Dependency audit*, *Build & test* y *Package API*) en 2 min 12 s. El trabajo *Build & test* ejecutó las tres suites de pruebas sin fallos:

| Suite | Pruebas superadas | Fallidas |
| :--- | :---: | :---: |
| `BackendAwSmartstay.API.UnitTests` | 87 | 0 |
| `BackendAwSmartstay.API.Tests` | 150 | 0 |
| `BackendAwSmartstay.API.BddTests` | 28 | 0 |
| **Total** | **265** | **0** |

![Ejecución de CI del backend](assets/chapter-7/ci-runs/backend-ci-run.jpg)

*Disponibilidad.* El 09/11/2026 a las 20:09 se consultaron los tres productos con el mismo tipo de petición que usa `uptime.yml`:

| Producto | URL | Código HTTP | Tiempo de respuesta |
| :--- | :--- | :---: | :---: |
| API (`/health`) | https://smartstay-movildev-api.onrender.com/health | 200 | 0.54 s |
| Landing page | https://smartstay-movildev-landing.vercel.app | 200 | 0.45 s |
| Aplicación web | https://smartstay-movildev-web.vercel.app | 200 | 0.80 s |

*Referencia de la API.* Scalar muestra el contrato OpenAPI 3.0.4 «SmartStay Platform API» con sus grupos de operaciones.

![Scalar API reference](assets/chapter-7/monitoring/scalar-api-reference.jpg)

*Lighthouse.* Se midió el 09/11/2026 con PageSpeed Insights la landing page y la pantalla de inicio de sesión de la aplicación web:

| Página | Dispositivo | Rendimiento | Accesibilidad | Buenas prácticas | SEO | FCP | LCP | TBT | CLS |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Landing page | Móvil | 81 | 97 | 100 | 100 | 1.7 s | 4.7 s | 0 ms | 0 |
| Landing page | Escritorio | 99 | 97 | 96 | 100 | 0.5 s | 1.0 s | 40 ms | 0.005 |
| Aplicación web (`/login`) | Móvil | 80 | 88 | 100 | 83 | 1.5 s | 4.4 s | 190 ms | 0.018 |
| Aplicación web (`/login`) | Escritorio | 98 | 88 | 100 | 83 | 0.4 s | 1.0 s | 80 ms | 0.035 |

![Lighthouse de la landing page en móvil](assets/chapter-6/lighthouse/landing-mobile.jpg)

![Lighthouse de la landing page en escritorio](assets/chapter-6/lighthouse/landing-desktop.jpg)

![Lighthouse del login web en móvil](assets/chapter-6/lighthouse/web-login-mobile.jpg)

![Lighthouse del login web en escritorio](assets/chapter-6/lighthouse/web-login-desktop.jpg)

**Lectura de los resultados y acciones derivadas.**

1. **Rendimiento en móvil.** En ambas páginas el LCP móvil supera los 4 s, mientras que en escritorio no pasa de 1 s. Lighthouse señala recursos que bloquean el renderizado, imágenes sin dimensiones explícitas y JavaScript y CSS sin uso. La landing page queda en 81 y el login web en 80, apenas sobre el umbral de 80 propuesto.
2. **Accesibilidad del login web (88).** Lighthouse reporta atributos `aria-*` que no coinciden con sus roles, contraste insuficiente entre texto y fondo y ausencia de un elemento de referencia `main`. Son hallazgos concretos para el requisito de accesibilidad del proyecto y quedan registrados como correcciones pendientes.
3. **SEO del login web (83).** La página no tiene `meta description` y `robots.txt` no es válido: la regla de reescritura de `vercel.json` devuelve `index.html` para cualquier ruta, incluido `/robots.txt`.
4. **La landing page** cumple los umbrales en las cuatro categorías y en los dos dispositivos.

### 7.4.3. Alerting Pipeline Components

Las alertas del proyecto se apoyan en el estado de los workflows de GitHub Actions: un trabajo que termina en error genera el evento que dispara la notificación. Las condiciones de alerta que se definen son:

| Condición | Se detecta con | Severidad | Respuesta esperada |
| :--- | :--- | :---: | :--- |
| La API, la landing page o la aplicación web no responde con 2xx después de los reintentos | `uptime.yml` | Alta | Revisar los logs de Render o el despliegue en Vercel y recuperar la versión anterior si fue un despliegue |
| Falla la integración en `main` | `ci-backend.yml` | Alta | Corregir antes de fusionar; Render no despliega mientras los checks no pasen (`autoDeployTrigger: checksPass`) |
| Falla el scheduler | `scheduler.yml` | Media | Revisar el endpoint que falló; los procesos periódicos se ejecutan en la siguiente hora |
| Falla la publicación de la imagen Docker | `docker-publish.yml` | Media | Reejecutar el workflow; el caso de la falla del 08/11/2026 se resolvió en la ejecución siguiente |
| Lighthouse bajo el umbral acordado | Medición por release | Baja | Registrar la regresión como tarea en el siguiente Sprint |

### 7.4.4. Notification Pipeline Components

El camino de una alerta es el siguiente:

1. Un trabajo de GitHub Actions termina en error.
2. GitHub registra el resultado en la pestaña *Actions* del repositorio.
3. GitHub envía la notificación de «workflow fallido» a la persona que originó la ejecución y a quienes siguen el repositorio, por correo y por la bandeja de notificaciones web, según las preferencias de cada integrante.
4. El integrante revisa los logs de la ejecución, corrige o reejecuta el workflow y, si es un problema de producción, coordina la respuesta en el grupo de trabajo del equipo.

> **Mejora recomendada:** hoy la notificación depende de las preferencias individuales de GitHub. Para que llegue a todo el equipo al mismo tiempo se recomienda añadir a `uptime.yml` un último paso `if: failure()` que envíe un mensaje a un canal compartido mediante un *webhook* (por ejemplo, el servidor de Discord que el equipo usa para sus reuniones). Este paso no está implementado.

---

<div style="page-break-after: always;"></div>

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

![Lighthouse móvil, versión A (LCP 4.8 s)](assets/chapter-8/e-01/lighthouse-metrics-A.png)

![Lighthouse móvil, versión B (LCP 2.3 s)](assets/chapter-8/e-01/lighthouse-metrics-B.png)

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

![Mapa de habitaciones filtrado por «Limpieza»](assets/chapter-8/e-03/room-map-cleaning-filter.png)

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

![Contributors de backend](assets/chapter-8/insights/contributors-backend.jpg)

![Contributors de frontend](assets/chapter-8/insights/contributors-frontend.jpg)

![Contributors de mobile](assets/chapter-8/insights/contributors-mobile.jpg)

![Contributors de landing-page](assets/chapter-8/insights/contributors-landing-page.jpg)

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

---

<div style="page-break-after: always;"></div>

## Conclusiones

Durante el desarrollo del proyecto se identificó que la operación hotelera de establecimientos medianos y boutique enfrenta una gestión fragmentada y manual: procesos de check-in/check-out con colas en recepción, habitaciones sin monitoreo ni control remoto, y personal operativo sin visibilidad en tiempo real del estado de las habitaciones. Esta situación, descrita en el Capítulo I mediante la técnica 5W+2H, se traduce en una pérdida estimada del 15% al 20% de la productividad operativa y en una experiencia del huésped desconectada de los servicios del hotel.

Frente a este problema, la startup Movildev plantea el producto SmartStay, que integra en una sola solución el check-in digital con control de acceso, el control del entorno de la habitación mediante IoT y aplicaciones móviles diferenciadas para el staff operativo (Android/Kotlin) y para el huésped (Flutter), soportadas por un backend RESTful y un gateway IoT. La propuesta busca reducir los tiempos de espera, optimizar la asignación de tareas del personal y ofrecer al huésped autonomía sobre su estancia.

Las entrevistas del Capítulo II aportan indicios del problema sobre una muestra pequeña: el 75 % de 4 huéspedes señaló las esperas en recepción como principal frustración, y el 33.3 % de 3 administradores trabaja con Excel y WhatsApp frente a un 66.7 % con sistema propio. El producto construido atiende la gestión de hoteles, habitaciones, estados, reservas y pagos. En cambio, el check-in digital quedó fuera del backlog y el control del entorno solo existe como emulador en la API, por lo que esos puntos del problema siguen sin resolverse.

En los Capítulos VI y VII se documentaron pruebas unitarias, de integración y de comportamiento, análisis estático y una inspección heurística. El backend cuenta con integración continua (formato, auditoría de dependencias, compilación sin advertencias y pruebas), con 265 pruebas superadas en la ejecución del 07/10/2026, publicación de una imagen Docker firmada y despliegue en Render condicionado a los *checks*. La landing page y la aplicación web se publican en Vercel. Quedan brechas: los repositorios web y móvil no tienen integración continua integrada y las sesiones con usuarios de E-02 y E-03 no se han realizado.

En el Capítulo VIII, el equipo comparó la versión original de SmartStay (A) con la versión construida durante el ciclo (B), con hipótesis que fijan cuánto debe mejorar B. El experimento E-01 confirmó su hipótesis: el LCP móvil de la landing page bajó de 4.80 s en A a 2.33 s en B, una reducción de 51.6 % frente a la meta de 30 % (p < 0.001). La primera medición solo había logrado 11.4 %; el equipo no cambió la meta, sino que identificó con Lighthouse que el elemento más lento era la imagen del hero, la optimizó y volvió a medir. La lección es que una mejora se demuestra con una meta fijada antes de medir y con el elemento que realmente limita el resultado, no con la suma de cambios generales. La verificación Q-04 también se cumplió: el formulario de la versión A no guarda ninguna solicitud (0 %), mientras que el de la versión B guardó 10 de 10 (100 %), por lo que se mantiene el formulario conectado a la API. E-02 y E-03 quedan no concluyentes: sus mejoras ya están desplegadas en B, pero sin las sesiones no se puede rechazar ni aceptar su hipótesis nula. La auditoría de experiencia de usuario de la landing page (6.4.2) encontró seis problemas; cuatro se corrigieron y desplegaron el mismo día, incluido el botón de descarga, que ahora entrega el APK publicado de la aplicación móvil.

Como recomendaciones, se propone ejecutar las sesiones cruzadas de E-02 (reserva por fechas con resumen del total) y E-03 (mapa de habitaciones con filtro por estado) con 10 participantes cada una y confirmar el LCP con visitantes reales (Q-07). Además, conviene reducir los campos obligatorios del formulario de demostración, lo que exige una migración de la base de datos, llevar la evaluación de accesibilidad al panel del personal y a la aplicación móvil, publicar los términos y condiciones, integrar `ci.yml` en los repositorios web y móvil y repartir la implementación entre todos los integrantes. R-04 y R-05 se retoman cuando el control del entorno y el check-in digital entren al alcance.

### Video App Validation

El equipo documenta aquí la prueba de la aplicación móvil con usuarios. El APK de la versión 1.0.0 está publicado en https://github.com/9097-Experimentos-SmartStay/mobile/releases/tag/v1.0.0 y se descarga desde la landing page; para la sesión se distribuye a los participantes con Firebase App Distribution. La sesión todavía no se ha realizado.

| Campo | Contenido |
| :--- | :--- |
| Captura del video | `Por completar` |
| URL en Microsoft Stream | `Por completar` |
| Duración | `Por completar` |
| Participantes y dispositivos | `Por completar` |
| Resumen de hallazgos | `Por completar` |

### Video About-The-Team

El video *About-The-Team* resume el proceso de trabajo del equipo con escenas de sesiones reales, narración en voz en off y el testimonio ante cámara de cada integrante sobre las actividades que realizó, los *outcomes* logrados y las competencias desarrolladas. Su nombre de archivo sigue la nomenclatura `upc-pre-202620-1asi0732-9097-movildev-about-the-team-sprint-<n>.mp4`, y la versión de YouTube se incrusta en la sección «Nosotros» de la landing page.

**Resumen.** `Por completar`

**Pauta de secuencias de contenido.**

| Inicio (hh:mm:ss) | Sección | Contenido |
| :-: | :--- | :--- |
| `Por completar` | Introducción | Presentación de Movildev y de SmartStay |
| `Por completar` | Proceso de trabajo | Escenas de sesiones de trabajo del equipo, con voz en off |
| `Por completar` | Retrospectiva del grupo | Qué funcionó, qué se mejoraría y resultados del ciclo (unos 5 minutos) |
| `Por completar` | Testimonio: Bonifacio Jaramillo, Samuel Jesus | Actividades, *outcomes* y competencias (unos 1 minuto) |
| `Por completar` | Testimonio: Galindo Manuel, Alejandro Manuel | Actividades, *outcomes* y competencias (unos 1 minuto) |
| `Por completar` | Testimonio: Ponce Perales, Alberto Alejandro | Actividades, *outcomes* y competencias (unos 1 minuto) |
| `Por completar` | Testimonio: Sulca Sanchez, Piero Angel | Actividades, *outcomes* y competencias (unos 1 minuto) |
| `Por completar` | Testimonio: Verona Flores, Ítalo Sebastián | Actividades, *outcomes* y competencias (unos 1 minuto) |

| Campo | Contenido |
| :--- | :--- |
| Cuadro representativo del video | `Por completar` |
| URL en Microsoft Stream | `Por completar` |
| URL en YouTube (incrustada en la landing page) | `Por completar` |
| Duración | `Por completar` |

## Bibliografía

ACM/IEEE-CS Joint Task Force on Software Engineering Ethics and Professional Practices. (1999). _Software engineering code of ethics and professional practice_ (Version 5.2). Association for Computing Machinery. https://ethics.acm.org/code-of-ethics/software-engineering-code/

Adzic, G. (s.f.). _Impact Mapping_. Recuperado de https://www.impactmapping.org/

Beck, K., Beedle, M., van Bennekum, A., Cockburn, A., Cunningham, W., Fowler, M., Grenning, J., Highsmith, J., Hunt, A., Jeffries, R., Kern, J., Marick, B., Martin, R. C., Mellor, S., Schwaber, K., Sutherland, J., & Thomas, D. (2001). _Manifesto for agile software development_. Agile Alliance. https://agilemanifesto.org/

CareerFoundry. (s.f.). _What are User Flows in User Experience (UX) Design?_. Recuperado de https://careerfoundry.com/en/blog/ux-design/what-are-user-flows/

Cohen, J. (1988). _Statistical power analysis for the behavioral sciences_ (2nd ed.). Lawrence Erlbaum Associates.

Cohn, M. (s.f.). _User Stories_. Mountain Goat Software. Recuperado de https://www.mountaingoatsoftware.com/agile/user-stories

Colegio de Ingenieros del Perú. (s.f.). _Código de Ética del Colegio de Ingenieros del Perú_. https://www.cip.org.pe/

Cone, M. (s.f.). _The Markdown Guide_. Recuperado de https://www.markdownguide.org/

Congreso de la República del Perú. (2011). _Ley N.º 29733, Ley de Protección de Datos Personales_. Diario Oficial El Peruano.

Conventional Commits. (s.f.). _Conventional Commits_. Recuperado de https://www.conventionalcommits.org/

Cucumber. (s.f.). _Gherkin Reference_. Recuperado de https://cucumber.io/docs/gherkin/reference/

Driessen, V. (2010). _A successful Git branching model_. nvie.com. Recuperado de https://nvie.com/posts/a-successful-git-branching-model/

DZone. (s.f.). _Acceptance Criteria in Scrum: Explanation, Examples, and Template_. Recuperado de https://dzone.com/articles/acceptance-criteria-in-software-explanation-exampl

ESLint. (s.f.). _ESLint documentation_. Recuperado de https://eslint.org/docs/latest/

Evans, E. (2004). _Domain-Driven Design: Tackling Complexity in the Heart of Software_. Addison-Wesley Professional. Recuperado de https://www.oreilly.com/library/view/domain-driven-design-tackling/0321125215/

Flutter Team. (s.f.). _Flutter documentation_. Recuperado de https://docs.flutter.dev

Fowler, M. (2006). _Ubiquitous Language_. Recuperado de https://martinfowler.com/bliki/UbiquitousLanguage.html

GitHub. (s.f.). _GitHub Actions documentation_. Recuperado de https://docs.github.com/actions

Google. (s.f.). _Dart programming language_. Recuperado de https://dart.dev

Google. (s.f.). _Developing with Flutter_. Recuperado de https://flutter.dev

Google. (s.f.). _Google HTML/CSS Style Guide_. Recuperado de https://google.github.io/styleguide/htmlcssguide.html

Google. (s.f.). _Google JavaScript Style Guide_. Recuperado de https://google.github.io/styleguide/jsguide.html

Google. (s.f.). _Lighthouse overview_. Chrome for Developers. Recuperado de https://developer.chrome.com/docs/lighthouse/overview

Google. (s.f.). _PageSpeed Insights_. Recuperado de https://pagespeed.web.dev/

Gothelf, J., & Seiden, J. (2021). _Lean UX: Designing Great Products with Agile Teams_ (3rd ed.). O'Reilly Media. Recuperado de https://www.oreilly.com/library/view/lean-ux-2nd/9781491953594/

HubSpot. (s.f.). _Full List of Meta Tags, Why They Matter for SEO & How to Write Them_. Recuperado de https://blog.hubspot.com/marketing/meta-tags

IBM Design. (s.f.). _As-is Scenario Map_. Enterprise Design Thinking. Recuperado de https://www.ibm.com/design/thinking/page/toolkit/activity/as-is-scenario-map

IBM Design. (s.f.). _Empathy Map_. Enterprise Design Thinking. Recuperado de https://www.ibm.com/design/thinking/page/toolkit/activity/empathy-map

Instituto Nacional de Estadística e Informática. (2024). _Estadísticas de tecnologías de información y comunicación en los hogares_. INEI. https://www.inei.gob.pe

International Organization for Standardization. (2011). _ISO/IEC 25010:2011 — Systems and software engineering — Systems and software quality requirements and evaluation (SQuaRE) — System and software quality models_. https://www.iso.org/standard/35733.html

Kohavi, R., Tang, D., & Xu, Y. (2020). _Trustworthy online controlled experiments: A practical guide to A/B testing_. Cambridge University Press. https://doi.org/10.1017/9781108653985

Martin, R. C. (2017). _Clean Architecture: A Craftsman's Guide to Software Structure and Design_. Prentice Hall. Recuperado de https://www.oreilly.com/library/view/clean-architecture-a/9780134494272/

Mendel, J. (s.f.). _Seriously, what's your (startup's) problem?_. Medium. Recuperado de https://medium.com/@jakemendel/seriously-whats-your-startup-s-problem-b3a884c54ab4

Miro. (2025). _Miro: The visual workspace for innovation_. https://miro.com

Nielsen, J. (1994). _Severity ratings for usability problems_. Nielsen Norman Group. Recuperado de https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/

Nielsen Norman Group. (1994). _10 Usability Heuristics for User Interface Design_. Recuperado de https://www.nngroup.com/articles/ten-usability-heuristics/

Nielsen Norman Group. (2016). _The Four Dimensions of Tone of Voice_. Recuperado de https://www.nngroup.com/articles/tone-of-voice-dimensions/

OWASP Foundation. (2021). _OWASP top ten_. https://owasp.org/www-project-top-ten/

Preston-Werner, T. (s.f.). _Semantic Versioning 2.0.0_. Recuperado de https://semver.org/

Progressa Lean. (s.f.). _5W+2H - Técnica de análisis de problemas_. Recuperado de https://www.progressalean.com/5w2h-tecnica-de-analisis-de-problemas/

Refactoring.Guru. (s.f.). _Design Patterns_. Recuperado de https://refactoring.guru/es/design-patterns

Render. (s.f.). _Blueprint specification (render.yaml)_. Recuperado de https://render.com/docs/blueprint-spec

Reqnroll. (s.f.). _Reqnroll documentation_. Recuperado de https://docs.reqnroll.net/

Ries, E. (2011). _The lean startup: How today's entrepreneurs use continuous innovation to create radically successful businesses_. Crown Business.

Scalar. (s.f.). _Scalar API reference_. Recuperado de https://scalar.com/

Sigstore. (s.f.). _Cosign: signing and verifying container images_. Recuperado de https://docs.sigstore.dev/cosign/overview/

Student. (1908). The probable error of a mean. _Biometrika, 6_(1), 1–25. https://doi.org/10.2307/2331554

UXPressia. (s.f.). _User vs. Buyer Persona: Differences and free template_. Recuperado de https://uxpressia.com/blog/user-persona-vs-buyer-persona-difference

Vercel. (s.f.). _Project configuration (vercel.json)_. Recuperado de https://vercel.com/docs/project-configuration

Vernon, V. (s.f.). _Domain-Driven Design Reference_. Recuperado de https://domainlanguage.com/ddd/reference/

Vernon, V. (2016). _Domain-Driven Design Distilled_. Addison-Wesley Professional. Recuperado de https://www.oreilly.com/library/view/domain-driven-design-distilled/9780134434964/

Wilcoxon, F. (1945). Individual comparisons by ranking methods. _Biometrics Bulletin, 1_(6), 80–83. https://doi.org/10.2307/3001968

## Anexos

### Video About The Product

Link: [Video-About-The-Product](https://youtu.be/34tPgoDW-wY)

<h3>Repositorios de la Organización</h3>

**Organización:** [9097-Experimentos-SmartStay](https://github.com/9097-Experimentos-SmartStay)

<table>
  <thead>
    <tr>
      <th>Repositorio</th>
      <th>URL</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Report</td>
      <td>https://github.com/9097-Experimentos-SmartStay/Report</td>
    </tr>
    <tr>
      <td>backend</td>
      <td>https://github.com/9097-Experimentos-SmartStay/backend</td>
    </tr>
    <tr>
      <td>frontend</td>
      <td>https://github.com/9097-Experimentos-SmartStay/frontend</td>
    </tr>
    <tr>
      <td>mobile</td>
      <td>https://github.com/9097-Experimentos-SmartStay/mobile</td>
    </tr>
    <tr>
      <td>landing-page</td>
      <td>https://github.com/9097-Experimentos-SmartStay/landing-page</td>
    </tr>
  </tbody>
</table>

<h3>Links de Despliegue</h3>

<table>
  <thead>
    <tr>
      <th>Componente</th>
      <th>URL</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Backend (API)</td>
      <td>https://smartstay-movildev-api.onrender.com/scalar/</td>
    </tr>
    <tr>
      <td>Frontend Web</td>
      <td>https://smartstay-movildev-web.vercel.app</td>
    </tr>
    <tr>
      <td>Landing Page</td>
      <td>https://smartstay-movildev-landing.vercel.app/</td>
    </tr>
  </tbody>
</table>

<div style="page-break-after: always;"></div>

### Datos del experimento E-01

Este anexo contiene las 60 ejecuciones de Lighthouse 12 en modo móvil que sustentan el análisis de E-01 (8.4.1). Las ejecuciones se alternaron (A, B, A, B…) en la misma máquina. Los mismos datos están en `assets/chapter-8/e-01/lighthouse-runs.csv`, junto con el script de medición (`run-lighthouse.sh`), el de análisis (`analyze.py`) y los informes completos de Lighthouse de la ejecución mediana de cada versión.

**Ronda 1: versión B al iniciar TB2.**

| Ejecución | LCP A (s) | LCP B (s) | FCP A (s) | FCP B (s) | TBT A (ms) | TBT B (ms) | CLS A | CLS B | Puntaje A | Puntaje B |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 4.66 | 4.06 | 4.06 | 1.73 | 14 | 0 | 0.000 | 0.039 | 73 | 86 |
| 2 | 4.18 | 3.94 | 3.73 | 1.62 | 18 | 0 | 0.000 | 0.039 | 78 | 87 |
| 3 | 4.53 | 3.92 | 4.08 | 1.66 | 20 | 0 | 0.000 | 0.039 | 74 | 87 |
| 4 | 4.51 | 3.86 | 3.89 | 1.62 | 30 | 0 | 0.000 | 0.039 | 75 | 88 |
| 5 | 4.37 | 3.94 | 4.07 | 1.68 | 25 | 0 | 0.000 | 0.000 | 75 | 87 |
| 6 | 4.24 | 3.98 | 3.76 | 1.68 | 28 | 0 | 0.000 | 0.039 | 77 | 87 |
| 7 | 4.37 | 3.86 | 4.03 | 1.63 | 22 | 0 | 0.000 | 0.039 | 75 | 88 |
| 8 | 4.48 | 3.85 | 4.17 | 1.67 | 12 | 0 | 0.000 | 0.039 | 74 | 88 |
| 9 | 4.45 | 3.93 | 4.14 | 1.67 | 20 | 0 | 0.000 | 0.039 | 74 | 87 |
| 10 | 4.29 | 3.94 | 3.83 | 1.65 | 18 | 0 | 0.000 | 0.039 | 76 | 87 |
| 11 | 4.42 | 3.86 | 4.11 | 1.66 | 16 | 0 | 0.000 | 0.039 | 75 | 88 |
| 12 | 4.55 | 3.94 | 3.92 | 1.63 | 20 | 0 | 0.000 | 0.039 | 75 | 87 |
| 13 | 4.46 | 3.94 | 3.84 | 1.64 | 48 | 0 | 0.000 | 0.039 | 75 | 87 |
| 14 | 4.49 | 3.95 | 4.04 | 1.68 | 41 | 0 | 0.000 | 0.000 | 74 | 87 |
| 15 | 4.39 | 3.89 | 3.77 | 1.63 | 50 | 0 | 0.000 | 0.039 | 76 | 87 |
| **Media** | **4.43** | **3.92** | **3.96** | **1.66** | **25.5** | **0.0** | **0.000** | **0.034** | **75.1** | **87.2** |

**Diagnóstico de la ronda 1.** La revisión «LCP request discovery» de Lighthouse sobre la versión B identificó como elemento LCP la sección del hero (`section#top.hero-bg`), cuya foto de fondo se cargaba por CSS. Señaló que la imagen no se descubría en el HTML inicial y que no tenía `fetchpriority=high`.

![Ronda 1: la imagen LCP no se descubre en el HTML inicial](assets/chapter-8/e-01/lcp-discovery-round-1-B.png)

**Ronda 2: versión B después de optimizar el hero y las fuentes.**

| Ejecución | LCP A (s) | LCP B (s) | FCP A (s) | FCP B (s) | TBT A (ms) | TBT B (ms) | CLS A | CLS B | Puntaje A | Puntaje B |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 4.52 | 2.27 | 4.21 | 1.27 | 28 | 0 | 0.070 | 0.018 | 73 | 98 |
| 2 | 4.79 | 2.41 | 4.05 | 1.21 | 80 | 0 | 0.000 | 0.000 | 67 | 98 |
| 3 | 4.95 | 2.26 | 4.40 | 1.21 | 74 | 0 | 0.000 | 0.000 | 65 | 98 |
| 4 | 5.34 | 2.26 | 4.96 | 1.21 | 0 | 0 | 0.000 | 0.018 | 62 | 98 |
| 5 | 4.29 | 2.25 | 3.84 | 1.20 | 20 | 0 | 0.000 | 0.018 | 73 | 98 |
| 6 | 4.82 | 2.40 | 3.96 | 1.21 | 52 | 0 | 0.070 | 0.000 | 69 | 98 |
| 7 | 4.73 | 2.25 | 3.83 | 1.26 | 96 | 0 | 0.000 | 0.018 | 70 | 98 |
| 8 | 4.93 | 2.40 | 4.27 | 1.21 | 82 | 0 | 0.000 | 0.000 | 69 | 98 |
| 9 | 4.80 | 2.26 | 4.45 | 1.26 | 24 | 0 | 0.000 | 0.018 | 68 | 98 |
| 10 | 4.83 | 2.40 | 3.89 | 1.21 | 76 | 0 | 0.000 | 0.000 | 68 | 98 |
| 11 | 4.94 | 2.26 | 4.34 | 1.26 | 40 | 0 | 0.000 | 0.000 | 68 | 98 |
| 12 | 4.85 | 2.40 | 4.24 | 1.20 | 33 | 0 | 0.001 | 0.000 | 70 | 98 |
| 13 | 4.76 | 2.40 | 3.86 | 1.21 | 47 | 0 | 0.000 | 0.000 | 71 | 98 |
| 14 | 4.62 | 2.41 | 3.85 | 1.21 | 50 | 0 | 0.000 | 0.000 | 69 | 98 |
| 15 | 4.91 | 2.25 | 4.03 | 1.20 | 67 | 0 | 0.000 | 0.000 | 71 | 98 |
| **Media** | **4.80** | **2.33** | **4.15** | **1.22** | **51.2** | **0.0** | **0.009** | **0.006** | **68.9** | **98.0** |

**Verificación de la ronda 2.** El elemento LCP pasa a ser el `<img>` del hero, servido por la propia landing, y las tres comprobaciones se cumplen.

![Ronda 2: la imagen LCP se descubre en el HTML y tiene fetchpriority=high](assets/chapter-8/e-01/lcp-discovery-round-2-B.png)
