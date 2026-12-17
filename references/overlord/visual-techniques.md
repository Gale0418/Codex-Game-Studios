# Visual techniques library — 120 conditional cards

Source inspiration: user-supplied design vocabulary; independently summarized for studio use. Not a mandatory checklist. Choose techniques that support the art bible and game loop. For each selected technique state intended effect, implementation, adverse effects, and measurable or visible evidence. Incompatible techniques belong to different scenes, objects, shots or alternatives, not the same global preset.

## 1. Lighting / 攝影布光

Verification: Compare matched cameras, exposure, light directions and shadow/contact behavior; use screenshots and measured costs.

| Technique | When and how to apply |
| --- | --- |
| Rembrandt lighting／倫勃朗光 | Portrait key creates a cheek triangle; only when character framing benefits. |
| Butterfly lighting／蝴蝶光 | Frontal overhead portrait key; avoid flattening faces that need side form. |
| Rim lighting／輪廓逆光 | Separate silhouettes from backgrounds, not neon outlines on everything. |
| Chiaroscuro／明暗對照 | Concentrate light on focal forms; retain gameplay readability in shadows. |
| Visible volumetric scattering／丁達爾效應 | Light shafts in participating media; use plausible density and budget. |
| Caustics／焦散 | Focused refracted/reflected light on surfaces; distinguish approximation from physical simulation. |
| Fresnel reflection／菲涅爾反射 | View-angle-dependent reflection; tune material IOR, do not force glowing edges. |
| Diffuse soft light／柔光漫射 | Broad source creates soft shadow transition; preserve contact and form. |
| Hard-light silhouette／硬光剪影 | Sharp shadows and clear outline; check navigation and readability. |
| Ambient occlusion／環境光遮蔽 | Local indirect-light occlusion; avoid black seams and double-darkening. |

## 2. CMF / 工業材質

Verification: Inspect close-up and grazing-angle renders, roughness/normal maps, scale, lighting, cost and material consistency.

| Technique | When and how to apply |
| --- | --- |
| Anodized aluminum／陽極氧化鋁 | Fine metallic surface with controlled roughness/color. |
| Brushed anisotropy／拉絲各向異性 | Directional microstructure and highlights; align with fabrication direction. |
| CNC chamfer／CNC 倒角 | Actual or baked bevel catches highlight at believable scale. |
| Bead-blasted matte／噴砂微霧面 | Fine diffuse microsurface; not zero specular. |
| PVD coating／PVD 真空鍍膜 | Reflective coated metal with plausible hue and roughness. |
| Ceramic glaze／陶瓷釉面 | Glazed dielectric highlights; keep base color and coat distinct. |
| Fluted glass／長虹玻璃 | Directional ribbed refraction; test legibility through it. |
| Frosted translucency／磨砂半透 | Scattering/transmission approximation with softened background. |
| Liquid metal／液態金屬 | High-reflectance material and deforming surface only when intended. |
| Soft-touch matte／親膚微磨砂 | Fine rough coating; avoid noisy plastic look. |

## 3. Optics / 鏡頭

Verification: Compare in actual gameplay camera plus deliberate cinematics; preserve aiming, motion comfort and interaction visibility.

| Technique | When and how to apply |
| --- | --- |
| Shallow depth of field／淺景深 | Focal isolation; avoid hiding threats or interactables. |
| Bokeh／焦外光斑 | Lens-aperture-shaped defocus of point lights. |
| Tilt-shift miniature／移軸微縮 | Selective plane of focus for toy scale; avoid if scale should feel immense. |
| Anamorphic flare／變形寬銀幕眩光 | Directional streak from bright sources; keep controlled. |
| Wide-angle perspective／廣角畸變 | Exaggerated near-far scale via close camera; lens distortion is distinct. |
| Telephoto compression／長焦壓縮 | Distant viewpoint compresses apparent depth; choose for framing. |
| Dolly zoom／希區考克變焦 | Coordinated focal length and camera movement; offer reduced-motion alternative. |
| Macro close-up／微距特寫 | Show fine fabrication and surface detail. |
| Chromatic aberration／光學色散 | Subtle optical color separation; avoid impaired readability or discomfort. |
| Vignette／暗角 | Controlled peripheral darkening; never obscure important UI. |

## 4. Color / 色彩科學

Verification: Compare calibrated screenshots and luminance contrast, color-vision alternatives and semantic consistency; ratios are heuristics.

