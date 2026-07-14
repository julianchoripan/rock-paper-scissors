# Piedra, Papel o Tijera

Juego interactivo de consola donde te enfrentas a la computadora en una partida clásica de "Piedra, Papel o Tijera", desarrollado en Python.

## Descripción

Este programa le pide al usuario que elija una opción (piedra, papel o tijera), genera una elección aleatoria para la computadora, y determina el resultado de la partida según las reglas clásicas del juego.

## Requisitos funcionales

- **RF-1 (Entrada de datos):** El programa pide al usuario que escriba su opción (`piedra`, `papel` o `tijera`).
- **RF-2 (Elección aleatoria):** La computadora elige su opción de forma 100% aleatoria entre las tres disponibles, usando `random.choice`.
- **RF-3 (Validación):** El programa ignora si el usuario escribe en mayúsculas o minúsculas (ej. `Piedra` o `PIEDRA` funcionan igual que `piedra`).
- **RF-4 (Lógica de victoria):** Se evalúa el resultado según las reglas clásicas:
  - Piedra le gana a Tijera.
  - Tijera le gana a Papel.
  - Papel le gana a Piedra.
  - Si ambos eligen lo mismo, es un Empate.
- **RF-5 (Mensaje de salida):** El programa muestra claramente qué eligió el usuario, qué eligió la computadora y el resultado final.

## Requisitos previos

- Tener instalado [Python 3](https://www.python.org/downloads/) (versión 3.6 o superior).

No se necesita instalar ninguna librería externa; el proyecto solo usa el módulo `random`, que viene incluido en Python.

## Cómo ejecutar el programa

1. Clona o descarga este repositorio.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta el siguiente comando:

```bash
python main.py
```

> En algunos sistemas puede que debas usar `python3` en lugar de `python`.

## Cómo se juega

1. Al iniciar, el programa te pedirá que escribas tu opción: `piedra`, `papel` o `tijera`.
2. Puedes escribirla en mayúsculas, minúsculas o mixto — el programa lo interpretará correctamente.
3. La computadora elegirá su opción de forma aleatoria.
4. El programa mostrará ambas elecciones y el resultado de la partida (ganaste, perdiste o empate).

## Ejemplo de ejecución

**Caso 1: Victoria del usuario**

```
=== Juego: Piedra, Papel o Tijera ===

Elige tu arma (piedra, papel o tijera): piedra
La computadora eligió: tijera

--- Resultado ---
¡Ganaste! La piedra aplasta las tijeras. 
```

**Caso 2: Empate**

```
=== Juego: Piedra, Papel o Tijera ===

Elige tu arma (piedra, papel o tijera): PAPEL
La computadora eligió: papel

--- Resultado ---
¡Es un empate! Ambos eligieron papel. 
```

## Conceptos practicados

- **Listas:** para guardar las tres opciones posibles del juego.
- **Módulo `random` (`random.choice`):** para la decisión aleatoria de la computadora.
- **Métodos de texto (`.lower()`):** para normalizar la entrada del usuario y evitar errores por mayúsculas/minúsculas.
- **Estructuras condicionales (`if`, `elif`, `else`):** para comparar las elecciones y determinar el resultado.
- **Manejo de errores (`try`/`except`):** para validar la entrada del usuario de forma robusta.
- **Funciones:** separación de responsabilidades entre la lógica principal (`main`) y la validación de entrada (`input_validator`).

## Estructura del proyecto

```
.
├── main.py       # Código fuente del juego
└── README.md     # Este archivo
```
