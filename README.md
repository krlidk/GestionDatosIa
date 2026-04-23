# Data Cleaning Script - Proyecto Experiencia VR

Este proyecto contiene un pipeline de limpieza y transformación de datos en Python para procesar un dataset de experiencias de Realidad Virtual con inconsistencias estructurales, nulos y valores fuera de rango.

## Archivos del Proyecto
- `limpiador_Datos.py`: Script principal modularizado y optimizado.
- `data/raw/data.csv`: Archivo de entrada con datos crudos sobre sesiones de VR.
- `data/processed/clean_data.csv`: Archivo de salida refinado, con tipos de datos corregidos y variables derivadas.
- `README.md`: Documentación técnica del flujo.

## Flujo General del Script

El *script* está diseñado siguiendo principios de modularidad para facilitar su mantenimiento en el entorno académico y profesional:

1. **`validacion_inicial(df)`**: 
   - Realiza un diagnóstico del *dataset* crudo reportando el conteo de valores nulos, strings vacíos y duplicados exactos.
   - Registra mediante `logging` el *Tamaño/Shape* inicial para asegurar la trazabilidad del proceso.

2. **`limpiar_datos(df)`**: 
   - **Eliminación de redundancia**: Suprime registros duplicados exactos (donde toda la fila es idéntica).
   - **Depuración de incompletos**: Elimina filas con valores nulos o celdas vacías para garantizar un análisis sin sesgos.
   - **Tratamiento de Atípicos/Outliers**: Filtra la columna `Age` para conservar únicamente registros dentro de un rango biológico lógico (0 a 120 años), eliminando errores de ingreso de datos.

3. **`transformar_datos(df)`**:
   - **Transformación 1:** Estandarización de texto. Convierte la columna `Gender` a *Title Case* y la columna `VRHeadset` a *UPPERCASE* para normalizar las categorías.
   - **Transformación 2:** Formateo numérico y de tipos. Redondea la columna `Duration` a 2 decimales y realiza el casteo de variables de control (`UserID`, `Age`, `MotionSickness`, `ImmersionLevel`) a tipo entero (`int`).
   - **Transformación 3:** Ingeniería de características (*Feature Engineering*). 
     - Crea `Sickness_Level` categorizando el mareo en Low, Medium y High.
     - Crea `ExperienceQuality` combinando de forma inversa el mareo con el nivel de inmersión para clasificar la sesión como `Bad`, `Medium` o `Good`.

4. **`validacion_post(df)`**:
   - Genera un balance final que certifica la integridad de los tipos de datos y muestra una previsualización de las nuevas columnas calculadas antes de la exportación.

## Ejecución
Para procesar los datos de Realidad Virtual, simplemente ejecuta desde tu terminal:
```bash
python limpiador_Datos.py