| Technique | When and how to apply |
| --- | --- |
| 60-30-10 | Approximate dominant/secondary/accent proportion, not a mandatory numeric ratio. |
| Restricted monochrome accent／單光譜克制 | Neutral base plus semantic accent; support non-color cues. |
| Hue shifting／色相偏移 | Warm/cool hue changes under light and shadow. |
| Split complementary／分裂互補色 | Controlled contrast with two neighbors of complement. |
| Muted palette／莫蘭迪灰階 | Low-saturation calm; preserve differentiation. |
| Teal-orange separation／青橙分離 | Warm/cool cinematic separation; avoid indiscriminate grading. |
| High key／高調明度 | Predominantly high luminance; still show hierarchy. |
| Low key／低調明度 | Predominantly low luminance; maintain readable gameplay. |
| Color assimilation／色彩同化 | Fine-pattern perceptual blending; validate at target scale. |
| Dark-surface luminance hierarchy／暗色層級提亮 | Separate depth by relative luminance; descriptive technique, not a standard law. |

## 5. Composition / 構圖

Verification: Inspect focal order, navigation landmarks, crop-safe zones, and multi-camera composition.

| Technique | When and how to apply |
| --- | --- |
| Negative space／留白 | Reserve breathing and functional UI space. |
| Rule of thirds／三分法 | Optional off-center focal arrangement. |
| Golden spiral／黃金螺旋 | Optional curved eye-path; don't force arbitrary geometry. |
| Framing／框景 | Use architecture or foreground to frame action. |
| Leading lines／縱深引導線 | Guide attention and routes. |
| Axial symmetry／軸線對稱 | Ceremonial balance; avoid repetitive layouts when variety matters. |
| Dynamic diagonals／動態對角線 | Direct movement and tension. |
| Centered isolated subject／居中微雕 | Product-like focus with clear background. |
| Scale contrast／尺度對比 | Small familiar reference clarifies large structures. |
| Golden section／黃金切割 | Proportion heuristic, not a proof of quality. |

## 6. Typography / 排版

Verification: Check screenshots at target devices, text wrapping, localization, contrast, font licensing and user scaling.

| Technique | When and how to apply |
| --- | --- |
| Swiss grid／瑞士網格 | Aligned columns and hierarchy. |
| Baseline grid／基線網格 | Consistent vertical rhythm without clipping multilingual text. |
| Modular scale／黃金模數 | Consistent type size steps, adjusted for legibility. |
| Counters／字懷與字腔 | Open interior letterforms for small text. |
| Margins and bleed／版心與出血 | Safe zone and print crop; for screens use safe area. |
| Font pairing／字體配對 | Complementary faces and language coverage. |
| Tracking／整體字距 | Spacing appropriate to case, script, size and readability. |
| Weight contrast／字重對比 | Hierarchy with readable weights. |
| Variable font axes／可變字體軸 | Controlled width, weight and slant with fallback. |
| Visual anchor／視覺錨點 | One clear initial point; secondary navigation remains findable. |

## 7. Motion / 動效

Verification: Record before/after clips and input response; measure durations, prevent visual nausea and respect reduced motion.

| Technique | When and how to apply |
| --- | --- |
| Squash and stretch／擠壓與拉伸 | Show impact and material elasticity. |
| Anticipation／預備動作 | Telegraph action without excessive input delay. |
| Follow-through and overlap／跟隨與重疊 | Secondary movement trails main body. |
| Speed stretch／速度拉伸 | Directional deformation on fast stylized motion. |
| Quintic easing／五次緩動 | Smooth chosen easing curve; inspect acceleration and responsiveness. |
| Underdamped spring／欠阻尼彈簧 | Controlled oscillation with measurable damping. |
| Overshoot／過衝回彈 | Brief controlled overshoot; no overshoot on critical controls if confusing. |
| Hit stop／頓幀衝擊 | Short intentional impact freeze; keep input responsiveness. |
| Seamless loop／相位無縫循環 | Match position and where relevant velocity at seam. |
| Stagger／交錯編排 | Sequential reveal matching causal rhythm. |

## 8. Art styles / 藝術流派

Verification: Select a coherent art direction and exceptions; use references lawfully and avoid copying recognizable IP.

| Technique | When and how to apply |
| --- | --- |
| Bauhaus／包浩斯 | Geometric form and functional hierarchy. |
| Wabi-sabi／侘寂 | Natural imperfection and restraint. |
| Swiss minimalism／瑞士極簡 | Grid, whitespace and typographic order. |
| Brutalism／粗野主義 | Exposed mass, structure and hard edges. |
| Apple-like industrial minimalism／蘋果工業風 | Clean material and optical control; no brand copying. |
| Braun-like functionalism／博朗功能風 | Purposeful markings, controls and restrained accents; no trademark copying. |
| Glassmorphism／玻璃擬態 | Translucent layers and thin edges; check contrast. |
| Film grain／膠片顆粒 | Fine controlled grain; never mask low-quality assets. |
| Screen printing／絲網印刷 | Layered graphic color and print texture. |
| Cyber minimalism／賽博極簡 | Sparse technical markings and narrow accent palette. |

