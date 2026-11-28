# Literatura complementaria — búsqueda para respuesta a reviewers

Resultados de búsqueda bibliográfica (Claude Chat, modo research) sobre los seis temas
planteados para complementar la tesis/paper ante las observaciones de los reviewers.
Contenido dejado tal cual fue entregado.

## Tema 1 — Propagación de error 2D→3D vía ray casting / back-projection

Esta es la brecha más difícil de cubrir con literatura directa: no encontré un paper que analice específicamente "puntos de superficie por ray-casting vs. eje interno de rotación" en el contexto de VLM pointing. Lo que sí hay es literatura adyacente sobre sensibilidad de triangulación y sesgo de ajuste de ejes:

- **"Closed-Form Optimal Two-View Triangulation Based on Angular Errors"** — ICCV 2019. Analiza escenarios donde dos rayos de cámara son coplanares pero no se intersectan porque la intersección requeriría profundidad negativa, violando la restricción de cheiralidad. Útil para justificar formalmente por qué la intersección rayo-superficie es inestable en configuraciones límite (análogo a tu caso de ángulos rasantes). https://openaccess.thecvf.com/content_ICCV_2019/papers/Lee_Closed-Form_Optimal_Two-View_Triangulation_Based_on_Angular_Errors_ICCV_2019_paper.pdf

- **"A Critical Analysis of Internal Reliability for Uncertainty Quantification of Dense Image Matching in Multi-view Stereo"** (arXiv, 2023). Discute cómo un ángulo de intersección muy pequeño hace que los rayos de cámara sean casi paralelos, volviendo la triangulación mal condicionada y afectando particularmente la precisión en la dirección de profundidad; un ángulo muy grande introduce en cambio problemas de oclusión y correspondencia. Sirve como respaldo formal del efecto de ángulo rasante que mencionás. https://arxiv.org/pdf/2309.09379

- **"Robust Cylinder Fitting in Three-Dimensional Point Cloud Data"** (ISPRS Archives 2017 / journal 2019). Este es el más directamente aprovechable para tu Tema 1: un estudio de simulación con 1000 cilindros muestra que un ajuste por PCA sobre puntos de superficie produce un eje principal sesgado por outliers, con sesgo angular promedio de 9.65°, mientras que el método robusto propuesto reduce ese sesgo a 0.27°. Esto es evidencia cuantitativa de que el ajuste de un eje a partir de puntos de superficie (no del volumen) es intrínsecamente sensible al ruido/outliers de esos puntos, lo cual es exactamente tu argumento de que un conjunto de puntos superficiales por ray-casting no garantiza un eje interno confiable. https://isprs-archives.copernicus.org/articles/XLII-1-W1/63/2017/isprs-archives-XLII-1-W1-63-2017.pdf

- **"Triangulation Position Error Analysis for Closely Spaced Imagers"**. Deriva las ecuaciones de propagación de error para triangulación óptica angular, mostrando cómo la precisión de localización del píxel de origen se propaga a la posición 3D final. Sirve como marco general de propagación de error que podés adaptar a tu pipeline de ray-casting. https://www.researchgate.net/publication/228996783_Triangulation_Position_Error_Analysis_for_Closely_Spaced_Imagers

**Evaluación:** evidencia parcial. Hay literatura sólida sobre (a) inestabilidad de triangulación en ángulos rasantes/casi-paralelos y (b) sesgo de ejes ajustados desde puntos de superficie ruidosos, pero ningún paper trata explícitamente la pregunta compuesta "¿puede un conjunto de puntos de superficie obtenidos por ray-casting aproximar un eje de simetría que vive en el interior del volumen?". Esto lo podés enmarcar razonablemente como gap genuino que tu tesis ayuda a cerrar, apoyándote en estas dos líneas de evidencia indirecta.

## Tema 2 — Simetría axial: de la silueta 2D al eje 3D interno

Acá sí hay una línea clásica y sólida, especialmente sobre superficies de revolución:

