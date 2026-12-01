## Conclusiones

Durante el desarrollo del proyecto se identificó que la operación hotelera de establecimientos medianos y boutique enfrenta una gestión fragmentada y manual: procesos de check-in/check-out con colas en recepción, habitaciones sin monitoreo ni control remoto, y personal operativo sin visibilidad en tiempo real del estado de las habitaciones. Esta situación, descrita en el Capítulo I mediante la técnica 5W+2H, se traduce en una pérdida estimada del 15% al 20% de la productividad operativa y en una experiencia del huésped desconectada de los servicios del hotel.

Frente a este problema, la startup Movildev plantea el producto SmartStay, que integra en una sola solución el check-in digital con control de acceso, el control del entorno de la habitación mediante IoT y aplicaciones móviles diferenciadas para el staff operativo (Android/Kotlin) y para el huésped (Flutter), soportadas por un backend RESTful y un gateway IoT. La propuesta busca reducir los tiempos de espera, optimizar la asignación de tareas del personal y ofrecer al huésped autonomía sobre su estancia.

Las entrevistas del Capítulo II aportan indicios del problema sobre una muestra pequeña: el 75 % de 4 huéspedes señaló las esperas en recepción como principal frustración, y el 33.3 % de 3 administradores trabaja con Excel y WhatsApp frente a un 66.7 % con sistema propio. El producto construido atiende la gestión de hoteles, habitaciones, estados, reservas y pagos. En cambio, el check-in digital quedó fuera del backlog y el control del entorno solo existe como emulador en la API, por lo que esos puntos del problema siguen sin resolverse.

En los Capítulos VI y VII se documentaron pruebas unitarias, de integración y de comportamiento, análisis estático y una inspección heurística. El backend cuenta con integración continua (formato, auditoría de dependencias, compilación sin advertencias y pruebas), con 265 pruebas superadas en la ejecución del 07/10/2026, publicación de una imagen Docker firmada y despliegue en Render condicionado a los *checks*. La landing page y la aplicación web se publican en Vercel. Quedan brechas: los repositorios web y móvil no tienen integración continua integrada y las sesiones con usuarios de E-02 y E-03 no se han realizado.

En el Capítulo VIII, el equipo comparó la versión original de SmartStay (A) con la versión construida durante el ciclo (B), con hipótesis que fijan cuánto debe mejorar B. El experimento E-01 confirmó su hipótesis: el LCP móvil de la landing page bajó de 4.80 s en A a 2.33 s en B, una reducción de 51.6 % frente a la meta de 30 % (p < 0.001). La primera medición solo había logrado 11.4 %; el equipo no cambió la meta, sino que identificó con Lighthouse que el elemento más lento era la imagen del hero, la optimizó y volvió a medir. La lección es que una mejora se demuestra con una meta fijada antes de medir y con el elemento que realmente limita el resultado, no con la suma de cambios generales. La auditoría de experiencia de usuario de la landing page (6.4.2) encontró seis problemas; cuatro se corrigieron y desplegaron el mismo día, incluido el botón de descarga, que ahora entrega el APK publicado de la aplicación móvil.

Como recomendaciones, se propone ejecutar las sesiones cruzadas de E-02 (reserva por fechas con resumen del total) y E-03 (mapa de habitaciones con filtro por estado) con 10 participantes cada una, verificar que el formulario de la landing registra el 100 % de las solicitudes (Q-04) y confirmar el LCP con visitantes reales (Q-07). Además, conviene reducir los campos obligatorios del formulario de demostración, lo que exige una migración de la base de datos, corregir la accesibilidad del login, publicar los términos y condiciones, integrar `ci.yml` en los repositorios web y móvil y repartir la implementación entre todos los integrantes. R-04 y R-05 se retoman cuando el control del entorno y el check-in digital entren al alcance.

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
