---
kanban-plugin: board
tags: [kuinn, v2, kanban]
---

# Kuinn V2 · Lakshya's board

Generated from the Hermes kanban board `kuinn-v2` by `kanban-mirror`. Hermes owns the state, so edits made in this file are overwritten. Cards are sorted by due date. Move work in Hermes: `/kanban` in the desktop app, or `hermes kanban --board kuinn-v2 complete <id>`.

Plan source: KUINN V2 Week 1 Google Doc, v1.1. Rules and numbers: [[v2-week1-lakshya-brief]].

## Not started

- [ ] **Day 1 reading: V1 pipeline code I have to wrap** · due Mon 7 Dec · `t_f386e142` · unassigned
    - Source: KUINN V2 Week 1 Plan, v1.1 (founder review 5 Dec). Snapshot 7 Dec 2026. Module M1, Mon 7 Dec. Risk the doc names: almost all V1 knowledge sits with Yash, so read it early.
    - Read on the pipeline side: checks/copy.py, checks/claims.py, nodes/claim_model.py, nodes/scope.py, nodes/quality.py, llm/client.py, prompts/registry.py, plus evals/ and calibration/. Read their tests too.
    - Why: M2-03 and M2-04 wrap these files. T02 comes from copy.py main keyword in title, T07 from LENGTH_TARGETS, T08 from stuffing issues, T06 and S07 from claims.py and voice issues, S05 from description issues, S06 from keyword density, A02 from template requirement_levels(), A04 from fact_backed keep_attribute, A06 from the category gate and PTD product type, A07 from the family rules in ADR-0007.
    - Done when: I can say what each check reuses from V1 and what V1 threshold it imports, without opening the file again.

- [ ] **M1-07 Benchmark and test plan** · due Wed 9 Dec · `t_4ed75a63` · unassigned
    - Unblocks: M2-03 Title and description code checks, M4-05 Golden sets, 40 labelled listings and the eval gate in CI
    - Source: KUINN V2 Week 1 Plan, v1.1 (founder review 5 Dec). Snapshot 7 Dec 2026. Section 6 M1-07, plus 8.6 and 9. Module M1 Foundation. 3 days: 2 planning, 1 build. Due Wed 9 Dec, end of day. Gate item. Depends on: nothing. Ashish reviews the outputs. Krishna and Lakshya sign off on the contract separately.
    - Do today: send the benchmark request for 100 to 150 real listings with operator labels. Week 1 itself runs on our own 40. Write the labelling rubric: dimension scores, top 3 fixes, and a "no change needed" verdict. Write the test outline, including the founder's 8 cases: clean listing, one defect, multiple defects, duplicate defect, missing data, category mismatch, critical issue, stale data. Write the check definition seed content from section 2.5 and hand it to Ashish for M1-04, so the check registry seeds with the real weights. Write the benchmark slice plan: how many labelled listings per category and per marketplace. Create the G-health-dev skeleton: 20 listings across all 7 categories including bottomwear. Then start the T and S code check wrappers. 1 day here, the remaining 0.5 day is M2-03.
    - Done when: request sent on Day 1, rubric, tests outline and seed content reviewed by Ashish, and evals/sets/G-health-dev.jsonl skeleton merged.
    - Watch out: founder approval A1 covers the weights and the hard gate reading, and it is needed by Wed 9 Dec because this task seeds them. If approval lands late, seed the proposal and change one row in the registry later.

- [ ] **M2-03 Title and description code checks** · due Mon 14 Dec · `t_916ce186` · unassigned
    - Blocked by: M1-07 Benchmark and test plan
    - Source: KUINN V2 Week 1 Plan, v1.1 (founder review 5 Dec). Snapshot 7 Dec 2026. Section 6 M2-03. Module M2 Engine core and checks, Thu 10 to Mon 14 Dec. 0.5 day, the rest of the 1.5 started in M1-07. Depends on: M2-01 engine core, Ashish.
    - Wrap the V1 checks so each returns a 0 to 100 score plus evidence: T02 code part, T06, T07 code part, T08 code part, S05 code part, S06, S07. Import V1 thresholds, never copy the numbers. T03 and S02 return no_data until M3-03 ships the category packs. T07 scores soft length targets only and links to C03 for hard rule breaks. T06 owns title claims, S07 owns description claims. Do not penalise the same finding twice.
    - Done when: every check has pass, warn, fail and no_data tests, scores are identical over 3 runs on G-health-dev, and the V1 G-gen and G-claims gates are still green.

