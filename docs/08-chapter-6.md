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

![testing-backend-project](../assets/chapter-6/testing-suites/testing-backend-project.png)

![pass-test](../assets/chapter-6/testing-suites/pass-test.png)

*Prueba de persistencia de Payments*

![payments-bc-test](../assets/chapter-6/core-entities-tests/payments-bc-test.png)
![payments-test-suceed](../assets/chapter-6/core-entities-tests/payments-test-suceed.png)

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

![integration1](../assets/chapter-6/integration-tests/integration1.png)
![integration2](../assets/chapter-6/integration-tests/integration2.png)

*Ejecución de las pruebas de integración, resumen por clase*

![integration-run-by-class](../assets/chapter-6/integration-tests/integration-run-by-class.png)

*Ejecución de las pruebas de integración, detalle de las 35 pruebas*

![integration-run-detail](../assets/chapter-6/integration-tests/integration-run-detail.png)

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

![Integración web ↔ backend](../assets/chapter-6/integration-tests/web-backend-integration-run.png)

##### Aplicación móvil (flutter_test)

La prueba `test/integration/auth_flow_integration_test.dart` usa el `ApiClient` real de la aplicación (paquete `http`) contra el backend. Solo se simula el almacén seguro de la sesión del dispositivo, que no existe en un test. Se corre con `flutter test test/integration --dart-define=API_BASE_URL=http://127.0.0.1:10000/api/v1`: 5 pruebas aprobadas.

![Integración móvil ↔ backend](../assets/chapter-6/integration-tests/mobile-backend-integration-run.png)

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

![Ejecución de las tres suites de pruebas](../assets/chapter-6/testing-suites/test-suites-run.png)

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

![StaffControllerTest](../assets/chapter-6/core-system-tests/StaffControllerTest.png)

En el frontend, se validó el login/registro con campos de prueba y los resultados fueron los esperados.

![testing-frontend](../assets/chapter-6/testing-suites/testing-frontend.png)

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

![Resumen de SonarQube del backend](../assets/chapter-6/static-analysis/sonarqube-backend.png)

![Resumen de SonarQube del frontend](../assets/chapter-6/static-analysis/sonarqube-frontend.png)

![Resumen de SonarQube de la landing page](../assets/chapter-6/static-analysis/sonarqube-landing.png)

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

![Listado de hoteles](../assets/chapter-6/heuristic-review/guest-hotels.jpg)

**Problema 2 (severidad 3).** *Tarea 3.* Cada tarjeta muestra tipo, número, descripción, comodidades y precio, pero no el hotel. Con varios hoteles, el huésped no sabe dónde está la habitación 101. *Recomendación:* incluir el nombre del hotel y la ciudad en cada tarjeta y permitir filtrar por hotel.

![Listado de habitaciones](../assets/chapter-6/heuristic-review/guest-rooms.jpg)

**Problema 3 (severidad 3).** *Tareas 4 y 5.* Desde el detalle de la habitación 101, el botón «Buscar fechas y reservar» lleva a un formulario que pide hotel, llegada y salida, y no repite qué habitación se está reservando. La habitación elegida solo se conserva en la dirección de la página (parámetro `roomId`). *Recomendación:* mostrar un resumen de la habitación elegida (tipo, número, hotel, precio por noche) en la parte superior del formulario.

![Detalle de la habitación](../assets/chapter-6/heuristic-review/guest-room-detail.jpg)

![Formulario de búsqueda de fechas](../assets/chapter-6/heuristic-review/guest-booking-search.jpg)

**Problema 4 (severidad 3).** *Acceso a la aplicación.* La medición con Lighthouse del 09/11/2026 (sección 7.4.2) dio 88 en accesibilidad para el login: contraste insuficiente entre texto y fondo, atributos `aria-*` que no coinciden con sus roles y ausencia de un elemento de referencia `main`. *Recomendación:* ajustar los colores para alcanzar la relación de contraste 4.5:1, corregir los roles y envolver el contenido en `main`.

**Problemas 5 y 6 (severidad 2).** *Tareas 2 y 3.* El filtro por tipo muestra un campo vacío y su etiqueta aparece debajo; el buscador de hoteles no tiene etiqueta visible. *Recomendación:* etiquetas sobre los controles, valor inicial «Todos los tipos» y el icono de búsqueda dentro del campo.

