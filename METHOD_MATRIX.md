# CogSecSkills method coverage matrix (100 methods)

Library: CogSecSkills v1.8.0 local checkout · coverage: **100/100** · missing: 0

Every method below was screened against the SOTA RESEARCH audit evidence.
Reports name each technique, tie findings to sources, and mark methods as
applied, limited, or not applicable with reasons. Coverage counts method
application records; it does not mean every method yielded a distinct finding.

## Structured Analytic Techniques (SAT) — 34 methods

| method | report(s) | applicability | confidence | application note |
|---|---|---|---|---|
| `sat.getting_started_checklist` — Getting Started Checklist | sat-01-structured-mapping | Applied | High | Framed the audit as artifact-vs-claim mapping at fa9259a; 6 drivers and 8 assumptions logged. Load-bearing uncertain assumptions are A2 statement fidelity, A3 audit referent, A4 co |
| `sat.customer_aims_checklist` — Customer (AIMS) Checklist | sat-01-structured-mapping | Applied | High | Target Message blends supported counts/pins with unsupported audit/autonomy; Storyline omits 119 outside-Lean records, 197 reused roots, the omitted 21 Dec release and missing lice |
| `sat.issue_redefinition` — Issue Redefinition | sat-01-structured-mapping | Applied | High | Seven restatements; preferred framing is 'which specific claims at pinned commit fa9259a are supported, partly supported or unsupported, with the unit = record/claim and the reader |
| `sat.chronologies_and_timelines` — Chronologies & Timelines | sat-01-structured-mapping | Applied | High | 18-event UTC timeline shows publication before green build on 21 Dec (b520eda 21:56Z; e7d8a14 run green 23:39Z–00:42Z; withdrawal 03:32Z, 5h36m), 27 Nov release predating repo (2 D |
| `sat.sorting` — Sorting | sat-01-structured-mapping | Applied | High | Sorted by field, release and evidence profile. Outliers: 8 audit exceptions (all 23 Dec), 5 same-path republished IDs, exact-query-all-gaps never-built root, 71 isolates, 70 uncred |
| `sat.ranking_and_prioritization` — Ranking & Prioritization | sat-01-structured-mapping | Applied | Medium | Weighted ranking (impact 0.40, evidence 0.30, urgency 0.30): full HEAD CI 5.0; define/retract audit 4.7; erratum/withdrawal 4.3; correct workflow/autonomy wording 4.0; statement re |
| `sat.analytic_matrices` — Analytic Matrices | sat-01-structured-mapping | Applied | High | Release×field matrix shows staged topic batching; 202-record evidence matrix shows 194 audit phrase vs 45 detailed footnote vs 8 exceptions, 119 outside-Lean, 132 credited vs 70 un |
| `sat.network_analysis` — Network Analysis | sat-01-structured-mapping | Applied | High | papers.js graph: 206 edges, 113 components (42 with edges), 36 cliques, 71 isolates; K13=78 edges (38%) from arXiv 2611.10136, K7=21 (10%); degree = clique size −1; betweenness deg |
| `sat.mind_maps_and_concept_maps` — Mind Maps & Concept Maps | sat-01-structured-mapping | Applied | Medium | Labeled claim→evidence→trust-signal→failure-mode graph. Missing/orphan nodes: named auditor, license, system/model disclosure, external peer review, errata channel. Contradictions: |
| `sat.process_and_gantt_mapping` — Process & Gantt Mapping | sat-01-structured-mapping | Applied | Medium | Seven-step pipeline S1–S7; critical path proof/Lean→CI→release/verification→external audit. Choke points: 350-min CI group and 45.8 GiB BaseH4; irreversible public release; unnamed |
| `sat.structured_brainstorming` — Structured Brainstorming | sat-01-structured-mapping | Applied | Medium | 15-item raw inventory across benign engineering, production model, claim discipline and adversarial mimicry. Best-supported composite is good-faith formalization with overbroad tem |
| `sat.nominal_group_technique` — Nominal Group Technique | sat-01-structured-mapping | Limited | Medium | Simulated five-role NGT (10 points each, total 50; no live group): full CI 10, audit definition 10, erratum 9, statement faithfulness 7, governance/license 7, workflow/autonomy wor |
| `sat.starbursting` — Starbursting | sat-01-structured-mapping | Applied | High | 24 questions across Who/What/When/Where/Why/How. Top unknowns: auditor identity/scope, exact CI scope, how to verify at HEAD, statement faithfulness, reason/visibility of 21 Dec wi |
| `sat.cross_impact_matrix` — Cross-Impact Matrix | sat-01-structured-mapping | Applied | Medium | Six-driver matrix: claim calibration row 10/col 11 (highest-throughput hub); CI coverage row 9; correction visibility row 5/col 9 under conditional R→E=−2; governance row 6/col 9.  |
| `sat.morphological_analysis` — Morphological Analysis | sat-01-structured-mapping | Limited | Medium | Six-parameter box = 2,160 raw configurations; after P4/P6 evidence pruning ~480 (not fully enumerated). Most likely observed: reuse-only + self-stated/outside-Lean + generic audit  |
| `sat.quadrant_crunching` — Quadrant Crunching | sat-01-structured-mapping | Applied | Medium | Axes claim strength × evidence strength. Risk cell (strong claim/partial evidence) is populated by 149 generic-audit records, 53 unhedged self-claims, 33 settle summaries, 197 reus |
| `sat.alternative_futures_scenarios` — Alternative Futures (Scenarios) | sat-01-structured-mapping | Limited | Medium | Four non-probabilistic futures on verification completeness × accountability trajectory: Verified & settled, Partially verified, Correction & reform, Neglect. Current signposts mix |
| `sat.indicators_generation` — Indicators Generation | sat-02-hypotheses-and-critique | applied | high | 15 candidate indicators; 11 retained (9 high, 2 medium), 2 invalid, 1 low dropped, 1 context-only. H5/H6 coverage thin. |
| `sat.indicators_validation` — Indicators Validation | sat-02-hypotheses-and-critique | applied | high | 9 high/medium, 1 low, 5 invalid/dropped; H4/H5/H6 coverage gaps. |
| `sat.signposts_of_change` — Signposts of Change | sat-02-hypotheses-and-critique | applied | medium | 10 signposts with thresholds and update rules; SP1 (full CI) and SP3 (erratum) are the highest-value. |
| `sat.analysis_of_competing_hypotheses` — Analysis of Competing Hypotheses (ACH) | sat-02-hypotheses-and-critique | applied | medium-high | Weighted inconsistency: H2 0, H3 1, H4 3, H1 8, H5 8, H6 10. H3 is the best-supported specific critique; H2 is broad/unfalsified; H1 core supported, full package not. |
| `sat.key_assumptions_check` — Key Assumptions Check | sat-02-hypotheses-and-critique | applied | medium | 7 load-bearing and uncertain: novelty, statement faithfulness, audit, CI claim, release history, autonomy, withdrawal reason. |
| `sat.multiple_hypothesis_generation` — Multiple Hypothesis Generation | sat-02-hypotheses-and-critique | applied | high | H1–H6 operationalized on autonomy/verification/novelty; H2 split into H2a/H2b; residual 'insufficient public evidence' retained. |
| `sat.diagnostic_reasoning` — Diagnostic Reasoning | sat-02-hypotheses-and-critique | applied | medium-high | Withdrawal-after-green-build (D1) and the audit-phrase pattern (D2) are the most diagnostic; citations (D4) and 0-sorry artifacts (D6) most disconfirm H4/H6. |
| `sat.argument_mapping` — Argument Mapping | sat-02-hypotheses-and-critique | applied | medium | C1/C3 structurally supported; C2 (autonomy) unsupported; C4 caveated; C5 aim not achievement; C6 mostly supported with disclosed exceptions. |
| `sat.structured_analogies` — Structured Analogies | sat-02-hypotheses-and-critique | limited | medium | Lean verification scales; it does not establish novelty; external scrutiny and named authorship are the differentiators; OpenAI anchor bias flagged. |
| `sat.red_hat_analysis` — Red Hat Analysis | sat-02-hypotheses-and-critique | limited | medium | Most probable hostile-critic COA: public audit citing CI cancellation, audit boilerplate, silent withdrawal; most dangerous: false headline theorem/plagiarism. |
| `sat.outside_in_thinking` — Outside-In Thinking | sat-02-hypotheses-and-critique | applied | medium | Macro forces support H2/H3 and challenge H1's 'fully autonomous' framing; priority norms strained by AI-generated math. |
| `sat.causal_flow_diagramming` — Causal Flow Diagramming | sat-02-hypotheses-and-critique | applied | medium | One reinforcing loop (hype→scrutiny→correction), one mixed throughput→CI-load→verification-debt loop, two balancing loops (correction-trust, CI capacity); 6 leverage points. |
| `sat.premortem_analysis` — Premortem Analysis | sat-02-hypotheses-and-critique | applied | high | Top project risks: false/weak theorem (20), priority scandal (15), CI exposure (12), autonomy exposure (12); top audit risk: link integrity mistaken for statement faithfulness (16) |
| `sat.devils_advocacy` — Devil's Advocacy | sat-02-hypotheses-and-critique | applied | medium-high | Counter-case ('Potemkin catalogue') identifies real soft spots but fails on the bulk; consensus survives with caveats. |
| `sat.team_a_team_b` — Team A / Team B | sat-02-hypotheses-and-critique | applied | medium-high | Team A wins artifact integrity; Team B wins claim discipline and transparency; H1-as-advertised loses, mathematical core survives. |
| `sat.structured_self_critique` — Structured Self-Critique | sat-02-hypotheses-and-critique | applied | high | 8 challenges; 8 revisions (core/package split, autonomy framing, audit ambiguity, snapshot bias, H4 self-correction, H2a/H2b, 202 caveat, audit premortem). |
| `sat.what_if_analysis` — What-If Analysis | sat-02-hypotheses-and-critique | applied | medium | Statement-scope mismatch 15–25%; substantial human orchestration 60–70%; material citation error 20–30%; abandonment within 6 months 30–40%. |

## Cognitive Security — 24 methods

| method | report(s) | applicability | confidence | application note |
|---|---|---|---|---|
| `cognitive_security.narrative_threat_assessment` — Narrative Threat Assessment | cogsec-01-narrative-and-trust | applied | medium | Captured master, scale, verification and social claims; identified audience levers; rated reach and harm. |
| `cognitive_security.source_credibility_evaluation` — Source Credibility Evaluation | cogsec-01-narrative-and-trust | applied | medium-high | Two-axis Admiralty grading kept separate; source letter C with claim-class variance; claim matrix produced. |
| `cognitive_security.manipulation_technique_identification` — Manipulation Technique Identification | cogsec-01-narrative-and-trust | applied | medium | Technique-by-technique catalogue with passages, targeted vulnerabilities and potency. |
| `cognitive_security.prebunking_inoculation_design` — Prebunking & Inoculation Design | cogsec-01-narrative-and-trust | applied (design only; not deployed or tested) | medium | Six technique-based inoculation points with warning, weakened dose, refutation and call to action; four efficacy-check items. |
| `cognitive_security.cognitive_bias_audit` — Cognitive Bias Audit | cogsec-01-narrative-and-trust | applied (reader-side credibility judgment) | medium | Nine reader-side biases with quoted triggers, distortion magnitude and debiasing action; self-audit included. |
| `cognitive_security.influence_operation_mapping` — Influence Operation Mapping | cogsec-01-narrative-and-trust | limited - no operation detected | medium | ABCD decomposition reported as a negative finding with change indicators. |
| `cognitive_security.disinformation_campaign_analysis` — Disinformation Campaign Analysis | cogsec-01-narrative-and-trust | limited - claim classification only | medium-high | Classified items as verified artifact facts, unverified novelty, unsubstantiated framing, material omission, and verified positive controls. |
| `cognitive_security.rumor_and_virality_assessment` — Rumor & Virality Assessment | cogsec-01-narrative-and-trust | applied with limited data | low-medium | Seven-factor potential scoring plus observed-spread estimate. |
| `cognitive_security.epistemic_security_posture_review` — Epistemic Security Posture Review | cogsec-01-narrative-and-trust | applied | medium | Six-dimension posture scorecard; ranked attack surfaces; remediation roadmap. |
| `cognitive_security.trust_and_credibility_modeling` — Trust & Credibility Modeling | cogsec-01-narrative-and-trust | applied | medium-high | Three-component trust ratings; directional trust-transfer map; exploitation-vector audit. |
| `cognitive_security.information_provenance_tracing` — Information Provenance Tracing | cogsec-01-narrative-and-trust | applied | high (artifact chain) / medium (claim chain) | Traced site -> commit -> README -> Lean -> CI -> PDF -> cited paper; built a mutation log for README claim language. |
| `cognitive_security.deepfake_synthetic_media_triage` — Deepfake & Synthetic Media Triage | cogsec-01-narrative-and-trust | limited - no photorealistic media | high (checks run) | Document/PDF provenance triage: producer, fonts, active content, images, author field, timestamps, C2PA. |
| `cognitive_security.astroturfing_detection` — Astroturfing Detection | cogsec-02-techniques-and-resilience | applied | high (no astroturfing) / medium (no third-party amplification anywhere) | no social-media substrate: one account, no follower graph |
| `cognitive_security.emotional_manipulation_analysis` — Emotional Manipulation Analysis | cogsec-02-techniques-and-resilience | applied | high | result is a near-empty lever map, which is the finding |
| `cognitive_security.framing_and_priming_analysis` — Framing & Priming Analysis | cogsec-02-techniques-and-resilience | applied | high (frame identification) / medium (interpretive effect strength) | most productive method for this target |
| `cognitive_security.logical_fallacy_detection` — Logical Fallacy Detection | cogsec-02-techniques-and-resilience | applied | high | short, mostly clean argument surface with two real defects |
| `cognitive_security.propaganda_technique_classification` — Propaganda Technique Classification | cogsec-02-techniques-and-resilience | applied | medium-high (identification) / low (any intent reading) | IPA seven + extended 18; classification near-zero is the finding |
| `cognitive_security.attack_surface_of_belief_mapping` — Belief Attack-Surface Mapping | cogsec-02-techniques-and-resilience | applied | medium | defensive map, not a targeting document |
| `cognitive_security.counter_messaging_strategy` — Counter-Messaging Strategy | cogsec-02-techniques-and-resilience | limited | medium-high (framework choice) / low (future spread claims) | no false narrative circulating; output is prebunk/reader guidance, not debunking |
| `cognitive_security.media_literacy_assessment` — Media Literacy Assessment | cogsec-02-techniques-and-resilience | applied | medium-high (affordance ratings) / low (actual reader behaviour) | applied to the artifact's affordances for readers, not to a measured population |
| `cognitive_security.cognitive_attack_kill_chain` — Cognitive Attack Kill Chain | cogsec-02-techniques-and-resilience | limited | medium | no observed or prospective campaign; stage map records unknown rather than completed where evidence is absent |
| `cognitive_security.audience_vulnerability_segmentation` — Audience Vulnerability Segmentation | cogsec-02-techniques-and-resilience | applied | medium | model only; no audience data; segments defined by processing style and information environment, not demographics |
| `cognitive_security.information_laundering_tracing` — Information Laundering Tracing | cogsec-02-techniques-and-resilience | applied | high (chain and withdrawal facts) / medium (no-laundering verdict) | negative primary result plus one genuine provenance chain in the release layer |
| `cognitive_security.resilience_metrics_design` — Resilience Metrics Design | cogsec-02-techniques-and-resilience | applied | high (baselines) / medium (thresholds, single-corpus baseline) | constructive payload; 13 indicators with measured baselines |

## Critical Review — 12 methods

| method | report(s) | applicability | confidence | application note |
|---|---|---|---|---|
| `critical_review.project_critical_review` — Project Critical Review | critical-review | applied | high | Go/no-go on a research program with headline claims |
| `critical_review.research_design_critique` — Research Design Critique | critical-review | applied | high | The program is a design: generation, statement, formalization, release |
| `critical_review.claim_evidence_audit` — Claim-Evidence Audit | critical-review | applied | high | Explicit load-bearing claims on site and README |
| `critical_review.reproducibility_assessment` — Reproducibility Assessment | critical-review | applied_partial_execution | high for inventory; medium for build claim | Pinned commit, toolchain, manifests, CI, PDFs; no local build |
| `critical_review.code_security_review` — Code Security Review | critical-review | applied | high for headers/workflow; medium for exploitability | Site JS, Lean corpus, GitHub workflow |
| `critical_review.statistical_validity_review` — Statistical Validity Review | critical-review | limited | high for counts; medium for selection-bias inference | No empirical statistical inference; only descriptive counts and probabilistic existence results |
| `critical_review.assumption_surfacing_review` — Assumption Surfacing Review | critical-review | applied | high | Nine load-bearing premises surfaced |
| `critical_review.logical_coherence_review` — Logical Coherence Review | critical-review | applied | high | Site claims vs artifacts; release accounting |
| `critical_review.citation_integrity_review` — Citation Integrity Review | critical-review | applied_sampled | high for sample and hedge metric; medium for accuracy | 362 URLs, 170 arXiv IDs, 70 'cited, not read' |
| `critical_review.threat_model_review` — Threat Model Review | critical-review | applied_model_absent | high for gaps; medium for impersonation severity | No published threat model; expected set derived independently |
| `critical_review.ethics_and_harms_review` — Ethics & Harms Review | critical-review | applied | high for absences; medium for likelihood/severity | 169 named individuals, no license, contact PII |
| `critical_review.red_team_review` — Red-Team Review | critical-review | applied | high for top chains; medium for reputational chain | Attack this audit's own conclusions |

## OSINT Integrity — 10 methods

| method | report(s) | applicability | confidence | application note |
|---|---|---|---|---|
| `osint_integrity.claim_provenance_verification` — Claim Provenance Verification | osint-integrity | applied | high for structure; medium for novelty/independence |  |
| `osint_integrity.source_vetting` — Source Vetting | osint-integrity | applied | medium |  |
| `osint_integrity.chain_of_custody_documentation` — Chain-of-Custody Documentation | osint-integrity | applied | high |  |
| `osint_integrity.geolocation_verification` — Geolocation Verification | osint-integrity | not applicable | high | no physical-event claims, place imagery, maps, or addresses |
| `osint_integrity.image_and_media_forensics_triage` — Image & Media Forensics Triage | osint-integrity | limited | high | no photographic/video media; PDFs, generated preview cards, one SVG |
| `osint_integrity.cross_source_corroboration` — Cross-Source Corroboration | osint-integrity | applied | high internal; low independent |  |
| `osint_integrity.metadata_integrity_check` — Metadata Integrity Check | osint-integrity | applied | high |  |
| `osint_integrity.collection_plan_design` — Collection Plan Design | osint-integrity | applied | high |  |
| `osint_integrity.sock_puppet_detection` — Sock-Puppet Detection | osint-integrity | limited | medium | no social posting history; GitHub/site only; 169 names are cited authors not accounts |
| `osint_integrity.dataset_provenance_audit` — Dataset Provenance Audit | osint-integrity | applied | medium |  |

## Counterintelligence — 8 methods

| method | report(s) | applicability | confidence | application note |
|---|---|---|---|---|
| `counterintelligence.denial_and_deception_detection` — Denial & Deception Detection | counterintelligence | applied | medium-high | All four scenarios rate LOW as deliberate deception; D-2 rates MEDIUM as misleading presentation. The discriminator is costly self-disclosure by the target. |
| `counterintelligence.indicators_of_deception_analysis` — Indicators of Deception Analysis | counterintelligence | applied | medium | Motive for presentation manipulation present; motive for evidence manipulation absent. Composite deception likelihood LOW; misleading presentation MODERATE. |
| `counterintelligence.adversary_tradecraft_profiling` — Adversary Tradecraft Profiling | counterintelligence | limited | low |  |
| `counterintelligence.honeypot_and_canary_design` — Honeypot & Canary Design | counterintelligence | limited | n/a |  |
| `counterintelligence.analytic_process_hardening` — Analytic Process Hardening | counterintelligence | applied | medium-high | The pre-registered test of the supplied anomaly frame caused two of five supplied anomalies (21 Dec withdrawal; cancelled group) to lose their sinister reading. The control worked  |
| `counterintelligence.insider_threat_indicator_review` — Insider Threat Indicator Review | counterintelligence | limited | low |  |
| `counterintelligence.elicitation_attempt_recognition` — Elicitation Attempt Recognition | counterintelligence | applied | medium |  |
| `counterintelligence.disinformation_attribution` — Disinformation Attribution | counterintelligence | not_applicable | n/a | Attribution is not merely low-confidence; it is unsupported. Reporting any actor would be fabrication. |

## Information Environment — 7 methods

| method | report(s) | applicability | confidence | application note |
|---|---|---|---|---|
| `information_environment.narrative_ecosystem_mapping` — Narrative Ecosystem Mapping | information-environment | applied (limited corpus: owned channels + search returns; no community discussion to sample) | medium |  |
| `information_environment.coordinated_inauthentic_behavior_detection` — Coordinated Inauthentic Behavior Detection | information-environment | limited (no multi-account dataset; only GitHub actor population of 1) | medium-high for no-CIB; low for surrounding social space |  |
| `information_environment.information_flow_network_analysis` — Information Flow Network Analysis | information-environment | applied to two artifact graphs and one timeline; not applicable to audience diffusion (no propagation data) | high for computed metrics; medium for reader-flow interpretation |  |
| `information_environment.platform_affordance_risk_assessment` — Platform Affordance Risk Assessment | information-environment | applied; threat profile = brand impersonation, public-repo abuse, operator silent revision | medium (pathway-based, no incident precedent) |  |
| `information_environment.bot_and_automation_detection` — Bot & Automation Detection | information-environment | applied at artifact level (one GitHub account; no site accounts) | high for no inauthentic automation; medium for human/agent split |  |
| `information_environment.trend_and_emergence_monitoring` — Trend & Emergence Monitoring | information-environment | applied as baseline cycle 0 (no prior baseline) | medium |  |
| `information_environment.narrative_competition_analysis` — Narrative Competition Analysis | information-environment | applied (thin external corpus; no target-directed commentary found) | medium |  |

## Research Methods — 5 methods

| method | report(s) | applicability | confidence | application note |
|---|---|---|---|---|
| `research_methods.structured_literature_synthesis` — Structured Literature Synthesis | research-methods | applied | high_counts_moderate_interpretation |  |
| `research_methods.evidence_grading` — Evidence Grading | research-methods | applied | high_artifacts_moderate_claim_support |  |
| `research_methods.calibrated_estimation` — Calibrated Estimation | research-methods | applied | low_to_moderate_calibration_unverified |  |
| `research_methods.analytic_confidence_assessment` — Analytic Confidence Assessment | research-methods | applied | high_artifacts_low_intent |  |
| `research_methods.structured_reporting_and_bluf` — Structured Reporting & BLUF | research-methods | applied | high_structure_body_inherits_source_grades |  |

## Coverage validation

- Methods in inventory: 100
- Methods with at least one application record: 100
- Missing: none
- Machine-readable record: `data/method_coverage.json`
