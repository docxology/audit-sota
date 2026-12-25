# Adversarial review of the private issue drafts

Three independent reviewers re-probed every draft against the fresh clone at `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`, archived GitHub snapshots, and live site/badge. Corrections were applied and the duplicate ISSUE-043 was merged into ISSUE-024.

| reviewer | assigned | confirmed | corrected | hold | merge | refuted |
|---|---:|---:|---:|---:|---:|---:|
| catalogue (`review-catalogue.md`) | 19 | 8 | 9 | 1 | 1 | 0 |
| ops-site (`review-ops-site.md`) | 19 | 15 | 3 | 1 | 0 | 0 |
| verify (`review-verify.md`) | 20 | 19 | 1 | 0 | 0 | 0 |
| **total** | **58** | **42** | **13** | **2** | **1** | **0** |

Active issues after merge: **57** (major 8, medium 21, minor 28); submit-ready **51**, held **6**.

Key corrections applied: ISSUE-053 Statement.lean/record counts + reproduction; ISSUE-014 commit range; ISSUE-022 severity minor; ISSUE-046 Compare crossref count 2 visible/2 unrendered; ISSUE-010 coauthor pair list; ISSUE-011 narrowed to removed self-scoping phrases (7 entries); ISSUE-012 line reference; ISSUE-015 severity/fix; ISSUE-016 scope (27 Nov sentence removed in 99d5fe0); ISSUE-025 narrowed to binary-rota only; ISSUE-032 full 50-record list; ISSUE-033 pair-mortality evidence; ISSUE-036 stale pins also in lean READMEs; ISSUE-043 merged into ISSUE-024.

Held (submit_ready=false): see the `submit_ready` column in `issues/README.md`; these require maintainer input or remain contested.

Per-review details: `review-verify.md`, `review-catalogue.md`, `review-ops-site.md`; JSON mirrors alongside.