- **"Reconstruction of Surfaces of Revolution from Single Uncalibrated Views"** — Mendonça & Cipolla, IJCV / ICCV, ~2001. Demuestra que la normal de superficie y el eje de revolución son coplanares, y usa esa restricción de coplanaridad para reconstruir la superficie de revolución a partir de su silueta en una sola vista. El algoritmo aprovecha propiedades invariantes de la superficie de revolución y su silueta para ubicar la imagen del eje de revolución y calibrar la distancia focal de la cámara. Es la referencia canónica de las condiciones geométricas bajo las que silueta 2D → eje 3D es válido. https://hub.hku.hk/bitstream/10722/137130/2/Content.pdf

- **"Reconstruction of surfaces of revolution from single uncalibrated views"** — ScienceDirect (versión journal, Image and Vision Computing). Explica que las propiedades de simetría exhibidas en la imagen de una superficie de revolución se usan para rectificar la imagen de modo que la silueta resultante exhiba simetría bilateral, y que las normales de superficie a lo largo del contorno se determinan luego desde esa silueta rectificada usando la restricción de coplanaridad entre normal y eje. https://www.sciencedirect.com/science/article/abs/pii/S0262885604000502

- **"Single-view 3D reconstruction of surface of revolution"**, The Visual Computer (Springer, 2025). Introduce un enfoque matemático para reconstrucción explícita de modelos 3D de objetos axialmente simétricos a partir de imágenes únicas, resolviendo un problema de optimización para encontrar el eje 3D óptimo de simetría rotacional tal que la proyección del cuerpo reconstruido coincida con la imagen 2D de entrada. Actualización reciente y directamente aplicable a tu formulación. https://link.springer.com/article/10.1007/s00371-025-03899-5

- **"Leveraging 3D Geometric Priors in 2D Rotation Symmetry Detection"** (arXiv 2503.20235, 2025). Señala que una limitación clave de los modelos de detección de simetría rotacional basados en 2D es su incapacidad de imponer propiedades geométricas inherentes, ya que los objetos reales suelen etiquetarse desde una perspectiva 3D, lo que genera ground truths 2D que no capturan restricciones geométricas debido a la variación de punto de vista, y propone predecir centros y vértices de rotación directamente en 3D antes de proyectarlos a 2D. Muy relevante para argumentar cuándo la aproximación 2D→3D falla. https://arxiv.org/pdf/2503.20235

- **"Rotational Symmetry based Object Pose Estimation from Point Clouds in the Absence of Known 3D Models"** (arXiv 2606.16593, 2026). Formaliza el ajuste conjunto de pose y eje de simetría rotacional mediante auto-alineación del point cloud bajo rotaciones simétricas, útil como referencia de optimización tipo RANSAC/SVD para tu pipeline. https://arxiv.org/pdf/2606.16593

**Evaluación:** evidencia sólida. Es una de las líneas mejor cubiertas de tu trabajo — desde los clásicos de superficies de revolución (Mendonça, Cipolla) hasta trabajos 2025-2026 muy recientes.

## Tema 3 — VLMs con pointing: sucesores de Molmo2 y benchmarks comparativos

- **MolmoPoint — "MolmoPoint: Better Pointing for VLMs with Grounding Tokens"** (AI2, arXiv 2603.28069, marzo 2026). Este es el sucesor directo que buscabas: entrena MolmoPoint-8B como modelo general de imagen y video siguiendo el pipeline de Molmo2, con un mecanismo de pointing que genera un token especial que atiende cruzadamente a los tokens de imagen/video de entrada y selecciona el token visual correspondiente, en vez de generar coordenadas como texto. MolmoPoint-8B logra el estado del arte en PointBench, superando a Molmo2 por casi 2 puntos, incluyendo una ganancia de 5 puntos en razonamiento y razonamiento espacial. Es tu cita clave para justificar que Molmo2 sigue siendo representativo (con mejoras marginales, no un salto de paradigma). https://arxiv.org/html/2603.28069

