# Reviews of Submission28

## Meta Review of Submission28 by Area Chair QwMK

Meta Review by Area Chair QwMK
03 Aug 2026, 04:56 (modified: 08 Aug 2026, 18:18)
Area Chairs, Authors, Reviewers, Program Chairs Revisions

### Metareview

The paper proposes testing a VLM (Molmo2) for 3D symmetry recovery from multi-view 2D renders. The authors analyzed various prompt strategies for ShapeNet shapes, concluding that varying levels of geometric guidance significantly impact performance.

Overall, reviewers appreciate the empirical analysis, with all praising the experimental design and the failure cases provided. The main concerns lie in the limited methodological novelty and in some unclear aspects of the paper. While a more thorough experimentation would be interesting, for the scope of a workshop short paper, the contribution seems sufficient to elicit a discussion. The AC suggests that the authors integrate all the clarifications asked by the reviewers, and reccomand acceptance.

**Recommendation:** Accept (Poster)
**Confidence:** 4: The area chair is confident but not absolutely certain

---

## Insightful Study of Prompting for 3D Symmetry Detection

Official Review by Reviewer efDX
28 Jul 2026, 16:28 (modified: 08 Aug 2026, 18:21)
Program Chairs, Area Chairs, Reviewers, Authors Revisions

### Review

**Summary:**
The manuscript investigates whether a pointing-capable VLM can recover 3D symmetry axes and planes from multi-view 2D images without explicit 3D geometry by comparing different prompting strategies
The experiments show that hand-engineered prompts outperform more delegated prompting, particularly for planar symmetry, providing insights into the geometric reasoning capabilities of contemporary VLMs

**Strenghts:**
- The authors investigate an interesting question regarding geometric reasoning in vision-language models
- The experiments are well motivated with clear comparisons between prompting strategies
- The observed failure modes provide useful insights into current VLM behaviors

**Weaknesses**
- Several conclusions rely on qualitative observations (e.g., evenly spaced pointing behavior) rather than quantitative analyses
- The evaluation would be improved by comparisons with additional baselines or alternative pointing-capable VLMs.

**Rating:** 6: Marginally above acceptance threshold
**Confidence:** 2: The reviewer is willing to defend the evaluation, but it is quite likely that the reviewer did not understand central parts of the paper

---

## Evaluating Multi-View VLM Pointing for 3D Symmetry Detection

Official Review by Reviewer hjNG
28 Jul 2026, 08:10 (modified: 08 Aug 2026, 18:21)
Program Chairs, Area Chairs, Reviewers, Authors Revisions

### Review

**Summary**
This paper studies whether a pointing-capable VLM (Molmo2) can recover a 3D rotational axis or reflection plane from multiple rendered views. Molmo2 is prompted to select 2D points related to the object's symmetry. These points are back-projected onto the mesh, consolidated across views, and fitted with SVD to obtain a 3D line or plane.

The paper compares three prompting strategies with decreasing amounts of geometric guidance: direct pointing, description-augmented pointing, and delegated pointing. The main finding is that delegated pointing remains close to direct pointing for axes but fails for planes. The paper attributes this failure to Molmo producing evenly spaced patterns instead of reasoning about each view.

**Strengths**
- The paper asks an interesting, timely, and relevant question about the geometric reasoning capabilities of VLMs.
- Comparing prompts with different amounts of geometric scaffolding is useful and a good study. The large difference between axis and plane prediction shows that maybe VLM performance is highly dependent on the type of geometric structure it is being inferred on.
- The method is simple and easy to follow. It combines VLM pointing with standard multi-view aggregation and geometric fitting in a zero-shot configuration.
- The paper provides limitations and failure cases alongside successful samples.

**Weaknesses**
- The central "without mesh access" claim does not match the method. Section 3 converts each Molmo point into 3D by ray casting against the object mesh. Thus, only Molmo lacks mesh access. the complete pipeline requires the mesh and calibrated cameras. A 2D point defines a ray, not a 3D location, so this step cannot be applied to photographs alone without depth estimation or cross-view triangulation. The cultural-heritage motivation and the conclusion should be reframed accordingly.