## 9. Brand / 識別

Verification: Test monochrome, small sizes, varied backgrounds, accessible color and consistent application; avoid trademark conflict.

| Technique | When and how to apply |
| --- | --- |
| Negative-space double meaning／負空間雙關 | Second motif emerges from empty area. |
| Visual hammer／視覺錘 | Memorable distinctive motif. |
| Logo lockup／徽標鎖合 | Controlled symbol/text proportions. |
| Construction grid／幾何製圖網格 | Useful geometric alignment, not decorative fake diagrams. |
| Clear space／最小安全淨空 | Keep surrounding clutter out. |
| Monochrome/reversed test／單色反白 | Check silhouette and contrast independent of hue. |
| Supporting graphics／輔助圖形 | Extend motif into flexible patterns. |
| Dynamic identity／動態標識 | Consistent identity across state and motion. |
| Brand palette／品牌色盤 | Define semantic primary, neutral and accent colors. |
| Visual consistency／視覺一致性 | Keep shared visual rules across assets and UI. |

## 10. Architecture / 空間

Verification: Inspect floorplan, collision, scale, navigable paths, silhouette from multiple angles, lighting and budget.

| Technique | When and how to apply |
| --- | --- |
| Exposed concrete／清水混凝土 | Concrete pores, joints and realistic mass. |
| Louver shadow／格柵光影 | Rhythmic light/shade and orientation. |
| Cantilever／懸挑結構 | Clear structural logic or intentional fictional support. |
| Material contrast／材質對撞 | Complementary cold/warm or rough/smooth surfaces. |
| Spatial depth／空間縱深 | Foreground, midground and background composition. |
| Interlocking volumes／體塊穿插 | Coherent geometric mass and connection. |
| De-ornamentation／去裝飾化 | Remove redundant decoration, keep functional detail. |
| Mirror extension／鏡面延伸 | Reflection can increase apparent space; avoid false navigation cues. |
| Diffuse skylight／漫射天光 | Broad overhead daylight and contact shading. |
| Seamless display stage／極簡展台 | Isolated asset review background, not substitute for real scene. |

## 11. Data visualization / 資訊圖表

Verification: Compare actual decisions supported by UI; ensure truthful scales, legends, units, text and non-color semantics.

| Technique | When and how to apply |
| --- | --- |
| Data-ink ratio／資料墨水比 | Minimize decoration, preserve context and accessibility. |
| Chartjunk／圖表垃圾 | Remove noninformative chart effects. |
| Sparkline／微型趨勢線 | Compact trend, with scale/context when needed. |
| Small multiples／小多圖矩陣 | Comparable charts with consistent axes. |
| Sankey／桑基流向 | Width shows conserved flows where relevant. |
| Heatmap／熱力矩陣 | Ordered scale and visible legend. |
| Radial spectrum／徑向頻譜 | Use for cyclic or spectral data; avoid unnecessary radial UI. |
| Semantic color scale／語義色階 | Consistent statuses plus redundant cues. |
| Outlier emphasis／異常值凸顯 | Highlight verified deviations without distorting scales. |
| Information signal-to-noise／資訊信噪比 | Useful decision signals vs distracting detail. |

## 12. AI art control / 生成控制

Verification: Inspect real final assets, reference fidelity, geometry, compositing and provenance. Do not rely on prompt wording as verification.

| Technique | When and how to apply |
| --- | --- |
| No spurious overlay／零畫布角標 | Avoid accidental generated text or fake UI; preserve required attribution. |
| Material anchoring／材質錨定 | Use actual material/texture parameters and reference. |
| Light direction constraint／光源方向鎖定 | Consistent key/fill and shadow direction. |
| Focal length specification／焦段指定 | Specify camera position/sensor/field of view; focal length alone doesn't determine perspective. |
| Palette constraint／色彩光譜收斂 | Limit colors where appropriate and verify output. |
| Negative constraints／負向提示 | Explicit exclusions; inspect actual results rather than trusting prompt. |
| Cross-asset consistency／風格一致性 | Shared scale, palette, geometry and lighting rules. |
| Subject occupancy／主體占比 | Framing target adjusted to view and gameplay. |
| De-plasticizing／質感去塑料化 | Believable roughness, bevels and detail; noise alone isn't enough. |
| Focus hierarchy／構圖焦點鎖定 | Clear focal priority; allow necessary gameplay signals. |
