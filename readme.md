# Chinook – Validación de datos con SQL y Pytest

Proyecto de validación automatizada de calidad de datos sobre la base de datos [Chinook](https://github.com/lerocha/chinook-database), que simula una tienda de música digital con clientes, facturas y líneas de compra. Cada regla de calidad es una consulta SQL ejecutada como test con **Python, SQLite y Pytest**.

## 🎯 Objetivo

- Verificar la integridad de los datos de clientes y facturas.
- Detectar valores nulos, duplicados, registros huérfanos y totales que no cuadran.
- Automatizar las validaciones para poder repetirlas en cada cambio de la base.

## 🛠️ Tecnologías

| Herramienta | Uso |
|---|---|
| Python 3.14 | Lenguaje de las pruebas |
| SQLite (`sqlite3`) | Motor de base de datos, incluido en Python |
| SQL | Consultas de validación |
| Pytest | Framework de pruebas, fixtures y ejecución |
| Git y GitHub | Control de versiones |

## 🗂️ Estructura del proyecto

```
sql-data-validation-chinook/
├── data/
│   └── Chinook_Sqlite.sqlite    # Base de datos de prueba
├── tests/
│   ├── conftest.py              # Conexión compartida a la base (fixture)
│   ├── test_validacion_datos.py
│   ├── test_duplicate_email.py
│   ├── test_orphan_keys.py
│   └── test_total_invoice_amount_matches_line_items.py
├── requirements.txt
└── README.md
```

## ✅ Validaciones

| ID | Tipo | Regla de calidad | Técnica SQL | Estado |
|---|---|---|---|---|
| DV-01 | Completitud | Ningún cliente tiene el email vacío (`NULL`) | `WHERE ... IS NULL` + `COUNT` | ✅ |
| DV-02 | Unicidad | Ningún email de cliente está repetido | `GROUP BY` + `HAVING COUNT(*) > 1` | ✅ |
| DV-03 | Integridad referencial | Toda factura pertenece a un cliente existente | `LEFT JOIN` + `WHERE ... IS NULL` | ✅ |
| DV-04 | Consistencia | El total de cada factura coincide con la suma de sus líneas | `JOIN` + `SUM` + `ROUND` + `HAVING` | ✅ |

> Estados: ✅ Pasa · ❌ Falla (hallazgo)

**Resultado de la ejecución:** 4 de 4 validaciones pasan.

## 🔎 Hallazgos

Las cuatro reglas se cumplen: no se encontraron nulos, duplicados, registros huérfanos ni descuadres en los totales. Un resultado limpio también es valioso: confirma la calidad actual de los datos y deja las validaciones listas para detectar regresiones si la base cambia.

## ▶️ Cómo ejecutar el proyecto

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/Jankee-max/sql-data-validation-chinook.git
   cd sql-data-validation-chinook
   ```
2. Crear y activar un entorno virtual:
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```
3. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Ejecutar las validaciones:
   ```bash
   pytest -v
   ```

No hace falta instalar un servidor de base de datos: SQLite viene incluido en Python y la base es un solo archivo dentro de `data/`.

## 📚 Aprendizajes

**Sobre SQL**
- `GROUP BY` agrupa filas y `HAVING` filtra esos grupos. Con `HAVING COUNT(*) > 1` se encuentran valores repetidos.
- Un `LEFT JOIN` conserva todas las filas de la tabla izquierda aunque no tengan pareja. Si la columna de la derecha queda en `NULL`, el registro está huérfano.
- Al comparar montos en decimales conviene usar `ROUND`, porque las operaciones con decimales pueden dejar diferencias mínimas que no son errores reales.

**Sobre pruebas y calidad de datos**
- Cada validación responde a una dimensión de calidad: completitud, unicidad, integridad referencial y consistencia.
- Convertir consultas SQL en tests permite repetir las validaciones con un solo comando, en vez de revisar los datos a mano.
- Que todas las validaciones pasen no significa que no hayan servido: protegen la base contra errores en cambios futuros.

**Sobre Pytest**
- Un *fixture* prepara lo que el test necesita (aquí, abrir la conexión) y lo limpia al terminar (cerrarla), gracias a `yield`.
- `conftest.py` comparte fixtures con todos los tests de la carpeta, sin repetir código ni importarlo.
- Pytest solo encuentra archivos y funciones que empiezan con `test_`; un archivo sin función `def test_...` no ejecuta nada.


**¿Qué es la validación de datos y por qué la hace un QA?**
Es verificar que los datos cumplan reglas de calidad: que estén completos, que no se repitan, que las relaciones entre tablas sean correctas y que los cálculos cuadren. Un QA la hace porque muchos errores no se ven en la interfaz: una pantalla puede verse bien y aun así mostrar un total mal calculado o un pedido sin cliente.

**¿Cómo encuentras registros huérfanos?**
Con un `LEFT JOIN` desde la tabla hija hacia la padre, por ejemplo de facturas hacia clientes, y filtrando donde la clave del padre es `NULL`. Esas son las facturas cuyo cliente no existe.

**¿Cuál es la diferencia entre `WHERE` y `HAVING`?**
`WHERE` filtra filas antes de agrupar. `HAVING` filtra los grupos después de un `GROUP BY`, por eso es el que permite condiciones como `COUNT(*) > 1`.

**¿Por qué usaste `ROUND` al comparar los totales?**
Porque los cálculos con decimales pueden dejar diferencias mínimas, como 3.9600000001 contra 3.96. Sin redondear, el test marcaría errores que no existen, es decir, falsos positivos.

**¿Qué harías si una validación fallara?**
Primero revisaría que el error no esté en mi consulta. Luego tomaría los registros que devuelve el test como evidencia y documentaría el hallazgo con la regla incumplida, la consulta para reproducirlo, los registros afectados y el impacto en el negocio.

**¿Para qué sirve `conftest.py`?**
Para compartir fixtures entre varios archivos de tests. Aquí guarda la conexión a la base, así cada archivo solo contiene su validación.

## 👤 Autor

**Sebastián Carmona Espinal** – QA Engineer
[GitHub](https://github.com/Jankee-max) · [LinkedIn](https://www.linkedin.com/in/sebastian-carmona-espinal7)