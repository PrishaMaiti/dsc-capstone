# Weekly Plan: Data Center Water Burden

**Team:** Prisha Maiti, Su Love Wai

**Question:** For a fixed-budget federal water-reuse grant program, when is it worth more to improve predictions of county data center water burden (for example through mandatory water-use reporting) than to fund more counties?

**Outcome:** projected new data center cooling water consumption ÷ 2015 freshwater withdrawals, by county.

**Ownership:** Prisha leads the pipeline, models and simulation. Su leads water data, EDA, welfare definitions and figures. Each reviews the other's work.

## Schedule at a glance

| Week | Team goal | Prisha | Su | Deliverable |
|---|---|---|---|---|
| 1 | Validate the outcome | Campus-to-county join | Denominator audit | Mentor-approved outcome |
| 2 | Build the county table | Data center columns, pipeline | Water features | County table, data dictionary |
| 3 | Understand and predict burden | Baseline models | EDA, welfare definition | Out-of-fold predictions, maps |
| 4 | Simulate the grant program | Allocation code | Welfare and cost assumptions | First welfare curve |
| 5 | Produce the main result | Welfare surface | Relative value of prediction | Main figures |
| 6 | Test the result | Robustness checks | One extension | Final list of results |
| 7 | Draft the report | Methods, results, reproducibility | Intro, discussion, poster figures | Draft sent to mentor |

## What changed from the first draft

| First draft | Now | Reason |
|---|---|---|
| Find and request data | Validate the four datasets we have | They are already downloaded and loading in `analysis.ipynb` |
| Choose Option A (utility capacity) or B (stress-weighted) | Burden is relative to county withdrawals. B becomes a robustness check | We have no utility capacity data |
| datacentermap.com or S&P | IM3 atlas (existing) and IM3 siting model (projected) | Data in hand |
| AWARE-US and separate climate data | WRI Aqueduct 4.0 | Covers stress, variability, drought and future scenarios |
| Estimate water demand from electricity | Sum the siting model's water column | Already estimated per campus |
| Electricity as a feature | Dropped unless we add an outside source | IT power is 36 MW for every campus and comes from the outcome's source |
| Compare with and without planned sites | Compare siting scenarios | The outcome now consists only of projected sites |
| Add noise to vary prediction quality | Vary the share of counties that report, with noise as a check | Matches the policy in our question |
| Write welfare code | Reuse the Q1 `rvp` setup | It already handles surfaces and budget frontiers |

## What the data shows so far

These come from a preliminary join to 2015 Census county boundaries (lower 48 and DC), assigning each campus to the county with the largest overlap. Reproduce them in Week 1.

- **The outcome is mostly zeros.** The 328 campuses fall in 70 of 3,108 counties, and only 68 have nonzero water use.
- **It is very concentrated.** The top 10 counties hold about 85% of summed burden, and the top five are all in Virginia. With perfect predictions, funding more than 68 counties adds nothing.
- **The largest value may be an artifact.** Harrisonburg, VA has a burden of 1.06, or 30% of the national sum. USGS records zero public-supply withdrawals there, so its water is probably withdrawn in another county.
- **The numerator is close to a campus count.** 308 of the 328 campuses have the same value (34.8 million gallons per year).
- **The target is simulated.** We would be predicting a siting model's output, not observed water use, and the report must say so.
- **Our motivating example is absent.** Boone County, IN (Lebanon) has no projected campus in this scenario.

---

## Week 1: Validate the question and the data

**Goal:** An outcome that we and our mentor trust before we build on it.

*Already done: repo created, four datasets loaded, burden formula drafted.*

### Prisha: make the numerator reproducible
- [ ] Add `requirements.txt` and README setup steps, including where to get each data file.
- [ ] Add 2015 Census county boundaries, the same year as the USGS data.
- [ ] Join campuses to counties with a written rule for the 9 that cross county lines.
- [ ] Check which other growth and market-gravity scenarios IM3 publishes, and record the projection year.

### Su: make the denominator trustworthy
- [ ] Get the repo and data running locally.
- [ ] Audit zero and very small withdrawals (6 counties in the lower 48 report zero).
- [ ] Investigate Harrisonburg and other Virginia independent cities, and propose a rule such as merging each with its surrounding county.
- [ ] Correct the notebook's descriptions:
  - `bwd_raw` is water depletion and `iav_raw` is interannual variability.
  - The denominator is `TO-WFrTo`. Section 4 says `TO-Wtotl`.
  - The siting file has one polygon per campus, not one per region.

### Together
- [ ] Decide on the geographic scope and the small-denominator rule.
- [ ] Decide how to describe a ratio of consumption (numerator) to withdrawals (denominator).
- [ ] Take the findings above to the mentor and confirm the outcome, or switch to stress-weighted demand.

**Done when:** both of us get the same burden table, and the mentor's decision is written in the README.

## Week 2: Build the county dataset

**Goal:** One clean table with one row per county, including counties with zero burden.

### Prisha: data center columns and pipeline
- [ ] Re-derive atlas counties from latitude and longitude (Connecticut uses post-2015 codes, and a few other rows disagree).
- [ ] Handle the 2 repeated atlas IDs, the 93 rows without square footage, and possible campus and building double counting.
- [ ] Aggregate existing facility count and square footage by county.
- [ ] Write a script that builds the table from the raw files, with checks on row count and total water.

