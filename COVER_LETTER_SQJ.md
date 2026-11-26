# Cover Letter for Software Quality Journal (Springer Nature)

**To:**  
Professor Rachel Harrison  
Editor-in-Chief, *Software Quality Journal*  
Springer Nature  

**From:**  
Ziad Emad Allam  
Business Information Systems, Higher Institute for Computers, Information and Management Technology, Tanta, Egypt  
Corresponding Author Email: `z.e.ziad@xed.aucegypt.edu`  
ORCID: 0009-0008-4323-791X  
Postal Address: El-Shemout Street, Benha, Qalyubia Governorate, Egypt (Postal Code: 13511)  

---

**Subject:** Submission of Original Research Article (via Springer Nature Transfer Desk)

Dear Professor Harrison,

I am pleased to submit our original empirical research article titled:

> **"Separating Test Synthesis from Implementation Inspection: An Empirical Factorial Study of Oracle Validity, Code Exposure, and Test Harness Scoping in LLM Testing"**

for consideration for publication in the *Software Quality Journal*. This manuscript is submitted following a recommendation and transfer facilitated by the Springer Nature Transfer Desk.

### Relevance to Software Quality Journal
Our study directly aligns with the core aims and scope of the *Software Quality Journal*, specifically in the areas of automated software quality assurance, test oracle integrity, and benchmark validation methodologies for artificial intelligence-driven testing tools. 

Recent literature in automated test generation using Large Language Models (LLMs) has reported conflicting evidence regarding "code-first degradation"—the apparent collapse of defect detection efficacy when generators are exposed to source implementations. In this work, we conduct a protocol-frozen 2 x 2 factorial experiment (N = 900 evaluations across 15 algorithmic tasks, 225 trials per arm under an unconstrained 2048-token budget) evaluating modern open-weight models (`openai/gpt-oss-120b` and `qwen/qwen3.8-27b`).

### Core Contribution to Software Quality Assurance
Crucially, our investigation audits the test execution harness itself. We uncover that the apparent code-first penalty in naive benchmarking setups is a synthetic artifact caused by top-level function redefinition shadowing (accounting for 87% of reference execution failures in our primary baseline). When evaluated under an AST-scoped clean execution harness that enforces strict lexical isolation, the apparent penalty vanishes and reverses to a positive point estimate (+12.89 percentage points, 72.89% to 85.78%). We provide concrete architectural guidelines for designing robust, distortion-free execution harnesses for software quality benchmarks.

### Compliance and Formatting Disclosures
1. **Double-Anonymous Peer Review:** In strict compliance with the *Software Quality Journal*'s double-blind policy, the main manuscript has been completely anonymized (all author identities, affiliations, and institutional references removed). All author credentials, contact details, and institutional disclosures are provided exclusively in the separate Title Page.
2. **Originality:** This manuscript represents original work, has not been published previously, and is not currently under consideration for publication elsewhere.
3. **Data and Artifact Availability:** To support turnkey independent reproduction, all raw JSONLines records, CSV datasets, task manifests, and AST-scoping scripts are packaged in an accompanying replication bundle and will be archived with a persistent DOI upon acceptance.
4. **Funding and Competing Interests:** The author reports no funding and no competing financial or non-financial interests.

### Suggested Independent Reviewers (Software Testing & Quality)
- **Prof. Gordon Fraser**, University of Passau, Germany (`gordon.fraser@uni-passau.de`) — Expert in automated unit test generation and test oracle evaluation.
- **Prof. Shin Yoo**, Korea Advanced Institute of Science and Technology (KAIST), South Korea (`shin.yoo@kaist.ac.kr`) — Leading researcher in search-based software testing and LLM testing benchmarks.
- **Prof. René Just**, University of Washington, USA (`rjust@cs.washington.edu`) — Authority on defect detection, mutation testing, and benchmark infrastructure.

Thank you for your time, consideration, and stewardship of this manuscript.

Sincerely,  
**Ziad Emad Allam**  
Business Information Systems, Higher Institute for Computers, Information and Management Technology, Tanta, Egypt  
Corresponding Author: `z.e.ziad@xed.aucegypt.edu`
