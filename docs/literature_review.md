# Literature and engineering benchmark
Reviewed 2026-12-26. This is a design review, not a claim that the proposed components are implemented or validated. Scope of verification: repository root listings and selected source files; paper abstracts (and Deng section 3.2); engineering and Medium article introductions and selected sections. A simulation demonstrates behavior only under its specified assumptions, not production fraud performance.

| Source | Verified contribution | Fraud applicability | Proposed use | Limitation |
|---|---|---|---|---|
| Entejar/CausalABTesting [1] | Seeded user-level zero-inflated lognormal-like potential outcomes and assignment; its analysis file uses Welch-style SE with normal quantiles and pooled CUPED. | Illustrates synthetic user outcomes and adjustment. | Independent fraud-specific generator and evaluation. | Reference code, not scientific authority; README calls it Welch t but inspected code uses normal inference. No root LICENSE visible; no code copied. |
| Rupin-Gupta/ab-testing-causal-inference [2] | Selected validation driver enumerates null, effect, CUPED, peeking and diff-in-diff checks. | Suggests explicit checks across known truths. | Independent validation suite. | Not independently executed or peer reviewed; no root LICENSE visible; no code copied. |
| Deng et al. [3] | Pre-experiment covariates and control variates can reduce variance when correlated with outcome. | Pretreatment activity may predict loss. | Preregistered 60-day count CUPED with diagnostics. | Gain depends on correlation and coverage; reported Bing gains do not establish fraud gains. |
| Fabijan et al. [4] | SRM is a symptom of diverse data-quality issues, not a root-cause diagnosis. | Allocation or logging defects can invalidate a readout. | Check assignment counts and investigate before interpretation. | A passed SRM test does not prove integrity; threshold follows preregistration, not this paper. |
| Chernozhukov et al. [5] | Orthogonal scores and K-fold cross-fitting address nuisance prediction regularization and overfit bias. | Motivates careful nuisance evaluation. | Exploratory AIPW only, with documented assumptions and separate validation. | An AIPW formula alone is not full double/debiased ML. |
| Lin [6] | In randomized experiments, fully interacted regression adjustment has favorable asymptotic precision and robust SEs; transparency and specification search matter. | Baseline adjustment as comparator. | Separately label regression adjustment; preserve unadjusted ITT anchor. | Asymptotic argument is not a guarantee in rare-loss finite samples. |
| Morris, White and Crowther [7] | ADEMP structures aims, data-generating mechanisms, estimands, methods and performance measures for simulation studies. | Known synthetic truth supports bias, coverage and error-rate evaluation. | Report scenarios, failures, Monte Carlo uncertainty and seeds. | Simulation findings are conditional on the chosen generator. |
| Uber XP [8] | Describes launch, debugging, measurement, monitoring and holdouts. | Lifecycle and regression monitoring are useful benchmarks. | Local structured decision workflow. | Platform scale and production safeguards are not inherited by this project. |
| Uber Supercharging [9] | Describes data correctness, assignment abstractions, quality assurance and rollout pitfalls. | Faulty allocation or collection can compromise experiment results. | Tests for deterministic assignment, exposure and data quality. | Industry experience, not a proof of our implementation. |
| DoorDash [10] | Switchback buckets by geography and time to reduce interference; nested records and few independent units complicate analysis. | Marketplace dependence is a design warning. | Document independence assumption; retain customer RCT as core. | Region-time switchbacks are not customer-level randomization. |
| Netflix [11] | Individual randomization may be infeasible or interference violate SUTVA; billboard example compares cities and historical changes. | Relevant if treatment spills over or cannot be individually assigned. | Context and sensitivity discussion, not core estimator. | Groups can be imbalanced and less precise; not equivalent to an individual RCT. |
| ChengChing Lin [12] | Educational explanation of partialling X and Y on Z in FWL. | Helps connect adjustment to regression. | Supplementary explanation only. | Not a primary statistical authority; not a justification for equating all adjusted estimators. |
| Bansal [13] | Educational ride-hailing example describes spillovers into control and synthetic-control motivation. | Context for interference. | Supplementary reading only. | Synthetic control does not automatically solve interference or confounding. |
| Lu [14] | Describes an ad-targeting example where random assignment is not available and propensity matching is considered. | Context for observational alternatives. | Supplementary reading only. | Matching depends on measured confounders and overlap; not a substitute for randomized ITT. |

