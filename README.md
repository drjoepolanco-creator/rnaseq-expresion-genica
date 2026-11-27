# \# 🧬 Análisis de expresión génica diferencial con RNA-Seq

# 

# Proyecto de la Actividad 1 – Maestría en Bioinformática (UNIR México).  

# Repositorio para practicar control de versiones con Git y GitHub sobre un flujo de trabajo típico de bioinformática.

# 

# \## 📌 Propósito

# 

# Identificar genes con expresión diferencial entre dos condiciones experimentales (por ejemplo, tejido control vs. tratado) a partir de datos de secuenciación de ARN (RNA-Seq).

# 

# \## 🎯 Objetivos

# 

# 1\. Evaluar la calidad de las lecturas crudas (FASTQ).

# 2\. Alinear las lecturas contra un genoma de referencia.

# 3\. Cuantificar la expresión génica (tabla de conteos).

# 4\. Identificar genes diferencialmente expresados.

# 5\. Visualizar los resultados (PCA, volcano plot, heatmap).

# 

# \## 🗂️ Estructura del repositorio

# 

# ```

# rnaseq-expresion-genica/

# ├── data/

# │   ├── raw/          # Datos crudos (FASTQ) – no se modifican

# │   └── processed/    # Tablas de conteo y datos normalizados

# ├── scripts/          # Código del análisis (bash y R)

# ├── results/

# │   ├── figures/      # Gráficas generadas

# │   └── tables/       # Listas de genes diferencialmente expresados

# ├── docs/             # Documentación y metodología

# ├── LICENSE

# └── README.md

# ```

# 

# \## 🔬 Flujo de trabajo propuesto

# 

# | Paso | Herramienta | Entrada | Salida |

# |------|-------------|---------|--------|

# | Control de calidad | FastQC / MultiQC | FASTQ | Reporte de calidad |

# | Recorte de adaptadores | Trimmomatic / fastp | FASTQ | FASTQ limpio |

# | Alineamiento | HISAT2 / STAR | FASTQ limpio | BAM |

# | Cuantificación | featureCounts | BAM | Tabla de conteos |

# | Expresión diferencial | DESeq2 (R) | Tabla de conteos | Genes DE |

# | Visualización | ggplot2 / pheatmap (R) | Genes DE | Figuras |

# 

# \## ⚙️ Requisitos

# 

# \- Sistema tipo UNIX (Linux, macOS o Git Bash/MSYS2 en Windows)

# \- Git

# \- R (≥ 4.3) con los paquetes `DESeq2`, `ggplot2` y `pheatmap`

# \- Herramientas de línea de comandos: FastQC, HISAT2, featureCounts

# 

# \## 🚀 Instrucciones de uso

# 

# 1\. Clonar el repositorio:

# &#x20;  ```bash

# &#x20;  git clone https://github.com/drjoepolanco-creator/rnaseq-expresion-genica.git

# &#x20;  cd rnaseq-expresion-genica

# &#x20;  ```

# 2\. Colocar los archivos FASTQ en `data/raw/`.

# 3\. Ejecutar los scripts de `scripts/` en orden numérico.

# 4\. Consultar los resultados en `results/`.

# 

# > ⚠️ Los archivos de datos crudos suelen ser muy pesados y no se suben al repositorio.

# 

# \## 👥 Equipo

# 

# \- José Alan Polanco Fierro – \[@drjoepolanco-creator](https://github.com/drjoepolanco-creator)

# \- Alejandra Villarreal – \[@alejandraNvillarreal](https://github.com/alejandraNvillarreal)

# 

# \## 📄 Licencia

# 

# Este proyecto se distribuye bajo la licencia MIT. Consulta el archivo \[LICENSE](LICENSE).

# 

# \## 🔗 Recursos

# 

# \- \[Guía de Markdown](https://github.com/adam-p/markdown-here/wiki/Markdown-Cheatsheet)

# \- \[Documentación de DESeq2](https://bioconductor.org/packages/DESeq2/)

