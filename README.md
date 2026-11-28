# Programación Orientada a Objetos con Python (Py111)

[Python](https://www.python.org/) [Codespaces](https://github.com/features/codespaces) [License](LICENSE)

> Estado: ✅ Curso Activo | Nivel: Intermedio

Este repositorio contiene el material oficial del curso **Py111**, enfocado exclusivamente en el paradigma de Programación Orientada a Objetos (POO) con Python 3.12. Es la continuación directa del curso introductorio [Py101](https://github.com/PythonistaMX/py101).

## 🗺️ Ruta de Aprendizaje

Este curso forma parte de la serie **Fundamentos de Python (py1xx)**:

| Curso | Título | Estado |
| :---: | :--- | :--- |
| **py101** | Introducción a Python 3 | Prerrequisito |
| **py111** | **POO con Python 3** | **✅ Este curso** |
| **py121** | Biblioteca estándar de Python | Siguiente paso |
| **py131** | Estructuras de Datos y Algoritmia | Especialización |
| **py141** | Acceso a Datos con Python | Aplicación práctica |

## 🚀 Acerca del Curso

Un programa diseñado para profundizar en el diseño y arquitectura de software utilizando objetos. Al completarlo serás capaz de:

*   Comprender y aplicar los principios de la **Programación Orientada a Objetos**.
*   Dominar el uso de **clases, objetos, métodos y atributos**.
*   Implementar **herencia, polimorfismo y encapsulamiento** de manera efectiva.
*   Utilizar características avanzadas como **decoradores, propiedades y mixins**.
*   Diseñar software robusto utilizando **clases abstractas e interfaces**.
*   Gestionar datos con **Dataclasses** y **persistencia de objetos**.
*   Introducirte en los **patrones de diseño** más comunes.
*   Elegir entre **composición y herencia**, y aprovechar el **polimorfismo**.
*   Definir la representación y la igualdad de tus objetos, y usar **`__slots__`**, **enumeraciones** y **protocolos**.

## 📅 Temario y Estructura

El contenido está dividido en cuadernos (notebooks) progresivos:

### 📚 Contenidos

*   `01` - [Clases, objetos e instancias](01_clases_objetos_instancias.ipynb)
*   `02` - [Type Hints](02_type_hints.ipynb)
*   `03` - [Atributos](03_atributos.ipynb)
*   `04` - [Métodos](04_metodos.ipynb)
*   `05` - [Atributos y métodos especiales](05_atributos_y_metodos_especiales.ipynb)
*   `06` - [Interfaces, implementaciones y encapsulamiento](06_interfaces_implementaciones_y_encapsulamiento.ipynb)
*   `07` - [Propiedades](07_propiedades.ipynb)
*   `08` - [Métodos de clase y estáticos](08_metodos_de_clase_y_estaticos.ipynb)
*   `09` - [Herencia](09_herencia.ipynb)
*   `10` - [Mixins](10_mixins.ipynb)
*   `11` - [Clases abstractas y Duck Typing](11_clases_abstractas_y_duck_typing.ipynb)
*   `12` - [Excepciones personalizadas](12_excepciones_personalizadas.ipynb)
*   `13` - [Persistencia de objetos](13_persistencia_de_objetos.ipynb)
*   `14` - [Dataclasses](14_dataclasses.ipynb)
*   `15` - [Patrones de diseño](15_patrones_de_diseno.ipynb)
*   `16` - [Representación e igualdad de objetos](16_representacion_e_igualdad_de_objetos.ipynb)
*   `17` - [El atributo especial `__slots__`](17_slots.ipynb)
*   `18` - [Composición frente a herencia](18_composicion_frente_a_herencia.ipynb)
*   `19` - [Polimorfismo](19_polimorfismo.ipynb)
*   `20` - [Enumeraciones](20_enumeraciones.ipynb)
*   `21` - [Protocolos](21_protocolos.ipynb)

## 🛠️ Instalación y Uso

¡Olvídate de configurar entornos locales complejos! Este repositorio está configurado para **GitHub Codespaces** y para [contenedores de desarrollo](https://containers.dev/) de *Visual Studio Code*. No se usa una máquina virtual.

1.  Haz clic en el botón **"Code"** (verde) arriba a la derecha.
2.  Ve a la pestaña **"Codespaces"**.
3.  Haz clic en **"Create codespace on main"**.

El entorno se iniciará automáticamente con *Python* (según `.devcontainer/devcontainer.json`), las dependencias de `requirements.txt` y las extensiones de *Jupyter*. Abre los *notebooks* y ejecútalos en ese contenedor.

También puedes abrir el repositorio en *VS Code* y elegir **Reopen in Container**. *Jupyter* corre dentro del contenedor.

### Ejecución Local (Opcional)

Si prefieres trabajar en tu máquina:

1.  **Clonar el repositorio**
    ```bash
    git clone https://github.com/PythonistaMX/py111.git
    cd py111
    ```

2.  **Crear entorno virtual (Recomendado)**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # En Windows: venv\Scripts\activate
    python -m pip install -r requirements.txt
    ```

3.  **Iniciar Jupyter**
    ```bash
    # (Asegúrate de tener jupyter instalado o instálalo con pip install jupyter)
    jupyter lab
    ```

## 📝 Licencia

Este material es desarrollado y mantenido por José Luis Chiquete Valdivieso.

Este proyecto está bajo la licencia **Creative Commons Atribución 4.0 Internacional (CC-BY 4.0)**.

Eres libre de:

*   ✅ Compartir el material en cualquier medio o formato
*   ✅ Adaptar, remezclar y crear contenido derivado
*   ✅ Usar con fines comerciales

Con la condición de:

*   📌 **Atribución**: Debes dar crédito apropiado, proporcionar un enlace a la licencia e indicar si se han realizado cambios.

Véase el archivo [LICENSE](LICENSE) para los términos completos.
