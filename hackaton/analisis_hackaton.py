from pathlib import Path
import pandas as pd
import numpy as np

# ============================================================
# CONFIGURACIÓN
# ============================================================

DATA_DIR = Path(r"C:\Users\admin\data")
OUTPUT_DIR = DATA_DIR / "analisis"

OUTPUT_DIR.mkdir(exist_ok=True)

print("=" * 70)
print("ANÁLISIS COMPLETO DEL DATASET")
print("=" * 70)

# Buscar TODOS los CSV
archivos = list(DATA_DIR.rglob("*.csv"))

# Evitar analizar nuevamente archivos que nosotros generemos
archivos = [
    archivo for archivo in archivos
    if OUTPUT_DIR not in archivo.parents
]

print(f"\nArchivos CSV encontrados: {len(archivos):,}")


# ============================================================
# LISTAS PARA GUARDAR RESULTADOS
# ============================================================

resumen_archivos = []
resumen_columnas = []
estadisticas_numericas = []
estadisticas_categoricas = []
estadisticas_fechas = []


# ============================================================
# ANALIZAR CADA ARCHIVO
# ============================================================

for numero, archivo in enumerate(archivos, start=1):

    try:

        print("\n" + "=" * 70)
        print(f"[{numero}/{len(archivos)}] {archivo.relative_to(DATA_DIR)}")
        print("=" * 70)

        # Leer CSV
        df = pd.read_csv(archivo)

        filas = len(df)
        columnas = len(df.columns)

        print(f"Filas: {filas:,}")
        print(f"Columnas: {columnas}")

        # ----------------------------------------------------
        # RESUMEN DEL ARCHIVO
        # ----------------------------------------------------

        resumen_archivos.append({
            "archivo": str(archivo.relative_to(DATA_DIR)),
            "filas": filas,
            "columnas": columnas,
            "duplicados": int(df.duplicated().sum()),
            "memoria_mb": round(
                df.memory_usage(deep=True).sum() / 1024**2,
                2
            )
        })


        # ----------------------------------------------------
        # ANALIZAR CADA COLUMNA
        # ----------------------------------------------------

        for columna in df.columns:

            serie = df[columna]

            nulos = int(serie.isna().sum())
            no_nulos = int(serie.notna().sum())

            porcentaje_nulos = (
                nulos / filas * 100
                if filas > 0
                else 0
            )

            valores_unicos = int(serie.nunique(dropna=True))

            resumen_columnas.append({

                "archivo": str(
                    archivo.relative_to(DATA_DIR)
                ),

                "columna": columna,

                "tipo": str(
                    serie.dtype
                ),

                "filas": filas,

                "no_nulos": no_nulos,

                "nulos": nulos,

                "porcentaje_nulos": round(
                    porcentaje_nulos,
                    2
                ),

                "valores_unicos": valores_unicos,

                "porcentaje_unicos": round(
                    valores_unicos / filas * 100,
                    2
                ) if filas > 0 else 0

            })


            # ------------------------------------------------
            # VARIABLES NUMÉRICAS
            # ------------------------------------------------

            if pd.api.types.is_numeric_dtype(serie):

                estadisticas_numericas.append({

                    "archivo": str(
                        archivo.relative_to(DATA_DIR)
                    ),

                    "columna": columna,

                    "count": int(serie.count()),

                    "media": serie.mean(),

                    "mediana": serie.median(),

                    "desviacion_std": serie.std(),

                    "minimo": serie.min(),

                    "p01": serie.quantile(0.01),

                    "p05": serie.quantile(0.05),

                    "p25": serie.quantile(0.25),

                    "p50": serie.quantile(0.50),

                    "p75": serie.quantile(0.75),

                    "p95": serie.quantile(0.95),

                    "p99": serie.quantile(0.99),

                    "maximo": serie.max(),

                    "suma": serie.sum()

                })


            # ------------------------------------------------
            # VARIABLES CATEGÓRICAS
            # ------------------------------------------------

            elif pd.api.types.is_object_dtype(serie):

                # Intentar detectar fechas
                muestra = serie.dropna().head(1000)

                if len(muestra) > 0:

                    convertida = pd.to_datetime(
                        muestra,
                        errors="coerce"
                    )

                    porcentaje_fecha = (
                        convertida.notna().mean()
                    )

                else:

                    porcentaje_fecha = 0


                # Si parece fecha
                if porcentaje_fecha > 0.8:

                    serie_fecha = pd.to_datetime(
                        serie,
                        errors="coerce"
                    )

                    estadisticas_fechas.append({

                        "archivo": str(
                            archivo.relative_to(DATA_DIR)
                        ),

                        "columna": columna,

                        "fecha_minima": serie_fecha.min(),

                        "fecha_maxima": serie_fecha.max(),

                        "fechas_validas": int(
                            serie_fecha.notna().sum()
                        ),

                        "fechas_nulas": int(
                            serie_fecha.isna().sum()
                        )

                    })

                else:

                    # Frecuencias
                    frecuencias = (
                        serie
                        .value_counts(
                            dropna=False
                        )
                        .head(20)
                    )

                    for valor, cantidad in frecuencias.items():

                        estadisticas_categoricas.append({

                            "archivo": str(
                                archivo.relative_to(DATA_DIR)
                            ),

                            "columna": columna,

                            "valor": str(valor),

                            "cantidad": int(cantidad),

                            "porcentaje": round(
                                cantidad / filas * 100,
                                2
                            ) if filas > 0 else 0

                        })


        print("✓ Análisis terminado")

    except Exception as e:

        print(f"❌ ERROR: {e}")


# ============================================================
# CREAR DATAFRAMES DE RESULTADOS
# ============================================================

df_archivos = pd.DataFrame(
    resumen_archivos
)

df_columnas = pd.DataFrame(
    resumen_columnas
)

df_numericas = pd.DataFrame(
    estadisticas_numericas
)

df_categoricas = pd.DataFrame(
    estadisticas_categoricas
)

df_fechas = pd.DataFrame(
    estadisticas_fechas
)


# ============================================================
# GUARDAR RESULTADOS
# ============================================================

df_archivos.to_csv(
    OUTPUT_DIR / "01_resumen_archivos.csv",
    index=False
)

df_columnas.to_csv(
    OUTPUT_DIR / "02_resumen_columnas.csv",
    index=False
)

df_numericas.to_csv(
    OUTPUT_DIR / "03_estadisticas_numericas.csv",
    index=False
)

df_categoricas.to_csv(
    OUTPUT_DIR / "04_estadisticas_categoricas.csv",
    index=False
)

df_fechas.to_csv(
    OUTPUT_DIR / "05_estadisticas_fechas.csv",
    index=False
)


# ============================================================
# MOSTRAR RESULTADOS
# ============================================================

print("\n")
print("=" * 70)
print("ANÁLISIS TERMINADO")
print("=" * 70)

print(f"\nArchivos analizados: {len(df_archivos):,}")
print(f"Columnas analizadas: {len(df_columnas):,}")
print(f"Variables numéricas: {len(df_numericas):,}")
print(f"Variables categóricas: {len(df_categoricas):,}")
print(f"Variables de fecha: {len(df_fechas):,}")

print("\nResultados guardados en:")

print(OUTPUT_DIR)

print("\nArchivos generados:")

print("01_resumen_archivos.csv")
print("02_resumen_columnas.csv")
print("03_estadisticas_numericas.csv")
print("04_estadisticas_categoricas.csv")
print("05_estadisticas_fechas.csv")