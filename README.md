Alumna:
González Eliana

Propósito del proyecto:
El siguiente proyecto tiene como finalidad la automatización de flujos básicos de navegación web de la página Saucedemo.com

Las tecnologías utilizadas son:
Python como lenguaje principal
Pytest para estructura de testing
Selenium WebDriver para automatización
Git y GitHub para control de versiones

Cómo ejecutar las pruebas:
-Automatización de login
Ejecutar en la terminal:
pytest tests/test_saucedemo.py::test_login -v

-Navegación y validación de catálogo
Ejecutar en la terminal:
pytest tests/test_saucedemo.py::test_catalogo_productos -v

-Interacción con productos
Ejecutar en la terminal:
pytest tests/test_saucedemo.py::test_agregar_al_carrito -v 
