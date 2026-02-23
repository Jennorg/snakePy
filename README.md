# SnakePy 🐍

Un clásico juego de Snake desarrollado en Python utilizando la librería [Arcade](https://api.arcade.academy/).

## 🎮 Cómo jugar

- **Objetivo:** Cómete la comida (círculos rojos) para hacer crecer tu serpiente.
- **Controles:** Utiliza las flechas del teclado o las teclas `W`, `A`, `S`, `D` para cambiar la dirección de la serpiente.
- **Game Over:** El juego termina si la serpiente choca contra los bordes de la pantalla.

## 🛠️ Tecnologías

- Python 3.x
- [Arcade Library](https://api.arcade.academy/)

## 🚀 Instalación y Uso

1. **Asegúrate de tener Python instalado.**
2. **Crear y activar un entorno virtual (recomendado):**
   ```bash
   python -m venv .venv
   
   # Activar en Windows:
   .venv\Scripts\activate
   
   # Activar en macOS/Linux:
   source .venv/bin/activate
   ```
3. **Instalar la librería Arcade:**
   ```bash
   pip install arcade
   ```
4. **Ejecutar el juego:**
   Ubicado en la carpeta raíz del proyecto, ejecuta:
   ```bash
   python src/main.py
   ```

## 📂 Estructura del Proyecto

- `src/main.py`: Punto de entrada del juego, inicializa la ventana.
- `src/core/game_view.py`: Contiene la lógica principal del juego, controlando cuándo se actualizan y se dibujan las entidades.
- `src/entitties/snake.py`: Maneja el núcleo lógico de la serpiente, su movimiento en grilla, colisiones y crecimiento.
- `src/entitties/food.py`: Lógica para renderizar y generar la comida en coordenadas aleatorias ajustadas a la grilla.