**Problema 7 (severidad 2).** *Tareas 2 y 3.* Las habitaciones visibles no tienen foto y una de las tarjetas de hotel muestra una imagen que parece una captura de un documento. *Recomendación:* cargar fotos reales de hoteles y habitaciones y definir un formato mínimo de imagen en el alta.

**Problema 8 (severidad 1).** *Tarea 2, en móvil.* El título de la lista de hoteles queda con un margen izquierdo mayor que el resto del contenido.

![Hoteles en móvil](../assets/chapter-6/heuristic-review/guest-hotels-mobile.jpg)

**Problema 9 (severidad 2).** *Acceso a la aplicación.* Lighthouse reportó 83 en SEO para el login por falta de `meta description` y porque `/robots.txt` devuelve `index.html`, debido a la regla de reescritura de `vercel.json`. *Recomendación:* añadir la `meta description` y servir un `robots.txt` válido como archivo estático.

**Pantallas evaluadas**

![Panel de inicio del huésped](../assets/chapter-6/heuristic-review/guest-dashboard.jpg)

![Panel de inicio en móvil](../assets/chapter-6/heuristic-review/guest-dashboard-mobile.jpg)

![Mis reservas sin reservas](../assets/chapter-6/heuristic-review/guest-bookings-empty.jpg)

![Clima de mi habitación sin estadía activa](../assets/chapter-6/heuristic-review/guest-room-climate-empty.jpg)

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

![Aviso al pulsar «Descargar la app»](../assets/chapter-6/ux-audit/landing-profile-roi.jpg)

*Recomendación:* mientras la app no esté publicada, rotular el botón como «App próximamente» o reemplazarlo por «Avísame cuando esté disponible».

**PROBLEMA #2: El formulario de demostración pide más datos de los necesarios**

Severidad: 2

Heurística violada: Usability - Flexibilidad y eficiencia de uso

*Problema:* para pedir una demostración hay que completar nombre, apellido, nombre del hotel, cargo, correo, tipo de alojamiento, número de habitaciones y «¿Cómo nos conociste?». Los mensajes de error son claros, pero ocho campos obligatorios alargan el primer contacto y algunos (cargo, origen) no son necesarios para agendar la llamada.

![Formulario de demostración con los campos obligatorios vacíos](../assets/chapter-6/ux-audit/landing-demo-form-errors.jpg)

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

![Casos de éxito con la etiqueta «Caso ilustrativo»](../assets/chapter-6/ux-audit/landing-stories.jpg)

*Recomendación:* titular la sección «Cómo se aplica SmartStay» hasta publicar el primer caso real autorizado.

**PROBLEMA #5: Enlaces pequeños en el pie de página móvil**

Severidad: 1

Heurística violada: Inclusive Design - Proporciona experiencias comparables

*Problema:* en un celular de 390 px de ancho, los enlaces del pie («Para ti», «Producto», «Precios», «Iniciar sesión», etc.) miden 19 px de alto. Las pautas WCAG 2.2 (criterio 2.5.8) piden un área táctil de al menos 24 × 24 px, por lo que es fácil tocar el enlace equivocado.

![Pie de página en móvil](../assets/chapter-6/ux-audit/landing-footer-mobile.jpg)

*Recomendación:* aumentar el relleno vertical de los enlaces del pie hasta al menos 24 px de alto.

**PROBLEMA #6: Fotos inconsistentes en el equipo fundador**

Severidad: 1

Heurística violada: Usability - Consistencia y estándares

*Problema:* cuatro integrantes aparecen con foto y uno con un círculo con sus iniciales.

*Recomendación:* usar foto para todos los integrantes o iniciales para todos.

**Aspectos positivos observados:** el hero se entiende en una lectura y ofrece dos caminos claros (administrador u huésped); la página cambia entre español e inglés sin recargar; el formulario explica qué campo falta; todas las imágenes tienen texto alternativo; no hay desplazamiento horizontal en el celular; y el contenido principal aparece en 2.33 s en un celular simulado (E-01, 8.4.1).

![Primera vista en móvil](../assets/chapter-6/ux-audit/landing-mobile-top.jpg)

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
