import pandas as pd
import numpy as np
import logging

# Configuración del logging para asegurar la trazabilidad del proceso
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def cargar_datos(filepath):
    """Carga el dataset desde la ruta especificada."""
    return pd.read_csv(filepath)

def validacion_inicial(df):
    """Validaciones iniciales para entender el estado del dataset."""
    logging.info("--- Validación Inicial ---")
    logging.info(f"Tamaño csv original: {df.shape}")
    
    duplicados = df.duplicated().sum()
    logging.info(f"Duplicados exactos detectados: {duplicados}")
    
    df_temporal = df.replace(r'^\s*$', np.nan, regex=True)
    logging.info(f"Valores nulos/vacíos por columna:\n{df_temporal.isnull().sum().to_string()}")
    logging.info("-----------------------------------------------")

def limpiar_datos(df):
    """Limpieza general: eliminación de duplicados, valores nulos y errores atípicos."""
    df_limpiar = df.copy()
    
    # 1 y 4: Eliminar duplicados exactos
    len_antes = len(df_limpiar)
    df_limpiar.drop_duplicates(inplace=True)
    logging.info(f"Registros duplicados eliminados: {len_antes - len(df_limpiar)}")
    
    # 1 y 4: Tratamiento de strings vacíos y eliminación de nulos/incompletos
    df_limpiar.replace(r'^\s*$', np.nan, regex=True, inplace=True)
    len_antes_nulos = len(df_limpiar)
    df_limpiar.dropna(inplace=True)
    logging.info(f"Registros nulos/incompletos eliminados: {len_antes_nulos - len(df_limpiar)}")
    
    # 4: Detección y eliminación de atípicos (fuera de rango en 'Age')
    df_limpiar['Age'] = pd.to_numeric(df_limpiar['Age'], errors='coerce')
    len_antes_edad = len(df_limpiar)
    df_limpiar = df_limpiar[(df_limpiar['Age'] > 0) & (df_limpiar['Age'] <= 120)]
    logging.info(f"Registros fuera de rango en 'Age' eliminados: {len_antes_edad - len(df_limpiar)}")
    
    return df_limpiar

def transformar_datos(df):
    """Aplicación de transformaciones relevantes al dataset limpio."""
    df_trans = df.copy()
    
    # 2: Estandarizar y reestructurar categorías de texto
    df_trans['Gender'] = df_trans['Gender'].astype(str).str.title().str.strip()
    df_trans['VRHeadset'] = df_trans['VRHeadset'].astype(str).str.upper().str.strip()
    logging.info("Transformación: Textos estandarizados en 'Gender' y 'VRHeadset'.")
    
    # 2: Estandarizar números (redondeo de la duración)
    df_trans['Duration'] = pd.to_numeric(df_trans['Duration'], errors='coerce').round(2)
    
    # 3: Transformar variables numéricas (Casteo a Enteros)
    cols_enteras = ['UserID', 'Age', 'MotionSickness', 'ImmersionLevel']
    for col in cols_enteras:
        df_trans[col] = df_trans[col].astype(int)
    logging.info("Transformación: Columnas numéricas casteadas a enteros.")
    
    # 3: Creación de columna derivada (Categorización de MotionSickness)
    bins_sickness = [0, 3, 7, 10]
    labels_sickness = ['Low', 'Medium', 'High']
    df_trans['Sickness_Level'] = pd.cut(df_trans['MotionSickness'], bins=bins_sickness, labels=labels_sickness)
    logging.info("Transformación: Columna derivada 'Sickness_Level' creada.")
    
    # NUEVO: Creación de columna 'ExperienceQuality' combinando Sickness e Immersion
    # Invertimos Sickness (10->1, 1->10) y lo sumamos a ImmersionLevel (1 a 5)
    score_experiencia = df_trans['ImmersionLevel'] + (11 - df_trans['MotionSickness'])
    
    # Categorizamos el score final (rango posible de 2 a 15)
    bins_exp = [0, 6, 11, 15]
    labels_exp = ['Bad', 'Medium', 'Good']
    df_trans['ExperienceQuality'] = pd.cut(score_experiencia, bins=bins_exp, labels=labels_exp)
    logging.info("Transformación: Columna combinada 'ExperienceQuality' creada (Bad, Medium, Good).")
    
    return df_trans

def validacion_post(df):
    """Validaciones posteriores para certificar la integridad."""
    logging.info("--- Validación Posterior ---")
    logging.info(f"Tamaño csv final: {df.shape}")
    logging.info(f"Tipos de dato finales:\n{df.dtypes.to_string()}")
    logging.info("Ejemplo de nuevas columnas:\n" + df[['MotionSickness', 'ImmersionLevel', 'ExperienceQuality']].head().to_string())
    logging.info("-----------------------------------------------")

def main():
    # 1. Cargar archivo
    df = cargar_datos('data/raw/data.csv')
    
    # 2. Validaciones previas
    validacion_inicial(df)
    
    # 3. Limpieza de Errores y Atípicos
    df_clean = limpiar_datos(df)
    
    # 4. Transformaciones al modelo
    df_trans = transformar_datos(df_clean)
    
    # 5. Validaciones Finales
    validacion_post(df_trans)
    
    # 6. Generación del nuevo dataset
    df_trans.to_csv('data/processed/clean_data.csv', index=False)
    logging.info("Dataset limpio generado con éxito y guardado en 'data/processed/clean_data.csv'.")

if __name__ == "__main__":
    main()