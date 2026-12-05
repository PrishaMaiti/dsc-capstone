# Weekly Plan: Data Center Water Burden

**Team:** Prisha Maiti, Su Love Wai

**Question:** With a limited budget, is the federal government better off helping more of the counties predicted to face the most data center water strain, or improving its predictions of which counties those are?

**Outcome:** Data-center water burden: projected data center water use compared with each county's 2015 USGS baseline.

**Ownership:** Prisha leads the pipeline, models and simulation. Su leads water data, EDA, welfare definitions and figures. Each reviews the other's work.

## Schedule at a glance

| Week | Goal | Deliverable |
|---|---|---|
| 1 | Validate the question and the data | Mentor-approved outcome and PNNL review |
| 2 | Clean the data | County dataset |
| 3 | Explore burden and decide on prediction | Burden for every county and maps |
| 4 | Simulate the program | First welfare curve |
| 5 | Build the welfare surface | Main figures |
| 6 | Test the result | Final list of results |
| 7 | Draft the report | Draft sent to mentor |

---

## Week 1: Validate the question and the data

**Goal:** An outcome that we and our mentor trust before we build on it.

*Already done: repo created, four datasets loaded, burden formula drafted.*

### Prisha:
- [ ] Identify the "so what?" or why should the audience care about the problem
- [ ] Make sure each dataset included in the project folder has a unique role; nothing should be redundant
- [ ] Check the coverage, quality and limitations of the PNNL projections for our counties

### Su:
- [ ] Identify potential stakeholders who would find our analysis useful
- [ ] Review ethical considerations of data collection and analysis


### Together
- [ ] Validate that the custom formula for data-center water burden is a good way to measure county strain
- [ ] Decide whether the PNNL projections are enough to calculate burden directly, or where our own predictions would add something new

**Done when:** both of us get the same burden table, and the mentor's decisions on the outcome and on whether we need our own model are written in the README.

## Week 2: Clean the data

**Goal:** One clean table with one row per county.

### Prisha:
- [ ] Clean and add the data center data to the county table
- [ ] Write a script that rebuilds the table from the raw files

### Su:
- [ ] Clean and add the water and climate data to the county table
- [ ] Decide how to handle missing values

### Together
- [ ] Write a data dictionary describing each column

**Done when:** one command rebuilds the table on both laptops.

## Week 3: Explore burden and decide on prediction

**Goal:** Know where the burden falls, and only predict what PNNL doesn't already give us.

### Prisha:
- [ ] Fill any gaps in PNNL coverage with a simple prediction method
- [ ] Check whether historical data can support predicting a complementary target, such as freshwater withdrawals or drought severity, and test it against a simple baseline if so

### Su:
- [ ] Map and summarize where the burden falls
- [ ] Draft how we will measure welfare, following Fischer-Abaigar et al.

### Together
- [ ] Check that the top-burden counties make sense

**Done when:** every county has a burden value, and we've written down which targets (if any) we predict ourselves and why.

## Week 4: Simulate the program

**Goal:** Simulate a government that can only help the top k counties.

### Prisha:
- [ ] Adapt the Q1 code to rank and fund the top k counties
- [ ] Compare against random and perfect-information allocations

### Su:
- [ ] Implement the welfare measure
- [ ] Find rough costs for helping a county and for getting better information

### Together
- [ ] Produce the first welfare curve

**Done when:** welfare rises with k and never beats perfect information.

## Week 5: Build the welfare surface

**Goal:** Welfare across prediction quality and budget.

### Prisha:
- [ ] Compute welfare across many budgets and prediction qualities
- [ ] Show the uncertainty in the results

### Su:
- [ ] Compute the relative value of prediction
- [ ] Make the main figures

### Together
- [ ] Write one page answering: when do better predictions beat a bigger budget?

**Done when:** the main figure and its takeaway are ready for the mentor.

## Week 6: Test the result

**Goal:** Know which conclusions hold when future development is uncertain.

### Prisha:
- [ ] Rerun the analysis with different choices of outcome and model
- [ ] Check whether extreme counties drive the result

### Su:
- [ ] Check whether top-priority counties stay on top under alternative development scenarios
- [ ] Summarize all checks in one table

### Together
- [ ] Choose the final results and freeze the analysis

**Done when:** every main claim is marked as robust or sensitive.

## Week 7: Draft the report

**Goal:** A complete draft ready for feedback.

### Prisha:
- [ ] Write the methods and results
- [ ] Clean up the code so the results reproduce from a fresh clone

### Su:
- [ ] Write the introduction, discussion and limitations
- [ ] Polish the figures for the report and poster

### Together
- [ ] Review each other's sections and send the draft to the mentor

**Done when:** the mentor has the draft.

---

## If we only have six weeks

Combine Weeks 6 and 7: keep the scenario comparison and the main robustness checks, and drop the rest.