- [ ] **M2-04 Attribute checks A02, A04, A06, A07 and the code half of A05** · due Mon 14 Dec · `t_04d5d24e` · unassigned
    - Source: KUINN V2 Week 1 Plan, v1.1 (founder review 5 Dec). Snapshot 7 Dec 2026. Section 6 M2-04. Module M2, Thu 10 to Mon 14 Dec. 1.5 days. Depends on: M2-01 engine core, Ashish.
    - Build A02 recommended attributes filled, A04 values match the verified facts, A06 right category and product type, A07 variant family, and the code half of A05. A01, A03 and A08 are not mine. They arrive already mapped from backend results. Sources: template requirement_levels(), fact_backed keep_attribute, the category gate and PTD product type, the family rules in ADR-0007. A05 code part covers cross field contradictions between title, description and attributes. A05 owns the penalty for contradictions, so other checks show it as evidence for free.
    - Done when: dimension A scores on G-health-dev with evidence on every check.

- [ ] **M2-07 Category pack structure and the generator script** · due Mon 14 Dec · `t_4eccc46f` · unassigned
    - Unblocks: M3-03 Category packs for the 7 current categories
    - Source: KUINN V2 Week 1 Plan, v1.1 (founder review 5 Dec). Snapshot 7 Dec 2026. Section 6 M2-07 and section 2.12. Module M2, 1 day. No dependencies. Feeds M3-03 and Krishna's keyword clusters. Depends on: nothing.
    - Build the one category pack structure every category uses: identity, mandatory attributes, recommended attributes, valid values, keyword clusters, relevance and benefits, marketplace mappings. Versioned, released packs never change. Write the script that fills the attribute parts from V1 templates and PTDs instead of typing them by hand. One source, no drift. Files live in mkos_pipeline/health/knowledge/ as versioned YAML or JSON.
    - Done when: the pack structure is merged and 3 categories are drafted.

- [ ] **M3-02 K code checks K01, K02, K05, K06** · due Wed 16 Dec · `t_8140940d` · unassigned
    - Source: KUINN V2 Week 1 Plan, v1.1 (founder review 5 Dec). Snapshot 7 Dec 2026. Section 6 M3-02. Module M3 Understanding and bulk, Tue 15 to Wed 16 Dec. 1 day of mine, 0.5 day is Krishna's judge work. Depends on: M3-01 keyword clusters from Krishna.
    - Mine: K01 main cluster covered in title and bullets, weight 30. K02 secondary clusters for material, fit and style, weight 20. K05 no stuffing, weight 10. K06 backend search terms, weight 10 and Amazon only. Krishna has K03 and the judge half of K04. K06 is switched on by applicability in the check registry, never by an if on the marketplace name. A CI test fails if a marketplace name appears in the engine package. Copy is "content relevance", never "visibility". No invented search volumes anywhere.
    - Done when: dimension K scores on G-health-dev, and Flipkart returns not_applicable for K06.

- [ ] **M3-03 Category packs for the 7 current categories** · due Wed 16 Dec · `t_08eec4a0` · unassigned
    - Blocked by: M2-07 Category pack structure and the generator script
    - Source: KUINN V2 Week 1 Plan, v1.1 (founder review 5 Dec). Snapshot 7 Dec 2026. Section 6 M3-03 and section 2.12. Module M3, 1 day. Depends on: M2-07 pack structure.
    - Attribute parts are generated from V1 templates and PTDs. The relevance matrix, benefit map and keyword seeds are by hand: which attributes matter in the title and description, and the fact to permitted wording to permitted benefit chain. Amazon and Flipkart mappings for each category. Versioned, and a released pack never changes. Removing an attribute or a value needs a note on which listings it affects. Every report records the pack version it used, so an old score can always be explained. A new version applies from the next scan and never rewrites history.
    - Done when: T03 and S02 switch from no_data to real scores, the claim checker blocks benefits that are not on the map, and every report records its pack version.
    - Watch out: founder approval A3 covers the category support levels, needed by Tue 15 Dec.

