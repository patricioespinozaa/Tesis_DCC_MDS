# Tesis: detección de simetrías 3D con modelos de lenguaje-visión

Fuente LaTeX de la tesis *«Detección de simetrías en objetos tridimensionales mediante modelos de
lenguaje-visión multimodales a partir de múltiples vistas»*, de Patricio Bastián Espinoza Acuña
(Magíster en Ciencia de Datos e Ingeniería Civil en Computación, Departamento de Ciencias de la
Computación, FCFM, Universidad de Chile). Profesor guía: Iván Sipirán.

El código y los resultados de la tesis están en el repositorio
[Symmetry-Detection-Using-Multimodal-Vision-Language-Models](https://github.com/patricioespinozaa/Symmetry-Detection-Using-Multimodal-Vision-Language-Models).
Esta carpeta vive dentro de ese repositorio (allí está en `.gitignore`), pero es un repositorio
git aparte y privado.

## Estructura

```
.
├── main.tex              # documento principal: portada, resumen, \input de capítulos y anexos
├── umemoria.cls          # clase de la memoria/tesis FCFM (ADI, licencia MIT en LICENSE)
├── bibliografia.bib      # bibliografía (BibTeX, estilo plain)
├── main.pdf              # última versión compilada
│
├── capitulos/            # intro, cap2 (revisión de la literatura), cap3 (metodología),
│                         # cap4 (resultados), cap5 (discusiones), conclu y declaracion_ia
├── anexos/               # anexos.tex reúne A (metodología), B (tablas completas),
│                         # C (prompts) y D (uso de IA)
├── tablas_resultados/    # tablas del capítulo 4 y del anexo B (generadas, ver abajo)
├── imagenes/             # escudoU2014.pdf (portada) y cap3/ (figuras del capítulo 3)
│
└── publicaciones/
    ├── paper_eccv2026/       # paper del workshop GeoInt de ECCV 2026 (main.tex, plantilla
    │                         # LNCS/ECCV), con las revisiones (reviews.md) y notas de literatura
    └── poster_eccv_geoint/   # póster para GeoInt (beamer, tema Gemini)
```

## Compilar

Con MiKTeX o TeX Live:

```bash
latexmk -pdf main.tex                     # tesis
cd publicaciones/paper_eccv2026 && latexmk -pdf main.tex
cd publicaciones/poster_eccv_geoint && make   # usa LuaLaTeX (fontspec)
```

`latexmk` corre pdfLaTeX y BibTeX las veces que haga falta. Los archivos intermedios (`.aux`,
`.log`, `.bbl`, `.synctex.gz`, etc.) están en `.gitignore`.

## Archivos generados por el repositorio de código

No hay que editarlos a mano: se regeneran desde el repositorio de código, que debe tener esta
carpeta en `Tesis_DCC_MDS/`.

| Archivos | Script (en el repositorio de código) |
|---|---|
| `tablas_resultados/*.tex` y `registro_celdas.json` | `python utils/generar_tablas_resultados_cap4.py` (y `utils/verificar_tablas_resultados_cap4.py` comprueba cada celda) |
| `anexos/C1_prompts_indice.tex`, `anexos/C3_prompts_posteriores.tex` | `python utils/generar_anexo_prompts.py` |
| `imagenes/cap3/fig_camaras_fibonacci.pdf` | `python utils/fig_camaras.py` |

`tablas_resultados/estimador_eje.tex` lo produce el generador, aunque hoy la tesis no lo incluye.
