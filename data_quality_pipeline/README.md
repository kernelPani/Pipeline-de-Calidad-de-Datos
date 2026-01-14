# 🛡️ Pipeline de Calidad de Datos de Clientes

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-ff4b4b)
![Pandas](https://img.shields.io/badge/Pandas-Data-150458)

Este proyecto es una solución integral para automatizar la **validación, limpieza y análisis** de datos de clientes. Utiliza un pipeline modular en Python que ingesta datos, valida esquemas con reglas de negocio, detecta anomalías (outliers) usando Inteligencia Artificial, y presenta todo en un **Dashboard Interactivo Web**.

![Dashboard Preview](docs/dashboard_preview.png)
*(Asegúrate de colocar una captura de pantalla de tu app aquí guardándola como docs/dashboard_preview.png)*

## 🚀 Características Principales

*   **Validación de Esquema Rigurosa**: Verifica tipos de datos, rangos numéricos y formatos (ej. email válido) usando `Pandera`.
*   **Detección Inteligente de Anomalías**: Utiliza `Isolation Forest` (Machine Learning) para identificar clientes con comportamientos atípicos (ingresos extremos, edades imposibles, etc.).
*   **Interfaz Web Interactiva**: Dashboard construido con **Streamlit** para cargar archivos y visualizar resultados sin tocar código.
*   **Reportes Automáticos**: Genera archivos CSV listos para usar (`datos_limpios.csv`, `registros_invalidos.csv`).

## 🛠️ Tecnologías

*   **Python 3.10+**: Lenguaje base.
*   **Streamlit**: Interfaz gráfica web.
*   **Pandas & Pandera**: Manipulación y validación de datos.
*   **Scikit-Learn**: Algoritmos de ML para detección de outliers.
*   **Plotly**: Gráficos interactivos.

## 📂 Estructura del Proyecto

```text
data_quality_pipeline/
├── data/
│   ├── input/                # Coloca aquí tus archivos CSV/Excel
│   └── output/               # Aquí aparecerán los resultados procesados
├── src/
│   ├── ingestion.py          # Módulo de carga y normalización
│   ├── validation.py         # Lógica de validación (Reglas de Negocio)
│   ├── detection.py          # Detección de Outliers (AI)
│   └── reporting.py          # Generación de reportes
├── app.py                    # Aplicación Web (Frontend)
├── main.py                   # Script de ejecución por consola (Backend)
├── generate_data.py          # Generador de datos sintéticos para pruebas
└── requirements.txt          # Dependencias del proyecto
```

## 📦 Instalación

1.  **Clonar el repositorio**:
    ```bash
    git clone https://github.com/tu-usuario/data-quality-pipeline.git
    cd data-quality-pipeline
    ```

2.  **Crear un entorno virtual (recomendado)**:
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Instalar dependencias**:
    ```bash
    pip install -r requirements.txt
    ```

## 🎮 Uso

### Opción 1: Interfaz Web (Recomendada)
Para usar el dashboard visual:
```bash
streamlit run app.py
```
Esto abrirá tu navegador en `http://localhost:8501`. Simplemente arrastra tu archivo CSV o Excel.

### Opción 2: Línea de Comandos
Para procesar archivos en lote sin interfaz gráfica:
```bash
python main.py
```

## 🧪 Pruebas
El proyecto incluye un script para generar datos de prueba con errores intencionales:
```bash
python generate_data.py
```
Esto creará `data/input/customers_synthetic.csv`.

## 📄 Licencia
Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE.md](LICENSE.md) para detalles.

---
Desarrollado con ❤️ para mejorar la calidad de datos.