- The geometry of the axial fitting step is unclear. A rotational axis usually lies inside the object, while ray–mesh intersection returns a surface point. A pixel on the projected visual centerline will generally intersect the front surface rather than the 3D axis. The paper should justify why fitting PCA to these surface intersections recovers the internal axis.

- Although SDE is explicitly presented as a complementary, coverage-blind metric, its disagreement with the angular evaluation remains unexplained. Delegated pointing has an ( ) median angular error but the lowest SDE. This may indicate alternative valid symmetries, different evaluated subsets, or degeneracies in SDE. It does not invalidate the primary angular result, but it weakens the conclusion that delegated pointing is geometrically worse without further analysis.

- Axis accuracy is still limited. The best median angular error is ( ), so the results mainly show that direct and delegated prompting perform similarly, not that either produces accurate axis estimates.

**Overall assessment**
The paper presents a useful diagnostic question and is relevant to GeoInt. The observation that axes and planes may require different amounts of prompt scaffolding could lead to an interesting discussion about VLM geometric reasoning.

However, the current framing overstates what the method demonstrates. The complete pipeline uses mesh-based ray casting and is therefore a mesh-assisted symmetry-fitting method, rather than a photograph-only 3D symmetry detector. The geometry of fitting an internal rotational axis from surface intersections is also not sufficiently justified. In addition, the disagreement between the angular and SDE results for plane symmetry is not discussed, and the prompting strategies receive different amounts of post-processing tuning. The exact prompts and some evaluation details are also missing. These concerns affect the interpretation and technical support for the main claims, even under the more flexible standard for a Track 1 work-in-progress submission.

**Rating:** 5: Marginally below acceptance threshold
**Confidence:** 3: The reviewer is fairly confident that the evaluation is correct

---

## Review for Prompted Geometry: Multi-View VLM Pointing for Zero-Shot 3D Symmetry Detection

Official Review by Reviewer Mv7E
25 Jul 2026, 17:25 (modified: 08 Aug 2026, 18:21)
Program Chairs, Area Chairs, Reviewers, Authors Revisions

### Review

The paper explores whether a pointing capable VLM (Molmo2) can recover 3D symmetry axes and planes from multiview rendered images without access to meshes or task specific training. The key contribution is not a new symmetry detector but an empirical study of prompting strategies, showing that removing explicit geometric guidance causes the VLM to produce mechanically regular point patterns instead of reasoning about geometry, particularly for planar symmetry.

**Strengths**

- clean experimental design: the three prompting strategies: direct, description augmented, delegated, form a nice spectrum of decreasing geometric supervision, making the comparisons easy to interpret
- interesting negative results: the most interesting observation is that delegated prompting often produces evenly spaced points instead of semantically meaningful ones. these negative findings are valuable when they reveal systematic model behaviour rather than isolated failures. the manual inspection provides a plausible explanation for the degradation in planar symmetry detection.
- reasonable geometry pipeline: the back projection pipeline is technically sound. it is a reasonable and simple way to convert VLM outputs into 3D geometry.

**Weaknesses**

- limited novelty: this is primarily an empirical analysis paper. all components of the proposed method already exist. the contribution is largely in the prompting study rather than algorithmic innovation.
- limited model diversity: all experiments included in the paper use Molmo2-8B. the conclusions would be much stronger if the same trends held across multiple pointing-capable VLMs. currently it is unclear to me whether the observations are a Molmo phenomenon or a general property.
- limited datasets for evaluation: currently everything is evaluated on ShapeNet renders. real photographs (the motivating application mentioned in the introduction) are never tested. this substantially limits the practical significance.

the paper is clearly written and investigates an interesting question. however, I find the contribution to be relatively limited. the work is largely an empirical prompting study built on existing components, and the conclusions are demonstrated only on a single model and a synthetic dataset. while the observed failure mode is interesting, I do not believe the paper provides sufficient methodological novelty or experimental breadth for a stronger recommendation. I would be interested to see whether the findings generalize to other pointing-capable VLMs and to real image settings.

**Rating:** 5: Marginally below acceptance threshold
**Confidence:** 3: The reviewer is fairly confident that the evaluation is correct
</content>
