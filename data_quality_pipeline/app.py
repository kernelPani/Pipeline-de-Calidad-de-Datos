import streamlit as st
import pandas as pd
import plotly.express as px
from io import BytesIO

# Import our pipeline modules
from src.validation import DataValidator
from src.detection import OutlierDetector

# Page Config
st.set_page_config(
    page_title="Tablero de Calidad de Datos",
    page_icon="🛡️",
    layout="wide"
)

# Custom CSS for "Premium" look
st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    h1, h2, h3 {
        color: #2c3e50;
    }
</style>
""", unsafe_allow_html=True)

def main():
    st.title("🛡️ Pipeline de Calidad de Datos de Clientes")
    st.markdown("---")

    # Sidebar
    st.sidebar.header("Configuración")
    uploaded_file = st.sidebar.file_uploader("Cargar Datos de Cliente (CSV/Excel)", type=["csv", "xlsx", "xls"])
    
    contamination = st.sidebar.slider("Sensibilidad de Outliers (Contaminación)", 0.01, 0.20, 0.05, 0.01)

    if uploaded_file is not None:
        # Load Data
        try:
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            
            # Standardize columns (Mini-ingestion logic locally)
            df.columns = (df.columns.str.lower()
                          .str.replace(r'[^\w\s]', '', regex=True)
                          .str.replace(r'\s+', '_', regex=True))
            
            st.success(f"¡Se cargaron {len(df)} registros exitosamente!")
            
        except Exception as e:
            st.error(f"Error al cargar el archivo: {e}")
            return

        # --- VALIDATION PHASE ---
        st.header("1. Validación de Datos")
        
        validator = DataValidator()
        valid_df, invalid_df = validator.validate(df)
        
        # Metrics Row
        col1, col2, col3 = st.columns(3)
        col1.metric("Total de Registros", len(df))
        col2.metric("Registros Válidos", len(valid_df), delta=f"{len(valid_df)/len(df):.1%}")
        col3.metric("Registros Inválidos", len(invalid_df), delta=f"-{len(invalid_df)}", delta_color="inverse")

        if not invalid_df.empty:
            st.warning("Se encontraron registros inválidos que no cumplen con el esquema.")
            with st.expander("Ver Registros Inválidos"):
                st.dataframe(invalid_df.style.applymap(lambda x: 'background-color: #ffcdd2', subset=['validation_errors']))
        else:
            st.info("¡Todos los registros pasaron la validación!")

        # --- OUTLIER DETECTION PHASE ---
        if not valid_df.empty:
            st.header("2. Detección de Valores Atípicos (Outliers)")
            
            # Select columns for detection logic (only numeric)
            numeric_cols = ["age", "annual_income", "spending_score"]
            # Check availability
            available_cols = [c for c in numeric_cols if c in valid_df.columns]
            
            if available_cols:
                detector = OutlierDetector(contamination=contamination)
                processed_df = detector.detect(valid_df, available_cols)
                
                outliers_df = processed_df[processed_df["is_outlier"] == True]
                clean_df = processed_df[processed_df["is_outlier"] == False]
                
                # Metrics
                c1, c2 = st.columns(2)
                c1.metric("Anomalías Detectadas", len(outliers_df))
                c2.metric("Datos Limpios", len(clean_df))
                
                # Visualizations
                st.subheader("Distribución de Datos y Anomalías")
                
                tab1, tab2 = st.tabs(["Ingresos vs Gasto", "Distribución de Edad"])
                
                with tab1:
                    if "annual_income" in available_cols and "spending_score" in available_cols:
                        fig = px.scatter(processed_df, x="annual_income", y="spending_score", 
                                       color="is_outlier", 
                                       title="Ingresos vs Puntaje de Gasto (Rojo = Outlier)",
                                       color_discrete_map={True: 'red', False: 'blue'},
                                       hover_data=['customer_id'])
                        st.plotly_chart(fig, use_container_width=True)
                
                with tab2:
                    if "age" in available_cols:
                        fig2 = px.histogram(processed_df, x="age", color="is_outlier",
                                          title="Distribución de Edad",
                                          color_discrete_map={True: 'red', False: 'blue'})
                        st.plotly_chart(fig2, use_container_width=True)
                
                # --- EXPORTS ---
                st.markdown("---")
                st.header("3. Descargas")
                
                col_d1, col_d2 = st.columns(2)
                
                csv_clean = clean_df.to_csv(index=False).encode('utf-8')
                col_d1.download_button(
                    label="Descargar Datos Limpios (CSV)",
                    data=csv_clean,
                    file_name="datos_limpios.csv",
                    mime="text/csv",
                )
                
                if not invalid_df.empty:
                    csv_invalid = invalid_df.to_csv(index=False).encode('utf-8')
                    col_d2.download_button(
                        label="Descargar Registros Inválidos (CSV)",
                        data=csv_invalid,
                        file_name="registros_invalidos.csv",
                        mime="text/csv",
                    )
            else:
                st.warning(f"No se pudo ejecutar la detección de outliers. No se encontraron las columnas requeridas: {numeric_cols}.")

    else:
        st.info("👈 Por favor carga un archivo CSV o Excel para comenzar.")
        st.markdown("### Datos de Ejemplo")
        st.markdown("Puedes generar el archivo `customers_synthetic.csv` usando el script en el repositorio.")

if __name__ == "__main__":
    main()