### Su: water and climate features
- [ ] Area-weight Aqueduct watershed indicators to counties.
- [ ] Recode the `9999` values in `bws_raw` and `bwd_raw`. They are flags for extremely high stress, so must be neither averaged nor dropped.
- [ ] Build USGS features: population and each sector's share of withdrawals.
- [ ] Document and handle counties with missing features.

### Together
- [ ] Write the data dictionary, marking each column as feature, outcome or excluded.
- [ ] Exclude all siting-model columns from the features, since they leak the outcome.
- [ ] Write a short missing-data memo to become part of the methods section.

**Done when:** one command rebuilds the table on both laptops.

## Week 3: Exploratory analysis and baseline models

**Goal:** Know where the burden falls and have an honest first prediction.

### Prisha: baseline predictions
- [ ] Predict water demand, then divide by the known denominator. This avoids learning the denominator from sector columns that sum to it.
- [ ] Set a naive benchmark that ranks by existing facility count ÷ withdrawals.
- [ ] Train a regularized linear or two-part model, then gradient boosting.
- [ ] Use repeated spatially grouped cross-validation and save out-of-fold predictions for every county.
- [ ] Score with recall at k and share of burden captured. R² means little with this many zeros.

### Su: EDA and welfare definition
- [ ] Map burden, projected demand and water stress.
- [ ] Plot how concentrated burden is, with and without the extreme counties.
- [ ] Write short case notes on the top 10 counties, and on Boone County as a possible blind spot.
- [ ] Draft the welfare measures and their link to Fischer-Abaigar et al.: share of burden covered and worst-off counties reached.

### Together
- [ ] Check for leakage and confirm that the top predictions are plausible.
- [ ] Agree on the welfare definition before Week 4.

**Done when:** we know whether each model beats the naive benchmark.

## Week 4: Allocation simulation

**Goal:** Simulate a grant program that funds the top k counties.

### Prisha: allocation code
- [ ] Put predictions in the `rvp` format (`ground_truth`, `predictions`).
- [ ] Rank from highest burden down. Q1 ranked lowest first.
- [ ] Implement reporting: a reporting county's true value replaces its prediction. Q1's labeling dimension gave unlabeled rows the population mean, so it needs adapting.
- [ ] Compare against random and perfect-information allocations.

### Su: welfare and costs
- [ ] Implement the agreed welfare measures.
- [ ] Source a range for the cost of a water-reuse grant per county.
- [ ] Source a range for the cost of water-use reporting per county.
- [ ] State what a grant is assumed to do, such as offset a share of burden or a fixed number of gallons.

### Together
- [ ] Rerun one Q1 welfare curve to verify the setup, then produce the same curve on county data.
- [ ] Choose the status quo budget and reporting share.

**Done when:** welfare rises with k and never exceeds the perfect-information curve.

## Week 5: Welfare surface

**Goal:** The main result, welfare across prediction quality and budget.

### Prisha: compute the surface
- [ ] Vary reporting from 0% to 100% of counties and k from 1 to all counties, with a dense grid below 100.
- [ ] Average over repeated reporting draws and show uncertainty.
- [ ] Repeat with added noise as a second measure of prediction quality.

### Su: interpret the surface
- [ ] Compute welfare per dollar for reporting and for expansion, and their ratio.
- [ ] Find how many more funded counties equal a given gain in reporting.
- [ ] Plot budget frontiers across the cost ranges.
- [ ] Make the main figures.

### Together
- [ ] Write one page answering: when does better prediction beat broader coverage?

**Done when:** the main figure and its one-paragraph takeaway are ready for the mentor.

## Week 6: Robustness and extension

**Goal:** Know which conclusions hold, and add one extension.

### Prisha: robustness
- [ ] Change the outcome to stress-weighted demand. (Swapping water consumption for water demand is not a useful check, because one is always 0.8 times the other.)
- [ ] Drop the most extreme counties and vary the small-denominator rule.
- [ ] Swap the prediction model.
- [ ] Run another siting scenario, if Week 1 found one.

### Su: one extension
- [ ] Preferred: weight welfare by future water stress, using the `future_annual` layer already in the Aqueduct file.
- [ ] Alternative: compare the West with the rest of the US, noting the small number of nonzero counties in each group.
- [ ] Summarize all checks in one table showing whether the conclusion changes.

### Together
- [ ] Choose the results for the report and freeze the analysis.

**Done when:** every main claim is marked as robust or sensitive.

## Week 7: Draft report and visuals

**Goal:** A complete draft ready for feedback.

### Prisha: methods, results and reproducibility
- [ ] Write the methods and results sections.
- [ ] Move final code out of exploratory notebooks and document one command to reproduce the results.
- [ ] Review Su's sections.

### Su: framing and visuals
- [ ] Write the introduction, background, discussion and limitations (simulated target, 2015 baseline, where water is withdrawn vs. used).
- [ ] Polish the figures for the report and poster.
- [ ] Run the repo from a fresh clone and review Prisha's sections.

### Together
- [ ] Update claims from the pitch that no longer apply (utility capacity, AWARE-US, electricity).
- [ ] Send the draft to the mentor and plan revisions for the remaining weeks.

**Done when:** the mentor has the draft and the results reproduce from a fresh clone.

---

## If we only have six weeks

Combine Weeks 6 and 7. Keep the stress-weighted and extreme-county checks, drop the extension and the scenario comparison, and start methods and background writing in Week 4.
