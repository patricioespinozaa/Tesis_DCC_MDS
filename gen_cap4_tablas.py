# Genera Tesis_DCC_MDS/cap4_tablas.tex desde los CSV de results/.
#   python Tesis_DCC_MDS/gen_cap4_tablas.py
import csv
import glob
import io
import math
import sys
from pathlib import Path

import numpy as np

REPO = str(Path(__file__).resolve().parents[1])
RES = REPO + r"\results"
OUT = REPO + r"\Tesis_DCC_MDS\cap4_tablas.tex"
sys.path.insert(0, REPO + r"\Mapping")
import evaluate as ev  # noqa: E402

O = io.open(OUT, "w", encoding="utf-8")


def W(s=""):
    O.write(s + "\n")


def load(f):
    with open(f, encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def fv(r, c):
    v = r.get(c, "") if r else ""
    return float(v) if v not in ("", None) else float("nan")


def f(x, d=2):
    return "--" if x != x else f"{x:.{d}f}"


def tt(s):
    return "\\texttt{" + s.replace("_", "\\_") + "}"


def sgn(x, d=2):
    return f"${x:+.{d}f}$"


NV = ["6", "14", "26"]
MU, SD = 57.2958, 21.5595

W("% ================================================================")
W("% Tablas generadas automaticamente desde los CSV de results/")
W("% (experiments_15_09_2026 para eje, experiments_22_09_2026 para plano,")
W("% diagnostics/ para centrado). No editar a mano: regenerar con")
W("% python Tesis_DCC_MDS/gen_cap4_tablas.py")
W("% ================================================================")
W()

# ---------------- AXIS ----------------
ax = load(RES + r"\experiments_15_09_2026\axis_sym_nomesh_comparison.csv")
KA = {(r["experiment"], r["n_views"]): r for r in ax}


def arow(p, v, nv):
    return KA.get((f"{p}_nomesh" if v == "base" else f"{p}_{v}_nomesh", nv))


base_ax = ["axis_v00", "axis_v00_1", "axis_v01", "axis_v01_1", "axis_v02", "axis_v02_1", "axis_v03",
           "axis_v03_1", "axis_v04", "axis_v04_1", "axis_v05", "axis_v05_1", "axis_v06", "axis_v07"]
extra_ax = ["axis_v08", "axis_v05_1_flowB", "axis_v05_1_flowC", "axis_v06_6pts", "axis_v07_6pts"]


def z(r):
    n = int(r["n_objects"])
    e = (n * MU + (850 - n) * 90) / 850
    return (fv(r, "angular_error_mean") - e) / (SD * math.sqrt(n) / 850)


def axis_dir_table(label, caption, prompts, v):
    W("\\begin{table}[p]")
    W("\\centering")
    W(f"\\caption{{{caption}}}")
    W(f"\\label{{{label}}}")
    W("\\resizebox{\\textwidth}{!}{%")
    W("\\begin{tabular}{lrrrrrrrrrr}")
    W("\\toprule")
    W("Prompt & $n_v$ & $N_{obj}$ (cob.) & $\\bar{\\varepsilon}$ & $\\tilde{\\varepsilon}$ & $\\sigma_\\varepsilon$ & AUC & P@5° & P@10° & P@15° & $z$ \\\\")
    W("\\midrule")
    W("\\textit{Azar uniforme (analítico)} & -- & 850 (100\\%) & 57.30 & 60.00 & 21.56 & 0.0997 & 0.0038 & 0.0152 & 0.0341 & 0 \\\\")
    W("\\midrule")
    for p in prompts:
        for nv in NV:
            r = arow(p, v, nv)
            if not r:
                continue
            n = int(r["n_objects"])
            zz = z(r)
            zs = f"$\\mathbf{{{zz:+.2f}}}$" if abs(zz) >= 2 else f"${zz:+.2f}$"
            W(f"{tt(p)} & {nv} & {n} ({n/850*100:.0f}\\%) & {f(fv(r,'angular_error_mean'))} & {f(fv(r,'angular_error_median'))} & "
              f"{f(fv(r,'angular_error_std'),1)} & {f(fv(r,'auc_angular'),4)} & {f(fv(r,'precision_5deg'),4)} & "
              f"{f(fv(r,'precision_10deg'),4)} & {f(fv(r,'precision_15deg'),4)} & {zs} \\\\")
        if p != prompts[-1]:
            W("\\addlinespace[2pt]")
    W("\\bottomrule")
    W("\\end{tabular}}")
    W("\\end{table}")
    W()


axis_dir_table("tab:sm_axis_base",
               "Pipeline sin malla, simetría axial: métricas de dirección del baseline (triangulación sin ablaciones) "
               "para los 14 prompts con corrida propia. $N_{tot}=850$; las métricas angulares imputan $90°$ a los objetos "
               "sin predicción. $z$: desviación respecto del azar con la misma cobertura (§\\ref{sec:sm_azar}); "
               "en negrita $|z|\\geq 2$ (negativo = mejor que el azar, positivo = peor). "
               "Fuente: \\texttt{results/experiments\\_15\\_09\\_2026/axis\\_sym\\_nomesh\\_comparison.csv}.",
               base_ax, "base")

W("\\begin{table}[p]")
W("\\centering")
W("\\caption{Pipeline sin malla, simetría axial: error de traslación y SDE$_{\\text{ref}}$ del baseline. "
  "Calculados solo sobre los $N_{obj}$ objetos con predicción. $\\bar{t}_n$, $\\tilde{t}_n$: media y mediana del error "
  "de traslación normalizado por la diagonal de la caja delimitadora; $\\bar{t}$: sin normalizar. "
  "SDE$_{\\text{ref}}$ no está calculado para ninguna ablación.}")
W("\\label{tab:sm_axis_trasl}")
W("\\footnotesize")
W("\\begin{tabular}{lrrrrrrr}")
W("\\toprule")
W("Prompt & $n_v$ & $\\bar{t}_n$ & $\\tilde{t}_n$ & $\\bar{t}$ & SDE$_{\\text{ref}}$ medio & SDE$_{\\text{ref}}$ mín & SDE$_{\\text{ref}}$ máx \\\\")
W("\\midrule")
for p in base_ax:
    for nv in NV:
        r = arow(p, "base", nv)
        W(f"{tt(p)} & {nv} & {f(fv(r,'translation_error_normalized_mean'),3)} & {f(fv(r,'translation_error_normalized_median'),3)} & "
          f"{f(fv(r,'translation_error_mean'),3)} & {f(fv(r,'sde_ref_mean'),4)} & {f(fv(r,'sde_ref_min'),6)} & {f(fv(r,'sde_ref_max'),3)} \\\\")
    if p != base_ax[-1]:
        W("\\addlinespace[1pt]")
W("\\bottomrule")
W("\\end{tabular}")
W("\\end{table}")
W()

axis_dir_table("tab:sm_axis_proxy",
               "Pipeline sin malla, simetría axial: prompts sin corrida baseline propia. Se reporta la ablación EXP-C, "
               "que para prompts de 2 puntos por vista es numéricamente idéntica al baseline (verificado: $\\Delta=0$ "
               "en las 42 combinaciones que tienen ambos). Para los prompts \\texttt{\\_6pts} EXP-C no es idéntica al baseline.",
               extra_ax, "expC")

# axis ablations
W("\\begin{table}[htbp]")
W("\\centering")
W("\\caption{Pipeline sin malla, simetría axial: efecto promedio de las ablaciones de triangulación. "
  "Diferencia ablación $-$ baseline, pareada por (prompt, $n_v$) sobre 14 prompts $\\times$ 3 valores de $n_v$ = 42 pares. "
  "Para $\\bar{\\varepsilon}$, $\\tilde{\\varepsilon}$ y $\\bar{t}_n$ un valor negativo es mejora; para AUC y P@$\\theta$, positivo. "
  "La última columna cuenta los pares en que el error angular medio mejora o empeora.}")
W("\\label{tab:sm_axis_abl}")
W("\\resizebox{\\textwidth}{!}{%")
W("\\begin{tabular}{lrrrrrrrc}")
W("\\toprule")
W("Variante & $\\Delta\\bar{\\varepsilon}$ & $\\Delta\\tilde{\\varepsilon}$ & $\\Delta$AUC & $\\Delta$P@10° & $\\Delta$P@15° & $\\Delta\\bar{t}_n$ & $\\Delta\\tilde{t}_n$ & mejor / peor \\\\")
W("\\midrule")
mets = ["angular_error_mean", "angular_error_median", "auc_angular", "precision_10deg", "precision_15deg",
        "translation_error_normalized_mean", "translation_error_normalized_median"]
names = {"expA": "EXP-A", "expB": "EXP-B", "expC": "EXP-C", "expD": "EXP-D", "expE": "EXP-E"}
for v in ["expA", "expB", "expC", "expD", "expE"]:
    d = {m: [] for m in mets}
    for p in base_ax:
        for nv in NV:
            b = arow(p, "base", nv)
            x = arow(p, v, nv)
            for m in d:
                d[m].append(fv(x, m) - fv(b, m))
    am = np.array(d["angular_error_mean"])
    W(f"{names[v]} & {sgn(np.mean(am),3)}° & {sgn(np.mean(d['angular_error_median']),3)}° & {sgn(np.mean(d['auc_angular']),4)} & "
      f"{sgn(np.mean(d['precision_10deg']),4)} & {sgn(np.mean(d['precision_15deg']),4)} & "
      f"{sgn(np.mean(d['translation_error_normalized_mean']),4)} & {sgn(np.mean(d['translation_error_normalized_median']),4)} & "
      f"{int(np.sum(am < -1e-9))} / {int(np.sum(am > 1e-9))} \\\\")
W("\\bottomrule")
W("\\end{tabular}}")
W("\\end{table}")
W()

# ---------------- PLANE ----------------
pl = load(RES + r"\experiments_22_09_2026\plane_sym_nomesh_comparison.csv")
KP = {(r["experiment"], r["n_views"]): r for r in pl}


def prow(p, v, nv):
    return KP.get((f"{p}_nomesh" if v == "base" else f"{p}_{v}_nomesh", nv))


base_pl = ["plane_v00", "plane_v00_1", "plane_v01", "plane_v01_1", "plane_v02", "plane_v02_1", "plane_v03",
           "plane_v03_1", "plane_v04", "plane_v04_1", "plane_v05", "plane_v05_1", "plane_v06", "plane_v07"]
extra_pl = ["plane_v08", "plane_v04_1_flowB", "plane_v04_1_flowC", "plane_v04_1_6pts", "plane_v05_6pts"]


def adj(r):
    n = int(r["n_objects"])
    R = fv(r, "recall_planes_mean")
    Pp = fv(r, "precision_planes_mean")
    Ra = R * n / 850
    return n, R, Pp, Ra, (2 * Ra * Pp / (Ra + Pp) if Ra + Pp > 0 else 0)


def plane_table(label, caption, prompts, v):
    W("\\begin{table}[p]")
    W("\\centering")
    W(f"\\caption{{{caption}}}")
    W(f"\\label{{{label}}}")
    W("\\resizebox{\\textwidth}{!}{%")
    W("\\begin{tabular}{lrrrrrrrrrrrr}")
    W("\\toprule")
    W("Prompt & $n_v$ & $N_{obj}$ (cob.) & $\\bar{n}_{pred}$ & $\\bar{n}_{GT}$ & $\\bar{n}_{match}$ & $R$ & $P$ & $R_{adj}$ & $F1_{adj}$ & SDE$_{\\text{ref}}$ & $F1_{\\text{ref}}$ & $F1_{\\text{ref}}^{H}$ \\\\")
    W("\\midrule")
    for p in prompts:
        for nv in NV:
            r = prow(p, v, nv)
            if not r:
                continue
            n, R, Pp, Ra, F = adj(r)
            W(f"{tt(p)} & {nv} & {n} ({n/850*100:.0f}\\%) & {f(fv(r,'n_planes_predicted_mean'))} & {f(fv(r,'n_true_planes_mean'))} & "
              f"{f(fv(r,'n_planes_matched_mean'),3)} & {f(R,3)} & {f(Pp,3)} & {f(Ra,3)} & {f(F,3)} & "
              f"{f(fv(r,'sde_ref_mean'),4)} & {f(fv(r,'f1_ref'),3)} & {f(fv(r,'f1_ref_hungarian'),3)} \\\\")
        if p != prompts[-1]:
            W("\\addlinespace[2pt]")
    W("\\bottomrule")
    W("\\end{tabular}}")
    W("\\end{table}")
    W()


plane_table("tab:sm_plane_base",
            "Pipeline sin malla, simetría planar: baseline multiplano (\\texttt{max\\_planes}$=3$) para los 14 prompts con "
            "corrida propia. $R$, $P$, SDE$_{\\text{ref}}$, $F1_{\\text{ref}}$ y $F1_{\\text{ref}}^{H}$ (Hungarian) se calculan "
            "\\emph{solo sobre los objetos con predicción} (convención de \\texttt{evaluate.py}); $R_{adj}=R\\cdot N_{obj}/850$ "
            "cuenta los objetos sin predicción como recall 0 y $F1_{adj}$ es la media armónica de $R_{adj}$ y $P$ (§\\ref{sec:sm_cobertura}). "
            "Fuente: \\texttt{results/experiments\\_22\\_09\\_2026/plane\\_sym\\_nomesh\\_comparison.csv}.",
            base_pl, "base")
plane_table("tab:sm_plane_proxy",
            "Pipeline sin malla, simetría planar: prompts sin corrida baseline propia, reportados mediante EXP-C en modo "
            "multiplano, que es idéntica al baseline (verificado: $\\Delta=0$ en las 42 combinaciones que tienen ambos).",
            extra_pl, "expC_mp3")

W("\\begin{table}[htbp]")
W("\\centering")
W("\\caption{Pipeline sin malla, simetría planar: efecto promedio de las ablaciones en modo multiplano "
  "(\\texttt{max\\_planes}$=3$, corrida \\texttt{plane\\_maxplanes3\\_rerun}). Diferencia ablación $-$ baseline, "
  "pareada sobre 42 combinaciones (prompt, $n_v$). $\\Delta N_{obj}$: cambio en objetos con predicción. "
  "La última columna cuenta las combinaciones en que $F1_{\\text{ref}}$ sube o baja más de 0.01.}")
W("\\label{tab:sm_plane_abl}")
W("\\resizebox{\\textwidth}{!}{%")
W("\\begin{tabular}{lrrrrrrrrrc}")
W("\\toprule")
W("Variante & $\\Delta R$ & $\\Delta R_{adj}$ & $\\Delta P$ & $\\Delta\\bar{n}_{pred}$ & $\\Delta F1_{\\text{ref}}$ & $\\Delta F1^{H}_{\\text{ref}}$ & $\\Delta$SDE$_{\\text{ref}}$ & $\\Delta N_{obj}$ & $\\Delta F1_{adj}$ & mejor / peor \\\\")
W("\\midrule")
for v, nm in [("expA_mp3", "EXP-A"), ("expC_mp3", "EXP-C"), ("expD_mp3", "EXP-D"), ("expF_mp3", "EXP-F")]:
    acc = {k: [] for k in ["R", "Ra", "P", "np", "f1", "f1h", "sde", "n", "F"]}
    for p in base_pl:
        for nv in NV:
            b = prow(p, "base", nv)
            x = prow(p, v, nv)
            nb, Rb, Pb, Rab, Fb = adj(b)
            nx, Rx, Px, Rax, Fx = adj(x)
            acc["R"].append(Rx - Rb)
            acc["Ra"].append(Rax - Rab)
            acc["P"].append(Px - Pb)
            acc["np"].append(fv(x, "n_planes_predicted_mean") - fv(b, "n_planes_predicted_mean"))
            acc["f1"].append(fv(x, "f1_ref") - fv(b, "f1_ref"))
            acc["f1h"].append(fv(x, "f1_ref_hungarian") - fv(b, "f1_ref_hungarian"))
            acc["sde"].append(fv(x, "sde_ref_mean") - fv(b, "sde_ref_mean"))
            acc["n"].append(nx - nb)
            acc["F"].append(Fx - Fb)
    f1 = np.array(acc["f1"])
    W(f"{nm} & {sgn(np.mean(acc['R']),3)} & {sgn(np.mean(acc['Ra']),3)} & {sgn(np.mean(acc['P']),3)} & "
      f"{sgn(np.mean(acc['np']),3)} & {sgn(np.mean(acc['f1']),3)} & {sgn(np.mean(acc['f1h']),3)} & "
      f"{sgn(np.mean(acc['sde']),4)} & ${np.mean(acc['n']):+.0f}$ & {sgn(np.mean(acc['F']),3)} & "
      f"{int(np.sum(f1 > 0.01))} / {int(np.sum(f1 < -0.01))} \\\\")
W("\\bottomrule")
W("\\end{tabular}}")
W("\\end{table}")
W()

W("\\begin{table}[p]")
W("\\centering")
W("\\caption{Pipeline sin malla, simetría planar: EXP-F (gate por SDE$_{\\text{ref}}$ real, umbral 0.02) frente al "
  "baseline, por prompt y $n_v$. Cada celda muestra baseline $\\rightarrow$ EXP-F. La cobertura cae en todas las filas; "
  "el recall ajustado por cobertura nunca mejora de forma apreciable.}")
W("\\label{tab:sm_plane_expf}")
W("\\resizebox{\\textwidth}{!}{%")
W("\\begin{tabular}{lrccccc}")
W("\\toprule")
W("Prompt & $n_v$ & cobertura & $R$ & $R_{adj}$ & $P$ & $F1_{\\text{ref}}$ \\\\")
W("\\midrule")
for p in base_pl:
    for nv in NV:
        b = prow(p, "base", nv)
        x = prow(p, "expF_mp3", nv)
        nb, Rb, Pb, Rab, Fb = adj(b)
        nx, Rx, Px, Rax, Fx = adj(x)
        W(f"{tt(p)} & {nv} & {nb/850*100:.0f}\\% $\\rightarrow$ {nx/850*100:.0f}\\% & {Rb:.3f} $\\rightarrow$ {Rx:.3f} & "
          f"{Rab:.3f} $\\rightarrow$ {Rax:.3f} & {Pb:.3f} $\\rightarrow$ {Px:.3f} & {fv(b,'f1_ref'):.3f} $\\rightarrow$ {fv(x,'f1_ref'):.3f} \\\\")
    if p != base_pl[-1]:
        W("\\addlinespace[2pt]")
W("\\bottomrule")
W("\\end{tabular}}")
W("\\end{table}")
W()

W("\\begin{table}[p]")
W("\\centering")
W("\\caption{Pipeline sin malla, simetría planar en modo un-solo-plano (\\texttt{max\\_planes}$=1$), salida de EXP-C "
  "(equivalente al baseline de un plano). Estas métricas sí imputan $90°$ a los objetos sin predicción, como en eje. "
  "Nótese la mediana exactamente igual a $40.0°$ en $n_v=6$ para ocho prompts distintos.}")
W("\\label{tab:sm_plane_single}")
W("\\scriptsize")
W("\\renewcommand{\\arraystretch}{0.92}")
W("\\begin{tabular}{lrrrrrrr}")
W("\\toprule")
W("Prompt & $n_v$ & $N_{obj}$ & $\\bar{\\varepsilon}$ & $\\tilde{\\varepsilon}$ & AUC & P@10° & P@15° \\\\")
W("\\midrule")
allp = base_pl + extra_pl
for p in allp:
    for nv in NV:
        r = prow(p, "expC", nv)
        if not r:
            continue
        W(f"{tt(p)} & {nv} & {r['n_objects']} & {f(fv(r,'angular_error_mean'),1)} & {f(fv(r,'angular_error_median'),1)} & "
          f"{f(fv(r,'auc_angular'),3)} & {f(fv(r,'precision_10deg'),3)} & {f(fv(r,'precision_15deg'),3)} \\\\")
    if p != allp[-1]:
        W("\\addlinespace[1pt]")
W("\\bottomrule")
W("\\end{tabular}")
W("\\end{table}")
W()

# ---------------- CENTER BIAS ----------------
W("\\begin{table}[p]")
W("\\centering")
W("\\caption{Diagnóstico de colapso al centro horizontal de la imagen: porcentaje de puntos no cenitales con "
  "$|x-500|<30$ (en $n_v=1$ la única vista es cenital, por lo que se muestra el porcentaje total). Veredicto del script: "
  "$>50\\%$ ``problema confirmado'', $>20\\%$ ``parcial''. Fuente: \\texttt{results/diagnostics/*\\_center\\_bias\\_summary.csv}.}")
W("\\label{tab:sm_centerbias}")
W("\\begin{subtable}[t]{0.49\\textwidth}")
W("\\centering\\scriptsize")
W("\\resizebox{\\linewidth}{!}{%")
W("\\begin{tabular}{lrrrr}")
W("\\toprule")
W("Prompt & 1 & 6 & 14 & 26 \\\\")
W("\\midrule")
for sym, col in [("axis", None)]:
    pass


def cb_rows(sym):
    cb = load(RES + rf"\diagnostics\{sym}_sym_center_bias_summary.csv")
    for e in sorted(set(r["experiment_id"] for r in cb)):
        if "filtered" in e:
            continue
        rr = {r["n_views"]: r for r in cb if r["experiment_id"] == e}
        cells = [f"{float(rr[nv]['pct_centered' if nv == '1' else 'pct_noncenital_centered'])*100:.0f}" if nv in rr else "--"
                 for nv in ["1", "6", "14", "26"]]
        W(f"{tt(e.replace(sym + '_', ''))} & " + " & ".join(cells) + " \\\\")


cb_rows("axis")
W("\\bottomrule")
W("\\end{tabular}}")
W("\\caption{Eje (\\%).}")
W("\\end{subtable}\\hfill")
W("\\begin{subtable}[t]{0.49\\textwidth}")
W("\\centering\\scriptsize")
W("\\resizebox{\\linewidth}{!}{%")
W("\\begin{tabular}{lrrrr}")
W("\\toprule")
W("Prompt & 1 & 6 & 14 & 26 \\\\")
W("\\midrule")
cb_rows("plane")
W("\\bottomrule")
W("\\end{tabular}}")
W("\\caption{Plano (\\%).}")
W("\\end{subtable}")
W("\\end{table}")
W()
O.close()

# ---------------- numbers used in the prose (printed, not written) ----------------
wm_ax = load(RES + r"\experiments_17_08_2026\axis_sym_comparison.csv")
wm_pl = load(RES + r"\experiments_17_08_2026\plane_sym_comparison.csv")
for rows, keys in [(wm_ax, [("axis_v05_1", "26"), ("axis_v06", "26"), ("axis_v04", "26"), ("axis_v05_1_flowC", "26")]),
                   (wm_pl, [("plane_v04", "6"), ("plane_v04", "14"), ("plane_v04_1", "14"), ("plane_v02", "6")])]:
    for e, nv in keys:
        r = [x for x in rows if x["experiment"] == e and x["n_views"] == nv and x["method"] == "svd"]
        if r:
            r = r[0]
            print(f"with-mesh {e} nv={nv} svd: nobj={r['n_objects']} mean={fv(r,'angular_error_mean'):.2f} "
                  f"med={fv(r,'angular_error_median'):.2f} auc={fv(r,'auc_angular'):.3f} p10={fv(r,'precision_10deg'):.3f}")

# trivial "always X" plane angular metrics on the local sample
errs = []
for t in sorted(glob.glob(REPO + r"\Experiments\objects\curated_plane_sym_obj\*.txt")):
    els = ev.parse_true_label(__import__("pathlib").Path(t))["elements"]
    errs.append(min(ev.angular_error_deg(np.array([1.0, 0, 0]), np.array(e["normal"])) for e in els))
print(f"always-X plane, local sample n={len(errs)}: mean={np.mean(errs):.2f} med={np.median(errs):.2f} "
      f"auc={ev.auc_from_errors(errs, ev.AUC_ANGULAR_MAX):.3f} p10={np.mean([e < 10 for e in errs]):.3f}")
print("wrote", OUT)
