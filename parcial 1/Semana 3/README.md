# Tarea Semana 3: Programación Tradicional vs. Programación Orientada a Objetos

**Estudiante:** Joel Alexander Zavala Pachay
**Asignatura:** Programación Orientada a Objetos

## Descripción

Este proyecto resuelve el mismo problema con dos enfoques distintos: un **sistema básico de gestión de mascotas** que registra y muestra el nombre, la especie y la fecha de nacimiento de una mascota.

### Estructura

```
Repositorio GitHub
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

### Programa 1: Programación Tradicional (`programacion_tradicional/tradicional.py`)

- Usa solo **variables y funciones**, sin clases ni objetos.
- `registrar_mascota()` pide por teclado el nombre, la especie y la fecha de nacimiento.
- `solicitar_fecha_nacimiento()` comprueba que la fecha tenga el formato dd/mm/aaaa.
- `mostrar_mascota(nombre, especie, fecha_nacimiento)` muestra la información de forma ordenada.

Ejecución:

```bash
cd programacion_tradicional
python tradicional.py
```

### Programa 2: Programación Orientada a Objetos (`programacion_poo/`)

- `mascota.py` define la clase **`Mascota`**:
  - **Atributos:** `nombre`, `especie`, `fecha_nacimiento`.
  - **Métodos:** `mostrar_informacion()` y `hacer_sonido()`, que muestra el sonido según la especie.
  - **Abstracción:** la clase solo guarda los datos y comportamientos que el sistema necesita de una mascota real.
- `main.py` importa la clase, crea **dos objetos** (`mascota1` y `mascota2`) y llama a sus métodos.

Ejecución:

```bash
cd programacion_poo
python main.py
```

## Reflexión: diferencias entre ambos enfoques

En la **programación tradicional** los datos y las funciones están separados. Los datos de la mascota viven en variables sueltas (`nombre`, `especie`, `fecha_nacimiento`) y hay que pasárselos a cada función como parámetros. Para un programa pequeño esto es simple y directo. Pero si quisiéramos manejar muchas mascotas, necesitaríamos más variables o listas, y sería fácil mezclar los datos de una mascota con los de otra.

En la **programación orientada a objetos** los datos (atributos) y las acciones (métodos) están juntos en la clase `Mascota`. Cada objeto guarda su propia información, así que crear una nueva mascota solo requiere una línea (`Mascota("Michi", "Gato", "08/11/2023")`) y cada una "sabe" mostrarse y hacer su sonido. Además, separar el código en `mascota.py` y `main.py` deja el programa más ordenado: la clase se puede reutilizar en otros programas y es más fácil de mantener o ampliar, por ejemplo al agregar nuevos atributos o métodos.

En conclusión, el enfoque tradicional sirve para tareas cortas y lineales, mientras que la POO organiza mejor el código cuando el sistema crece. Modela los elementos del problema como objetos parecidos a los del mundo real, lo que facilita la reutilización, la lectura y el mantenimiento.