- **"PointArena: Probing Multimodal Grounding Through Language-Guided Pointing"** (arXiv 2505.09990, CVPR workshop 2025). El leaderboard/benchmark comparativo que buscabas: incluye evaluaciones extensivas de modelos multimodales de código abierto y propietarios de última generación, encontrando que Molmo-72B supera consistentemente a los demás modelos, aunque los modelos propietarios muestran cada vez más un desempeño comparable. Se compone de Point-Bench (dataset curado de ~1000 tareas de pointing en cinco categorías de razonamiento), Point-Battle (arena interactiva de comparación ciega por pares) y Point-Act (sistema robótico real para evaluar pointing en manipulación). Esta es tu referencia principal para argumentar representatividad de Molmo sin correr todos los modelos vos mismo. https://arxiv.org/abs/2505.09990

- **"ZAYA1-VL-8B Technical Report"** (arXiv 2605.08560, 2026). Reporta resultados de grounding usando PointArena/Point-Bench, mostrando que ZAYA1-VL-8B alcanza un puntaje promedio de 58.0, empatando con MolmoE-8B-A1B, con fortalezas complementarias: ZAYA1 mejor en tareas espaciales y de steerability, MolmoE mejor en affordance. Da un punto de comparación cuantitativo reciente entre Molmo y otros VLMs con pointing. https://arxiv.org/pdf/2605.08560

- **"Poivre: Self-Refining Visual Pointing with Reinforcement Learning"** (arXiv 2509.23746, 2025). Compara su modelo entrenado por RL contra una amplia gama de baselines competitivos, incluyendo las series Molmo, Gemini, OpenAI, Claude-3.7-Sonnet, Grok-2-Vision, LLaVA y Qwen, sobre Point-Bench. Útil como tabla comparativa adicional multi-VLM. https://arxiv.org/html/2509.23746

- **"Point-It-Out: Benchmarking Embodied Reasoning for VLMs in Multi-Stage Visual Grounding"** (arXiv 2509.25794, 2025). Encuentra que modelos generalistas fuertes como GPT-4o, pese a destacar en muchos benchmarks, tienen peor desempeño que algunos modelos open-source en grounding visual preciso; modelos como Molmo funcionan bien en localización de objeto referido y pointing dirigido por tarea, pero tienen dificultades en predicción de trazas visuales. Te da matices sobre fortalezas/debilidades específicas de Molmo frente a otros VLMs. https://arxiv.org/html/2509.25794

**Evaluación:** evidencia sólida. Tanto el sucesor técnico (MolmoPoint) como los benchmarks comparativos tipo arena (PointArena) existen y son recientes (2025-2026), justo lo que pedías.

## Tema 4 — Métricas de error de simetría: SDE vs. distancia (Chamfer/Hausdorff) vs. error angular

- **"A dataset-free approach for self-supervised learning of 3D reflectional symmetries"** (2025). Define la Symmetry Distance Error (SDE) como la congruencia entre la forma original y su contraparte simétrica, aplicando la reflexión simétrica sobre 1000 puntos muestreados aleatoriamente de la malla triangular original, usando la distancia mínima de un punto 3D a la malla, y reporta F-score y SDE por separado en ShapeNet — exactamente el tipo de comparación divergente que buscás documentar. https://www.researchgate.net/publication/389580880

- **"3D Symmetry Detection"** (survey, Emergent Mind, agregador de arXiv). Enumera las métricas cuantitativas usadas: SDE (distancia euclidiana promedio por punto entre forma y copia reflejada), Ground-Truth Error (diferencia cuadrática entre elementos de simetría estimados y verdaderos), F-score (que empareja planos detectados con ground truth bajo un umbral angular/de distancia), y tasas de correspondencia bajo tolerancia geodésica/euclidiana. Es un buen mapa general de qué métrica es sensible a qué tipo de error. https://www.emergentmind.com/topics/3d-symmetry-detection

- **"Symmetry Strikes Back: From Single-Image Symmetry Detection to 3D Generation"** (Reflect3D, CVPR 2025). Usa distancia de Chamfer y F-score para evaluación 3D, y separadamente una distancia geodésica promedio (θ_avg) que combina el error de posición del plano (θ_p) y el error de orientación (θ_r) — esta separación explícita posición/orientación es justo el tipo de descomposición que necesitás para argumentar por qué error angular y error de distancia pueden divergir. https://ryanxli.github.io/reflect3d/static/assets/reflect3d.pdf

