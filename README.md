# Finpay - Landing Page con Reflex

## ¿De qué trata este proyecto?

Este proyecto es la **Actividad 5** de la materia de Desarrollo Web. 
La idea era tomar un diseño de una landing page profesional y recrearla 
usando **Reflex**, que es un framework de Python que te permite construir 
páginas web completas sin escribir HTML ni JavaScript directamente, 
todo se hace en Python puro.

El diseño que escogí se llama **Finpay**, una landing page de una empresa 
fintech (finanzas + tecnología). Lo encontré en Dribbble, que es una 
plataforma donde diseñadores publican sus trabajos.

🔗 Diseño original: https://dribbble.com/shots/24820686-Finpay-Fintech-Landing-Page

## Vista del diseño original

![Diseño original de Finpay en Dribbble](assets/finpay_original.png)

## ¿Qué herramientas usé?

- **Python 3.11** — el lenguaje de programación base
- **Reflex** — el framework para construir la web con Python
- **VS Code** — el editor de código
- **Git y GitHub** — para guardar el proyecto y compartirlo

## ¿Cómo está estructurada la página?

La landing tiene estas secciones, en orden:

1. **Navbar** — barra de navegación con el logo, links y botones de Login y Sign Up
2. **Hero** — la sección principal con el título, descripción, formulario de email y una tarjeta de pago animada
3. **Features** — cuatro tarjetas explicando las funciones principales (transferencias, múltiples cuentas, seguridad, analytics)
4. **Stats** — una banda oscura con estadísticas de la empresa
5. **Pricing** — tres planes de precios (Starter, Growth, Enterprise)
6. **CTA** — llamado a la acción final con otro formulario
7. **Footer** — links organizados y copyright

## ¿Cómo funciona Reflex exactamente?

Lo que hace Reflex es que tú escribes componentes en Python, y él por 
detrás los convierte en React (JavaScript). Así que en vez de escribir 
`<div>` o `<button>` en HTML, tú escribes `rx.box()` o `rx.button()` 
en Python y Reflex se encarga del resto.

Por ejemplo, un botón normal en HTML sería:
```html
<button style="background-color: teal;">Sign Up</button>
```

En Reflex se escribe así:
```python
rx.button("Sign Up", background_color="#0D9488", color="white")
```

## ¿Cómo manejé la interactividad?

Reflex usa un concepto llamado **State** (estado). El estado es básicamente 
una clase de Python donde guardas variables que pueden cambiar cuando el 
usuario hace algo.

En este proyecto el State hace dos cosas:
- Guarda lo que el usuario escribe en el input del email
- Cuando el usuario hace clic en "Get Started", cambia el formulario 
  por un mensaje de confirmación

Eso se logra con `rx.cond()`, que es como un if/else pero dentro de los 
componentes visuales.

## ¿Cómo corro el proyecto localmente?

Primero instala las dependencias:

```bash
pip install reflex
```

Luego entra a la carpeta del proyecto y corre:

```bash
reflex run
```

Abre tu navegador en **http://localhost:3000** y listo.

## ¿Qué aprendí con este proyecto?

- Cómo pensar una página web en términos de componentes reutilizables
- Cómo usar Reflex para construir layouts con `rx.hstack`, `rx.vstack` 
  y `rx.flex` (equivalentes a flexbox en CSS)
- Cómo manejar estado reactivo con `class State(rx.State)`
- Cómo aplicar estilos directamente desde Python (colores, tipografías, 
  hover effects, transiciones)
- Cómo usar Git para versionar el proyecto y subirlo a GitHub

## Estructura de archivos

```
finpay/
├── finpay.py          # toda la aplicación, componentes y lógica
├── rxconfig.py        # configuración de Reflex
├── requirements.txt   # dependencias
├── assets/
│   └── finpay_original.png   # captura del diseño original
└── README.md          # este archivo
```
Mi pagina de reflex 
https://build.reflex.dev/project/64a11db1-907e-4a41-a578-b1e288e0455a/app/22098f1b-ffce-4933-b135-d9ee0082e570/
