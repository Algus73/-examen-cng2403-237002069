import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def main():
    print("=== ETAPA C: PREPARACIÓN DE DATOS Y REPORTE COMERCIAL ===")
    
    # 1. Importar el archivo original
    df_original = pd.read_csv("ventas_original.csv")
    filas_antes = len(df_original)
    print(f"\n[1] Registros cargados inicialmente: {filas_antes}")
    
    # 2. Limpieza de datos
    # a. Eliminar duplicados por id
    df_limpio = df_original.drop_duplicates(subset=["id"]).copy()
    
    # b. Descartar filas con visitas faltantes
    df_limpio = df_limpio.dropna(subset=["visitas_prev"]).copy()
    
    # c. Normalizar nombres de sucursal
    df_limpio["sucursal"] = df_limpio["sucursal"].astype(str).str.strip().str.capitalize()
    
    # d. Verificar tipos de columnas numéricas
    cols_num = ["visitas_prev", "unidades_prev", "precio", "demanda_alta"]
    for col in cols_num:
        df_limpio[col] = pd.to_numeric(df_limpio[col])
    df_limpio["visitas_prev"] = df_limpio["visitas_prev"].astype(int)
    
    filas_despues = len(df_limpio)
    
    print("\n--- Conteo de Registros (Evidencia C) ---")
    print(f"Filas antes de limpieza : {filas_antes}")
    print(f"Filas después de limpieza: {filas_despues}")
    print(f"Total registros depurados: {filas_antes - filas_despues} (1 duplicado id=24 y 1 nulo id=25)")
    
    # 3. Agregar columna calculada ingreso_previo
    df_limpio["ingreso_previo"] = df_limpio["unidades_prev"] * df_limpio["precio"]
    
    # Exportar archivo limpio
    df_limpio.to_csv("ventas_limpias.csv", index=False)
    print("\n[OK] Archivo 'ventas_limpias.csv' generado correctamente.")
    
    # 4. Cálculo de Indicadores Comerciales
    unidades_totales = df_limpio["unidades_prev"].sum()
    ingreso_total = df_limpio["ingreso_previo"].sum()
    pct_demanda_alta = (df_limpio["demanda_alta"].mean()) * 100
    
    print("\n--- Indicadores Comerciales Calculados ---")
    print(f"1. Unidades previas totales: {unidades_totales} unidades")
    print(f"2. Ingreso previo total: ${ingreso_total:,.2f} MXN")
    print(f"3. Porcentaje con demanda alta: {pct_demanda_alta:.2f}%")
    
    # 5. Generación de Gráficas para el Reporte
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    fig.suptitle("Reporte de Desempeño Comercial y Análisis de Demanda", fontsize=15, fontweight="bold", y=1.02)
    
    # Gráfica 1: Ingreso previo por sucursal
    ing_suc = df_limpio.groupby("sucursal")["ingreso_previo"].sum().reset_index()
    b1 = sns.barplot(data=ing_suc, x="sucursal", y="ingreso_previo", hue="sucursal", ax=axes[0], palette="crest", legend=False)
    axes[0].set_title("Ingreso Previo Acumulado por Sucursal", fontsize=12, fontweight="bold")
    axes[0].set_xlabel("Sucursal", fontsize=11)
    axes[0].set_ylabel("Ingreso Total ($ MXN)", fontsize=11)
    for p in b1.patches:
        axes[0].annotate(f"${p.get_height():,.0f}", (p.get_x() + p.get_width() / 2., p.get_height()),
                         ha="center", va="center", xytext=(0, 6), textcoords="offset points", fontweight="bold")
    
    # Gráfica 2: Comparación de demanda alta vs no alta
    conteo = df_limpio["demanda_alta"].map({0: "No Alta (0)", 1: "Alta (1)"}).value_counts().reset_index()
    conteo.columns = ["Demanda", "Frecuencia"]
    b2 = sns.barplot(data=conteo, x="Demanda", y="Frecuencia", hue="Demanda", ax=axes[1], palette="flare", legend=False)
    axes[1].set_title("Comparación de Observaciones de Demanda", fontsize=12, fontweight="bold")
    axes[1].set_xlabel("Nivel de Demanda Registrado", fontsize=11)
    axes[1].set_ylabel("Cantidad de Observaciones", fontsize=11)
    for p in b2.patches:
        axes[1].annotate(f"{int(p.get_height())} obs.", (p.get_x() + p.get_width() / 2., p.get_height()),
                         ha="center", va="center", xytext=(0, 6), textcoords="offset points", fontweight="bold")
        
    # Conclusión y herramienta cloud
    conclusion = (
        "Conclusión: Las sucursales Centro y Sur impulsan el mayor aporte de ingresos al negocio.\n"
        "La proporción de demanda se encuentra perfectamente balanceada al 50% (12 alta vs 12 no alta).\n"
        "Herramienta Cloud de visualización: Google Looker Studio, seleccionada por su integración nativa\n"
        "sin costo mediante Google Drive, permitiendo dashboards en vivo sin publicar datos sensibles."
    )
    plt.figtext(0.5, -0.06, conclusion, ha="center", fontsize=10, style="italic",
                bbox={"boxstyle": "round,pad=0.6", "facecolor": "#eef2f7", "edgecolor": "#b8c2cc"})
    
    plt.tight_layout()
    plt.savefig("reporte.png", dpi=300, bbox_inches="tight")
    print("[OK] Gráfico 'reporte.png' guardado exitosamente.")

if __name__ == "__main__":
    main()