- **"Symmetry Matters: Auditing and Symmetrizing 3D Generative Models"** (arXiv 2512.18953, 2025-2026). Advierte que su score NSCD (basado en distancia de Chamfer) no debería interpretarse ni usarse como detector de simetría o métrica invariante a la pose, y que extenderlo a simetrías no planares requeriría búsquedas de transformación más amplias. Te da un precedente explícito de un paper reconociendo limitaciones de una métrica de distancia para capturar orientación. https://arxiv.org/html/2512.18953v3

- **"Evaluation of Approximate Reflectional Symmetry"** (Maňák, Podgorelec, Kolingerová — SciTePress). Introduce un método de tres partes: una distancia de simetría relativa para medir la cantidad de simetría reflexiva aproximada, un gráfico de errores relativos, y visualización de errores, pensado justamente para comparar objetos por su grado de simetría de forma cuantitativa y visual. https://www.scitepress.org/Papers/2024/124728/124728.pdf

**Evaluación:** evidencia sólida. La comunidad usa rutinariamente SDE y Chamfer/F-score en paralelo (a veces reportándolos como divergentes), así que tenés buen respaldo para tu argumento de que ambas familias de métricas capturan aspectos distintos.

## Tema 5 — Reconstrucción 3D desde fotos de patrimonio cultural sin escaneo previo

- **"Comparing MVS and Gaussian Splatting"** (Clini et al., Eurographics/DigiLib). Presenta un análisis comparativo de Multi-View Stereo y 3D Gaussian Splatting para reconstrucción tridimensional de artefactos de patrimonio cultural con superficies reflectantes y sin textura, usando dos casos de estudio (cerámica y cabeza de bronce) documentados mediante captura fotográfica controlada, con escaneo láser como referencia geométrica. Exactamente tu caso de uso: fotos únicamente, sin escaneo 3D previo, comparado contra ground truth. https://diglib.eg.org/bitstreams/b519a06f-b8dc-4d4d-b4ff-31a71d59d1fa/download

- **"3D Gaussian Splatting for Enhanced Documentation of Cultural Artifacts"** (ISPRS Annals, CIPA Symposium 2025). Propone un framework 3DGS optimizado para modelado de artefactos, con alineación de imágenes libre de COLMAP para condiciones de captura dinámica y aislamiento del artefacto respecto del fondo, evaluado contra fotogrametría tradicional y 3DGS estándar. Útil si tu pipeline necesita robustez a condiciones de captura no controladas. https://isprs-annals.copernicus.org/articles/X-M-2-2025/215/2025/

- **"3D visualization of damaged statues using Gaussian splatting and web interface integration"**, npj Heritage Science (2025). Confirma que Gaussian Splatting exhibe un procesamiento de datos significativamente más rápido y requerimientos de hardware mínimos, siendo adecuado para visualización rápida en plataformas web o móviles, aunque ligeramente menos preciso que un enfoque integrado con fotogrametría. https://www.nature.com/articles/s40494-025-02063-5

- **"High-fidelity 3D reconstruction of cultural heritage via super-resolution and progressive Gaussian splatting"**, npj Heritage Science (2026). Combina una red de super-resolución con un pipeline 3DGS mejorado, usando inicialización Dense-SfM, para reconstrucción de alta fidelidad desde imágenes de baja calidad, validado en datasets de Cultural-Relics y Tanks and Temples. https://www.nature.com/articles/s40494-026-02355-4

- **"Metric Error Assessment Regarding Geometric 3D Reconstruction of Transparent Surfaces via SfM Enhanced by 2D and 3D Gaussian Splatting"** (PubMed, 2025). Compara fotogrametría convencional, 3DGS y 2DGS para reconstruir un artefacto de vidrio transparente en contexto de patrimonio cultural; concluye que 2DGS ofrece el mejor balance entre precisión y apariencia pese a mayor costo computacional, y que la fotogrametría falla completamente en reconstruir el objeto. https://doi.org/10.3390/s25144410

**Evaluación:** evidencia sólida. Hay una línea de trabajo activa (2025-2026) aplicando NeRF/3DGS/SfM específicamente a patrimonio cultural fotografiado sin escaneo previo, con mallas resultantes utilizables aguas abajo.

