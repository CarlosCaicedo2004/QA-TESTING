# QA Portfolio — Carlos Mauricio Caicedo Diago

Portafolio de QA Testing con proyectos reales: pruebas manuales, automatización de interfaz, pruebas de API y exploración con Chrome DevTools. Busco mi primera oportunidad como **QA Tester Junior**.

## Contenido

### 1. Pruebas manuales (`/manual-testing`)
Sobre [SauceDemo](https://www.saucedemo.com), una tienda de práctica.
- [test-plan.md](./manual-testing/test-plan.md): alcance, estrategia y ambiente de pruebas
- [test-cases.csv](./manual-testing/test-cases.csv): más de 25 casos de prueba (login, catálogo, carrito y checkout) con estado y observaciones
- [bug-reports/](./manual-testing/bug-reports/): defectos (`BUG`), mejoras (`MEJ`) y observaciones (`OBS`), cada uno con pasos para reproducir, resultado actual y esperado, severidad y prioridad

### 2. Automatización en SauceDemo (`/automation-selenium-python`)
Python, Selenium y pytest con **Page Object Model**. Siete pruebas para login, carrito y checkout, cuyos nombres llevan el ID del caso manual que automatizan (por ejemplo `test_tc019_checkout_exitoso`).

### 3. Automatización en AutomationExercise (`/automationexercise-tests`)
Mismo enfoque (Selenium, pytest y Page Object Model) sobre [AutomationExercise](https://automationexercise.com). Incluye el flujo completo de registro de usuario: crear la cuenta, verificar el mensaje de confirmación y borrarla al final para dejar el sitio limpio. Usa un correo único en cada ejecución.

### 4. Pruebas de API (`/api-testing-postman`)
Colección de **Postman** con tests automáticos (`pm.test`) sobre la API pública de AutomationExercise: lista de productos, búsqueda con y sin parámetro obligatorio, y login válido e inválido.

## Hallazgos destacados
- [BUG-004](./manual-testing/bug-reports/BUG-004-checkout-con-carrito-vacio.md): se puede completar una compra con el carrito vacío (severidad alta)
- [BUG-007](./manual-testing/bug-reports/BUG-007-api-busqueda-status-200-en-error.md): la API responde HTTP 200 ante peticiones inválidas y deja el error real solo en el cuerpo de la respuesta
- [BUG-008](./manual-testing/bug-reports/BUG-008-redireccion-302-url-inexistente.md): una URL inexistente redirige (302) en vez de devolver un 404

## Cómo ejecutar las pruebas automatizadas
Requisitos: Python y Google Chrome instalados. Dentro de cada carpeta de automatización (`automation-selenium-python` o `automationexercise-tests`):

```
pip install -r requirements.txt
python -m pytest -v
```

## Herramientas
Python, Selenium WebDriver, pytest, Page Object Model, Postman, SQL, Jira, Git y GitHub,