- [ ] **M4-05 Golden sets, 40 labelled listings and the eval gate in CI** · due Fri 18 Dec · `t_71c549de` · unassigned
    - Blocked by: M1-07 Benchmark and test plan
    - Unblocks: M5-04 Acceptance run and the seller journey
    - Source: KUINN V2 Week 1 Plan, v1.1 (founder review 5 Dec). Snapshot 7 Dec 2026. Section 6 M4-05. Module M4, Thu 17 to Fri 18 Dec. 2 days. Depends on: M1-07.
    - Expected reports for G-health-dev. The founder's 8 cases as fixtures. Label 40 prod Kuinn listings for G-health, and Ashish reviews 10 of them. The G-keywords labels, which are what Krishna's M3-01 is measured against at 85 percent. Put the engine eval gate in pipeline CI and report results per category and per marketplace.
    - Done when: G-health-dev.jsonl, G-health.jsonl with 40 rows and G-keywords.jsonl are merged, the eval gate runs in CI, and the eval report shows every category and marketplace slice.
    - Watch out: any slice with fewer than 5 labelled listings cannot be reported as meaningful, only noted. A slice below 75 percent check accuracy is listed as a miss with its reason.

- [ ] **M5-04 Acceptance run and the seller journey** · due Tue 22 Dec · `t_75b9a824` · unassigned
    - Blocked by: M4-05 Golden sets, 40 labelled listings and the eval gate in CI
    - Source: KUINN V2 Week 1 Plan, v1.1 (founder review 5 Dec). Snapshot 7 Dec 2026. Section 6 M5-04 and section 9. Module M5, Mon 21 to Tue 22 Dec. 2 days. Depends on: M4-05. Ashish runs the seller journey with me.
    - Measure against the section 9 targets: check accuracy 85 percent or more, false positives 10 percent or less, false negatives 15 percent or less, fixes resolve the issue 80 percent or more, new Medium or worse issue 5 percent or less, good listings left alone 80 percent or more, zero unsupported claims or invented attributes in fixes, cost per text only scan under 0.001 USD. Run the founder's 8 cases, plus the "not fooled by stuffing, length or extra attributes" cases. Regression report. Results per category and per marketplace. Confidence calibration: High confidence should agree with the labels more often than Medium, and Medium more than Low. Seller journey in the UI on the test tenant, with a failure case and the limitations: upload, server drafting, drafts with scores, health report, Fix with Kuinn, approve, publish, verified.
    - Done when: the report in docs/v2 lists met targets and misses with their reasons.
    - Watch out: the frontend screens FE-W1-02 to FE-W1-06 are Ashish's track and sit outside the module gates, but they must be on the test stack by Mon 21 Dec or this run has nothing to walk through.

## In progress

## Review

## Blocked

## Scheduled

## Standing

- [ ] **Every module: review Krishna's PRs** · `t_50ccdf1c` · unassigned
    - Source: KUINN V2 Week 1 Plan, v1.1 (founder review 5 Dec). Snapshot 7 Dec 2026. Section 3 and 8.3. Pair review, standing duty every module.
    - I am Krishna's pair reviewer. Review order is the pair reviewer first, then Ashish, and only Ashish merges. SLA: PRs opened before 15:00 get reviewed the same day, later ones by 11:00 the next day. At most 2 review rounds, and a third means pairing on a call. What to check: matches the contract and the section 2.4 rules, no copied thresholds, no I/O in the engine, tenant scoping, tests actually cover the "Done when", evidence and provenance present. Model call PRs also need the prompt version, temperature 0, the schema check, the agent_runs row and the cost per call. M2-06 lands clusters for 5 G-health-dev products and needs my review.
    - Done when: every Krishna PR in the module has my verdict before it reaches Ashish.

- [ ] **Every module: QA pass at the gate** · `t_b1ff5812` · unassigned
    - Source: KUINN V2 Week 1 Plan, v1.1 (founder review 5 Dec). Snapshot 7 Dec 2026. Section 8.4 and 8.6. Standing duty at every gate.
    - Gate days: Wed 9 Dec for M1, Mon 14 for M2, Wed 16 for M3, Fri 18 for M4, Tue 22 for M5. On the gate day there are no new PRs for the module. Ashish runs the gate checklist on the test stack, then I run the QA pass: the module's acceptance cases plus the regression suite. A failed item becomes the first task of the next morning with an owner. A red gate does not get skipped.
    - Done when: QA pass recorded for the module, with every failure named and owned.

- [ ] **Daily: end of day update and blockers within 2 hours** · `t_8161ec4c` · unassigned
    - Source: KUINN V2 Week 1 Plan, v1.1 (founder review 5 Dec). Snapshot 7 Dec 2026. Section 8.5. Standing.
    - End of day update in the team thread: done, next, blocked, with PR links. Standup only if needed, 15 minutes: yesterday, today, blockers. Raise a blocker within 2 hours. Founder expectation. API access, missing data, an unclear rule, or workload all count.

## Done

%% kanban:settings
```
{"kanban-plugin":"board","list-collapse":[false,false,false,false,false,false,false]}
```
%%
