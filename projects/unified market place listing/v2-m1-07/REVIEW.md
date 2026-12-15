# What to review

Everything below is on the branch `feat/v2-m2-checks`, stacked on Krishna's PR #30, in the worktree
`/home/laksh/work/mkos-m2`. Nothing is pushed. Read this file top to bottom and the review takes
about half an hour.

## The shape of the change

Three tasks landed, in this order, on top of the planner's documents:

1. **M2-07** the category pack structure, the loader, the generator, and seven packs.
2. **M2-03** seven title and description code checks.
3. **M2-04** five attribute code checks, plus the fixture converter that turns `facts` into
   `attributes`.

1430 tests pass and ruff is clean. Nothing in `mkos_schemas` changed and no fixture was edited.

## Review in this order

**1. The registry, `src/mkos_pipeline/health/registry.py`.** Ten lines. It merges the code parts
with Krishna's judges so T02, T08, S05 and A05 keep both halves instead of one overwriting the
other. Question: do you want the merge here, or should the two PRs stay separate until his lands?

**2. The packs, `src/mkos_pipeline/health/knowledge/`.** Start with `models.py`, then one pack,
`tshirts.py`, then the loader. Questions:
   - Are the title bands right? T-shirts are 9 to 29 words on Amazon and 8 to 14 on Flipkart, taken
     from the scan in `docs/v2/market-patterns/`. The other six categories are 8 to 29 and marked
     provisional.
   - Benefits are empty in every pack, and keyword clusters are seeded from the category name only.
     That is deliberate: both need a human, and inventing them would put guesses into a check.

**3. The claim logic, `health/checks/content_rules.py`.** This is the one file where a wrong reading
costs sellers points. It uses the V1 claim lexicon in `mkos_pipeline.checks.claims`, not a copy.
Questions:
   - It treats `listing.attributes` as the verified facts. That is decision D1, because the contract
     has no `facts` field. Is that the split you want, or does the contract need a facts field after
     all?
   - T06 and S07 hard-fail on any unbacked claim, because the seed makes them gates. That means the
     plan's "100 minus 40 per claim" formula never produces an intermediate score. Correct, or does
     the gate only fire on a restricted claim?

**4. The nine checks.** `checks/title.py`, `checks/description.py`, `checks/attribute_checks.py`.
Each function carries a docstring that says why the rule exists and what reading was chosen where
the plan was terse. The two readings worth your eye:
   - T07 falls off linearly to 50 at 20 percent outside the band, 0 at 40 percent.
   - S05 treats five or six paragraphs as "too many" (70), same as more than six.

**5. The tests.** `tests/test_category_packs.py` (57), `tests/test_health_code_checks.py` (50),
`tests/test_health_attribute_checks.py` (43). They carry the pass, warn, fail and no_data cases,
the deduction cases, and a three-run determinism check over all 20 dev listings. The claim to check
is the one about no double penalty: A05 owns a contradiction, T06 and S07 show it for free.

## Gaps this milestone does not close

- **A06 cannot gate the founder's category-mismatch case.** `ghd-006` and `f8-06` are a kurti dress
  listed as a kurta set, but no pack names "dress", so there is no grounded term to match and A06
  returns no_data. The fix is negative vocabulary in the packs, which is M3-03 work.
- **`ghd-020`'s floral-versus-solid pattern** lands as A04 (an invented value) rather than A05 (a
  contradiction). The claim logic routes a pattern the facts are silent on through
  `unstated_attributes`. Either the fixture note is wrong or the claim logic needs a pattern branch.
- **The packs key marketplaces positionally**, `_A, _B = ADAPTER_MARKETPLACES`, to satisfy the
  purity rule. A reordering of the enum would silently swap targets. A test pins the t-shirt order,
  but the design is fragile and wants a decision.
- **Scores on the dev set look flattering** because only the code checks exist: coverage is about 30
  percent, confidence reports low, and the overall verdict is `insufficient_data`. That is the
  engine behaving correctly, not a bug, but the Demo 1 screenshot will show it.

## Commands

```bash
cd /home/laksh/work/mkos-m2
uv run pytest                    # 1430 passed
uv run ruff check .              # clean
git log --oneline -4             # the three task commits
```

## Not in this branch

M1-04's registry load into the backend database, the security audit sign-off, Krishna's judges
(they are in PR #30, under this branch), the K checks and the 16-category work (both M3).
