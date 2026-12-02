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

![Ronda 1: la imagen LCP no se descubre en el HTML inicial](../assets/chapter-8/e-01/lcp-discovery-round-1-B.png)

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

![Ronda 2: la imagen LCP se descubre en el HTML y tiene fetchpriority=high](../assets/chapter-8/e-01/lcp-discovery-round-2-B.png)