## Tema 6 — Framing honesto de "solo imágenes" vs. "acceso completo a malla 3D"

- **"ArchSym: Detecting 3D-Grounded Architectural Symmetries in the Wild"** (arXiv 2604.22202, 2026). Este es el más útil para tu Tema 6: clasifica los métodos de detección de simetría según la modalidad de entrada (imágenes RGB, escaneos RGB-D, o modelos/point clouds 3D) y según el espacio de salida (2D vs. 3D), y señala como limitación clave de los métodos basados en RGB que están entrenados casi exclusivamente en datos centrados en objetos, degradándose su desempeño en escenas complejas del mundo real. Te da un precedente directo de cómo encuadrar la comparación "solo imágenes" vs. "con modelo 3D" por modalidad de entrada. https://arxiv.org/html/2604.22202

- **"Visual detection of symmetry of 3D shapes"** (Journal of Vision / ARVO, estudio psicofísico clásico). Demuestra formalmente que, dadas dos curvas arbitrarias en una única imagen 2D, siempre es posible encontrar una interpretación 3D simétrica especular de esas curvas bajo supuestos bastante generales; la interpretación simétrica es única bajo proyección perspectiva pero existe una familia de un parámetro de interpretaciones bajo proyección ortográfica. Es una referencia fundacional y rigurosa para enmarcar como "limitación inherente" (no solo costo aceptable) el trabajar sin geometría 3D completa. https://jov.arvojournals.org/article.aspx?articleid=2191743

- **"Symmetry Strikes Back..."** (Reflect3D, CVPR 2025) — sección de limitaciones. Reconoce explícitamente que su método no está diseñado para manejar objetos completamente asimétricos o altamente deformables, dejando el abordaje de esos casos como trabajo futuro. Ejemplo de framing tipo "costo aceptable" (limitación acotada, no descalificante). https://arxiv.org/pdf/2411.17763

- **"Metric Error Assessment... Transparent Surfaces"** (mismo paper del Tema 5). Concluye que la calidad visual no garantiza precisión geométrica, lo cual es crítico para aplicaciones de medición — un precedente de cómo un paper separa honestamente "se ve bien" de "es métricamente confiable", que podés usar como modelo retórico para tu propia discusión. https://pubmed.ncbi.nlm.nih.gov/40732537/

**Evaluación:** evidencia parcial. No hay un paper que haga exactamente tu comparación (VLM+pointing sin malla vs. método con malla completa), pero sí hay dos precedentes de framing útiles: (a) la literatura de detección de simetría por modalidad de entrada (RGB vs. 3D) que divide explícitamente el campo así, y (b) el estudio psicofísico clásico que demuestra el límite teórico (no solo práctico) de trabajar sin geometría completa — lo cual te permite argumentar "limitación inherente" con respaldo formal, no solo empírico.

## Resumen de fortaleza de evidencia por tema

| Tema | Evaluación |
|---|---|
| 1. Propagación de error ray-casting → eje interno | Parcial — evidencia indirecta fuerte (triangulación en ángulos rasantes, sesgo de PCA en fitting de ejes desde superficie), pero sin paper que una ambos hilos. Gap razonablemente genuino. |
| 2. Silueta 2D → eje 3D interno | Sólida — línea clásica (Mendonça/Cipolla) hasta 2025-2026. |
| 3. Molmo2/sucesores y benchmarks de pointing | Sólida — MolmoPoint (sucesor técnico) + PointArena (leaderboard). |
| 4. SDE vs. Chamfer/Hausdorff vs. error angular | Sólida — uso paralelo y a veces explícitamente divergente en la literatura reciente. |
| 5. Reconstrucción 3D desde fotos, patrimonio cultural | Sólida — línea activa 2025-2026 (NeRF/3DGS/SfM aplicados a artefactos). |
| 6. Framing "solo imágenes" vs. "malla completa" | Parcial — hay precedentes de clasificación por modalidad y un límite teórico clásico, pero no una comparación directa equivalente a la tuya. |

Los temas 1 y 6 son los que con más legitimidad podés presentar como huecos genuinos de la literatura en tu respuesta a los reviewers, apoyado en la evidencia indirecta que sí encontré.
</content>
