# Job Search Partner

[English](README.md) · **Español** · [Português (Brasil)](README.pt-BR.md)

> **Versión piloto.** Este kit se está probando con sus primeros usuarios. Funciona, pero puede tener asperezas. Tus comentarios son bienvenidos en la pestaña Issues.

Job Search Partner convierte a Claude en tu compañero personal de búsqueda de empleo. Te entrevista, mejora tu CV, encuentra ofertas que encajan con lo que de verdad quieres, las ordena, te envía por email las mejores cada mañana y te ayuda a presentar candidaturas y a preparar entrevistas.

No necesitas saber de tecnología. Claude te pregunta antes de enviar, solicitar o pagar nada.

Funciona en inglés, español y portugués de Brasil, y ya incluye conocimiento del mercado laboral de **Reino Unido, Portugal, España y Brasil**. Para cualquier otro país, investiga el mercado local durante la configuración.

## Cómo funciona

```mermaid
flowchart TD
    A[Abres la carpeta en Claude] --> B[Entrevista: qué quieres, dónde, cuánto]
    B --> C[Búsqueda discreta o abierta]
    C --> D[Revisión del CV y CV mejorado]
    D --> E{Activar el Motor diario?}
    E -- Ahora no --> F[Coach: búsqueda cuando tú la pidas]
    E -- Sí --> G[Alertas de empleo en una etiqueta Job Alerts]
    G --> H[Cada mañana: alertas + búsqueda web + páginas de empresas]
    H --> I[Reglas de puntuación fijas: lista de bloqueo, líneas rojas, rechazos, tus prioridades]
    I --> J[Informe por email: mejores ofertas, salario, enlace al recorrido]
    J --> K[Respondes: investigate 3 7]
    K --> L[Vistazo a fondo: oferta completa, revisión de la empresa]
    F --> M[Ayuda para solicitar: CV adaptado, carta, formulario rellenado hasta Enviar]
    L --> M
    M --> N[Seguimiento y vigilancia del buzón]
    N --> O[Preparación y simulacro de entrevista]
    O --> P[Revisión semanal y ajustes]
    P --> Q[Oferta aceptada: cierre limpio]
```

## Dos formas de usarlo

| | **Coach** | **Motor** |
|---|---|---|
| Configuración | Ninguna | Unos 15 minutos, cuando tu CV esté listo |
| Qué obtienes | Entrevista, revisión del CV, búsquedas cuando las pidas, ayuda con las candidaturas, preparación de entrevistas | Todo lo de Coach, más una búsqueda cada mañana, ordenada y enviada a tu móvil por email, y el seguimiento de los correos de tus candidaturas |
| Necesita | Claude | Claude, Python (Claude puede instalarlo), Gmail o Microsoft 365 conectado a Claude |

Todo el mundo empieza con Coach. Puedes activar el Motor cuando quieras.

## Qué necesitas

- Un **plan de pago de Claude** (Claude Code no forma parte del plan gratuito).
- La **aplicación de escritorio de Claude** para Windows o Mac.
- **Tu propio ordenador.** No uses nunca un portátil, un email ni una red de trabajo para buscar empleo: las empresas suelen poder ver lo que pasa en sus dispositivos.
- Para el Motor: un ordenador encendido la mayoría de las mañanas, con la aplicación de Claude abierta. Si una mañana falla, la siguiente ejecución se pone al día y te lo cuenta.

Las ejecuciones diarias consumen parte del cupo de tu plan de Claude.

## Primeros pasos

Sigue [START-HERE.md](START-HERE.md#empieza-aquí). En resumen: descarga esta carpeta, ábrela en la pestaña Code de la aplicación de Claude y escribe **start**.

## Lo que nunca hará

- Solicitar un empleo, enviar un mensaje, publicar, registrarse o pagar sin tu sí claro. Lo único que envía por su cuenta es tu informe diario, a tu propia dirección de email.
- Pulsar Enviar en una candidatura. Puede rellenar un formulario por ti y se detiene para que lo revises y lo envíes tú.
- Pedirte contraseñas ni guardar números de identidad o datos bancarios.
- Abrir LinkedIn en un navegador ni rastrear ninguna web de empleo. Las ofertas de LinkedIn llegan por los emails de alertas de empleo de la propia LinkedIn, así que tu cuenta nunca corre riesgo.
- Inventar experiencia o cifras para tu CV.
- Mostrarte ofertas de empresas o reclutadores que estén en tu lista de bloqueo.

## Tu privacidad

Todo lo que se refiere a ti (perfil, CV, dirección, seguimiento, informes) se queda en la carpeta `my/` de tu ordenador. Esa carpeta nunca se sube a este proyecto. Claude procesa tu información para hacer el trabajo, bajo tu propia cuenta de Claude y sus condiciones. Consulta [docs/privacy.md](docs/privacy.md).

Cuando termine tu búsqueda, el kit te guía para apagarlo todo y borrar tus datos.

## Qué hay en esta carpeta

| Ruta | Qué es |
|---|---|
| `START-HERE.md` | Cómo empezar |
| `CLAUDE.md` | Instrucciones que Claude sigue en esta carpeta |
| `AGENTS.md` | Lo mismo, para otras herramientas de IA para programar como Codex (solo modo Coach) |
| `phases/` | Guías paso a paso para cada etapa |
| `countries/` | Portales de empleo, convenciones de CV, contratos y salarios de cada país |
| `template/` | Archivos iniciales que se copian en `my/` durante la configuración |
| `scripts/jobsearch.py` | El script de puntuación e informes |
| `docs/` | Privacidad y notas para quienes mantienen el proyecto |
| `my/` | Se crea durante la configuración. Tus archivos. Nunca se comparten. |

## Úsalo con otras herramientas de IA

Las guías son texto plano, así que el modo Coach también funciona en OpenAI Codex y en otras herramientas que leen `AGENTS.md`. El Motor depende de las tareas programadas y de los conectores de correo de Claude, así que necesita Claude.

## Cómo colaborar

Los archivos de países son el sitio más fácil para ayudar: si conoces bien un mercado laboral, las correcciones y los países nuevos son muy bienvenidos. Por favor, no incluyas nunca datos personales de nadie en una incidencia ni en una pull request.

## Licencia

MIT. Consulta [LICENSE](LICENSE).