## Synthesis
Customer-level random assignment and intention-to-treat align the simulated contrast with the frozen customer-level estimand. Potential outcomes make synthetic truth explicit; assumptions of no interference, eligibility before assignment and complete follow-up must be tested or stated. Fraud loss can have many zeroes and a heavy positive tail, so mean-based inference may be unstable at limited sample sizes. A preperiod variable may improve precision without conditioning on post-treatment behavior. The actual gain and type-I error must be measured under null and alternative scenarios, not assumed.
Automation improves trust only if assignment, maturity, SRM, guardrails, sequential boundaries and failures are auditable. A/A and power simulations should report Monte Carlo error, convergence and failed runs; a passing check does not prove real-world validity. Marketplace interference, synthetic control and observational methods are contextual rather than central to this customer RCT. The planned independent contribution is a fraud-specific generator with known truth, an estimator validation study and a reproducible decision workflow; it is not borrowed code or artwork.

## References


[1] **Entejar/CausalABTesting**   https://github.com/Entejar/CausalABTesting

[2] **Rupin-Gupta/ab-testing-causal-inference**   https://github.com/Rupin-Gupta/ab-testing-causal-inference

[3] **Deng, Xu, Kohavi, and Walker (2013).** Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data.   https://doi.org/10.1145/2433396.2433413

[4] **Fabijan et al. (2019).** Diagnosing Sample Ratio Mismatch in Online Controlled Experiments: A Taxonomy and Rules of Thumb for Practitioners.   https://www.microsoft.com/en-us/research/publication/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonomy-and-rules-of-thumb-for-practitioners/

[5] **Chernozhukov et al.** Double/Debiased Machine Learning for Treatment and Causal Parameters.   https://arxiv.org/abs/1608.00060

[6] Winston Lin (2013). Agnostic notes on regression adjustments to experimental data. https://doi.org/10.1214/12-AOAS583

[7] Morris, White and Crowther (2019). Using simulation studies to evaluate statistical methods. https://doi.org/10.1002/sim.8086

[8] **Uber Engineering.** Under the Hood of Uber's Experimentation Platform.   https://www.uber.com/us/en/blog/xp/

[9] **Uber Engineering.** Supercharging A/B Testing at Uber.   https://www.uber.com/us/en/blog/supercharging-a-b-testing-at-uber/

[10] **DoorDash Engineering.** Experiment Rigor for Switchback Experiment Analysis.   https://careersatdoordash.com/blog/experiment-rigor-for-switchback-experiment-analysis/

[11] **Netflix Technology Blog.** Quasi Experimentation at Netflix.   https://netflixtechblog.com/quasi-experimentation-at-netflix-566b57d2e362

[12] **ChengChing Lin.** Partial Out Everything: From FWL Theory to CUPED, Control Variates, and Double ML.   https://medium.com/@ar851060/partial-out-everything-from-fwl-theory-to-cuped-control-variates-and-double-ml-2c4d18b55433

[13] **Suraj Bansal.** Understanding Synthetic Control and Causal Inference in A/B Testing.   https://medium.com/@suraj_bansal/understanding-synthetic-control-and-causal-inference-in-a-b-testing-e10e67d570a0

[14] **Harry Lu.** How to Use Causal Inference When A/B Testing Is Not Available.   https://medium.com/data-science/how-to-use-causal-inference-when-a-b-testing-is-not-possible-c87c1252724a
