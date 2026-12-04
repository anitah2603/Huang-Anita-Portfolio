[Home](./) · [Data viz examples](dataviz-examples) · [Critique by design](gdp-redesign) · Final project: [Part I](final-project-part-one) · **Part II** · [Part III](final-project-part-three)

# Final Project, Part II: Who Gets Left Out?

### How the design of the Child Tax Credit decides which children escape poverty

**Draft Shorthand story:** [Who Gets Left Out?](https://preview.shorthand.com/IjsW84WdzZ0GFsEp/responsive/desktop)

In Part II, I revised my Part I outline based on feedback, built a draft Shorthand story with four Tableau charts, and tested it with three graduate students. This page summarizes what changed, what I learned, and what I will change in Part III.


---

## 1. Responding to Part I feedback

| Feedback | What I changed |
| --- | --- |
| Don't credit the CTC alone for the 2021 drop | New section ranks every 2021 relief measure. The CTC was largest (2.9 million children), but stimulus checks, SNAP and others also mattered. |
| Address the counterpoints | New debate section: work, cost, paying for it, and family structure, each with evidence on both sides |
| Cite existing research | Added the research review below |
| Narrow the audience | Graduate students in public policy and related programs (Section 4) |
| Explain the CTC right after the hook | New explainer with key terms and a timeline |
| Look for related bills | New section compares the American Family Act, Family Security Act 2.0, H.R. 7024, and the 2025 law |

**Data update:** In 2026 the Census Bureau corrected its poverty estimates after a threshold coding error. My headline rates now use the revised figures: 5.1% in 2021 and 12.0% in 2022.

## 2. What others have found

| Study | Finding | Used in |
| --- | --- | --- |
| Census Bureau, P60-277 (2022) | The CTC kept 2.9 million children out of poverty in 2021; stimulus payments, 2.3 million | Part 1 |
| Burns & Fox (2022), Census | The 2021 expansion alone kept 2.1 million children out of poverty | Part 1 |
| Parolin, Collyer & Curran (2022) | Monthly child poverty rose from 12.1% to 17% after payments stopped in January 2022 | Part 1 |
| Collyer et al. (2025) | 28% of children, and 60% with a single mother, can't get the full credit under the 2025 law | Part 2 |
| Ananat et al. (2022); Corinth et al. (2021) | No short-term drop in parents' work in 2021, vs. a projected 1.5 million leaving the labor force | Part 3 |
| McLaughlin & Rank (2018) | Child poverty costs about $1.03 trillion a year | Part 3 |

My contribution is to connect these findings around one design choice: whether the credit reaches families with the lowest earnings.

## 3. Storyboard and draft charts

The story has three parts and nine sections. The four core charts are built; the rest are planned for Part III.

| Part | Section | Message | Chart |
| --- | --- | --- | --- |
| **1. What happened** | 1. Hook | Child poverty more than doubled in one year | Built: poverty rate, 2019–2025 |
| | 2. What is the CTC? | A tax credit for parents, with a catch for the lowest earners | Part III: timeline |
| | 3. The safety net | The credit is one part of a larger safety net | Part III: with vs. without benefits |
| | 4. 2021 | The credit was the biggest of many relief measures | Built: children kept out of poverty, by measure |
| | 5. Who fell back | When it expired, the poorest families fell furthest | Part III: 2021 vs. 2022 by group |
| **2. Why** | 6. The design | Today's credit grows only as parents earn more | Built: credit by earnings |
| **3. What could change** | 7. The debate | Why some lawmakers oppose a fully refundable credit | Table |
| | 8. Proposals | Congress has offered both universal and earnings-based plans | Built: credit under each proposal |
| | 9. Targeted universalism | Reaching the children left out does more than raising the maximum | Part III: two design changes |

The charts below appear only on the published site, not in GitHub's file preview.

**Section 1: Child poverty, 2019–2025**

<iframe src="https://public.tableau.com/views/ProjectII_17954870435220/Chart1?:showVizHome=no&:embed=true&:toolbar=no" width="100%" height="600" style="border:0"></iframe>

**Section 4: Children kept out of poverty by each 2021 relief measure**

<iframe src="https://public.tableau.com/views/DataVisualizationProjectPartII/Chart3?:showVizHome=no&:embed=true&:toolbar=no" width="100%" height="600" style="border:0"></iframe>

**Section 6: The credit by yearly earnings, 2021 vs. 2025** (use the dropdown to switch family types)

<iframe src="https://public.tableau.com/views/DataVisualizationProjectPartII/Chart5?:showVizHome=no&:embed=true&:toolbar=no" width="100%" height="600" style="border:0"></iframe>

**Section 8: What a minimum-wage single parent of two would get under each proposal**

<iframe src="https://public.tableau.com/views/DataVisualizationProjectPartII/Chart7?:showVizHome=no&:embed=true&:toolbar=no" width="100%" height="600" style="border:0"></iframe>

## 4. Audience and personas

**Audience:** Graduate students in public policy and related fields (information systems, data analytics) who will analyze or design government programs. They know basic poverty statistics, expect sources, and want both sides of an argument.

- **Jordan, public policy student:** skeptical of one-sided stories. Needs counterarguments, consistent measures and citations.
- **Priya, information systems student:** works with data but has never studied tax policy. Needs a quick explanation of the credit and charts that show the mechanism without jargon.

## 5. User research

I interviewed three graduate students for about 15 minutes each while they scrolled the Shorthand draft and thought aloud. I describe them only by program, with no names or identifying details.

**Research questions**
1. Can readers say what the story is about and what the credit is?
2. Does the 2021 section show that the credit worked alongside other relief?
3. Can readers read the credit-by-earnings chart?
4. Are the counterarguments fair and complete?
5. Can readers compare the proposals and name a trade-off?

<details markdown="1">
<summary><strong>Interview script</strong> (click to expand)</summary>

> Thanks for helping. I'm testing a draft data story for a class. There are no wrong answers; if something is confusing, that's a problem with my design, not with you. I won't record your name. Please think out loud as you scroll.

0. How familiar are you with the Child Tax Credit?
1. *(After the hook)* In your own words, what is this story about?
2. *(After the explainer)* What is the Child Tax Credit, in one sentence?
3. *(2021 chart)* What role did the credit play in 2021, compared with other relief?
4. *(Earnings chart, task)* About how much would a single parent of two earning $20,000 get today? *(Answer: about $2,600)*
5. *(Debate)* Are the arguments against a refundable credit fair? Is anything missing?
6. *(Proposals chart)* Which proposal would help this family most, and what is the trade-off?
7. Where did you stop to think, or wish you had more information?
8. Who do you think this story is for?
9. If you could change one thing, what would it be?
10. From 1 (confusing) to 5 (very clear), how clear was the story?

</details>

## 6. Findings

| Participant | Program | Familiarity with the CTC | Chart task ($20,000) | Clarity (1–5) |
| --- | --- | --- | --- | --- |
| P1 | MSPPM | Nearly expert | $2,550 (correct) | 5 |
| P2 | MSPPM | Familiar | $15,000 (incorrect) | 4 |
| P3 | MISM | Basic | $2,625 (correct) | 3 |

**What I learned**

- **Readers still credited the 2021 drop to the CTC alone.** None of the three mentioned other relief, even after the chart that ranks it. P2: "Child poverty decreased by nearly half to a record low of 5.1%."
- **The credit-by-earnings chart was the hardest to read.** P2 answered $15,000, the earnings value at the minimum-wage line, not a credit. P3 asked for "the grey cutoff line" to be "depicted in a more revealing way."
- **Readers without policy training needed more background.** P3 described the credit as "a tax credit that benefits children I guess?" P2: "It takes me some time to connect the visualizations to its policy background." After the interviews I had to explain the key terms, the credit itself, and why it was expanded in 2021.
- **Policy readers wanted the costs weighed more fully.** P1: "lower federal expenses on child welfare does not mean a reduction in total federal expense." P2 warned against "direct money value comparison."
- **No one named a trade-off between proposals.** Each picked a favorite (P1 the 2021 law, P2 "definitely not the 2025 current one," P3 the most generous), but none said what a plan gives up.
- **Clarity tracked background.** Ratings fell from 5 to 3 as familiarity with the credit dropped.



<details markdown="1">
<summary><strong>All responses by question</strong> (click to expand)</summary>

**Q1. What is this story about?**
- P1: "Since children are independent of their parents, the socioeconomic status and financial discrimination their parents experience greatly affects their living standards."
- P2: "In order to close the child poverty gap, we need to shift from providing temporary, targeted relief to investing in a permanent, universal model."
- P3: "To help reduce child poverty, we need more policies that help low-income parents who are raising young children."

**Q2. What is the Child Tax Credit?**
- P1: "Credit that lowers federal income tax owed per child."
- P2: "Targeted tax relief that reduces your federal income tax liability."
- P3: "A tax credit that benefits children I guess?"

**Q3. The credit's role in 2021**
- P1: "The 2021 CTC relief greatly reduced the burden on parents raising children, thereby reducing the child poverty rate in the United States."
- P2: "Child poverty decreased by nearly half to a record low of 5.1%."
- P3: "It helps dropping child poverty rate to a low point."

**Q5. Are the counterarguments fair?**
- P1: "I get your point, but lower federal expenses on child welfare does not mean a reduction in total federal expense."
- P2: "I would suggest to be cautious about direct money value comparison like this."
- P3: "I think it looks fair."

**Q6. Comparing proposals**
- P1: "CTC expansion in 2021, for its fair time length."
- P2: "Definitely not the 2025 current one."
- P3: "Maybe the One Family Act? It looks like the most generous one."

**Q7. Where did you get stuck?**
- P1: "Looks fine to me. But it may need more background information explanation to an audience with less policy-study backgrounds."
- P2: "It takes me some time to connect the visualizations to its policy background."
- P3: "I find it a little bit difficult navigating your 'Today's credit grows only as parents earn more' chart. It would be great if the grey cutoff line could be depicted in a more revealing way."

**Q8. Who is this for?**
- P1: "People who truly care about public welfare with policy backgrounds."
- P2: "It could be used in policy analysis if more background information and analysis are provided."
- P3: "Policy makers."

**Q9. What would you change?**
- P1: "The last chart looks a little confusing, but the topic is good."
- P2: "The color choice and annotations could be altered to convey a clearer message."
- P3: "I will look at the original data and redesign the last ('Today's credit grows only as parents earn more') chart."

</details>

## 7. Changes planned for Part III

| Finding | Change |
| --- | --- |
| The earnings chart was misread | Redesign it: label the minimum-wage line with both credit values, shade the gap between the two laws as "credit lost," and add the subtitle "A parent must earn about $33,700 to get the full credit today." |
| Readers credited the CTC alone | Say in the 2021 headline and annotations that the credit was the largest of several measures |
| Readers needed more background | Expand the explainer, and bring the key terms back throughout the story *(started Nov. 30)* |
| Costs looked one-sided | Weigh the credit's price against the cost of child poverty in the debate section |
| Dollar amounts were hard to compare | Show each proposal's credit as a share of the family's earnings, and its estimated poverty effect next to each bar |
| No trade-offs named | Label each proposal's earnings rule and status, and add a sentence on what each plan gives up |

I will also build the remaining charts (Sections 2, 3, 5 and 9, plus the "children left out" chart in Section 6).

## 8. Data

All data files, sources, and the scripts that calculate the credit amounts are in [data/part-two](data/part-two/), described in its [README](data/part-two/README.md). The credit calculations assume earnings are the family's only income and children are ages 6–16.

## 9. Use of generative AI

I used Claude (Anthropic) as an assistant. It:

- Wrote the Python scripts that reshape the data and calculate the credit amounts, using rules I checked against IRS, Tax Foundation, and bill summaries
- Drafted a Tableau build guide, the first Shorthand copy, the personas, and the research protocol
- Organized my interview notes into the findings format and drafted summaries, which I reviewed and edited

My own work:
- Built every chart in Tableau
- Built and edited the Shorthand story
- Conducted all three interviews
- Wrote the findings and decided on the changes for Part III

## Sources

- Ananat, Elizabeth, Benjamin Glasner, Christal Hamilton, and Zachary Parolin. ["Effects of the Expanded Child Tax Credit on Employment Outcomes."](https://www.nber.org/papers/w29823) NBER Working Paper 29823, 2022.
- Bijou, Christina, and Emily A. Shrider. [*Poverty in the United States: 2025*.](https://www.census.gov/library/publications/2026/demo/p60-290.html) U.S. Census Bureau Report P60-290, September 2026.
- Burns, Kalee, and Liana E. Fox. ["The Impact of the 2021 Expanded Child Tax Credit on Child Poverty."](https://www.census.gov/content/dam/Census/library/working-papers/2022/demo/sehsd-wp2022-24.pdf) U.S. Census Bureau Working Paper SEHSD-WP2022-24, 2022.
- Burns, Kalee, Liana Fox, and Danielle Wilson. ["Expansions to Child Tax Credit Contributed to 46% Decline in Child Poverty Since 2020."](https://www.census.gov/library/stories/2022/09/record-drop-in-child-poverty.html) U.S. Census Bureau, September 13, 2022.
- Center on Budget and Policy Priorities. ["About 16 Million Children in Low-Income Families Would Gain in First Year of Bipartisan Child Tax Credit Expansion."](https://www.cbpp.org/research/federal-tax/about-16-million-children-in-low-income-families-would-gain-in-first-year-of) January 16, 2024.
- Center on Budget and Policy Priorities. ["Romney Child Tax Credit Proposal Is Step Forward But Falls Short, Targets Low-Income Families to Pay for It."](https://www.cbpp.org/es/research/federal-tax/romney-child-tax-credit-proposal-is-step-forward-but-falls-short-targets-low) June 2022.
- Center on Budget and Policy Priorities. [Statement on 2024 Census Income, Poverty, and Health Insurance Data.](https://www.cbpp.org/sites/default/files/9-9-25pov-stmt.pdf) September 9, 2025.
- Collyer, Sophie, Christopher Yera, Megan Curran, David Harris, and Christopher Wimer. ["Children Left Behind by the H.R.1 'One Big Beautiful Bill Act' Child Tax Credit."](https://povertycenter.columbia.edu/publication/2025/children-left-behind-by-child-tax-credit-reconciliation) Columbia Center on Poverty and Social Policy, August 6, 2025.
- Corinth, Kevin, Bruce D. Meyer, Matthew Stadnicki, and Derek Wu. ["The Anti-Poverty, Targeting, and Labor Supply Effects of Replacing a Child Tax Credit with a Child Allowance."](https://www.nber.org/papers/w29366) NBER Working Paper 29366, 2021.
- Creamer, John. ["Revising Supplemental Poverty Measure Estimates from 2019 to 2024."](https://www.census.gov/library/working-papers/2026/demo/sehsd-wp2026-17.html) U.S. Census Bureau Working Paper SEHSD-WP2026-17, August 2026.
- Dante, Hugo, and Rachel Sheffield. ["Child Tax Credits Should Promote Work, Not Undermine It."](https://www.jec.senate.gov/public/index.cfm/republicans/2021/11/child-tax-credits-should-promote-work-not-undermine-it) Joint Economic Committee Republicans, November 2, 2021.
- DeLauro, Rosa, Suzan DelBene, and Ritchie Torres. ["DeLauro, DelBene, Torres Introduce Legislation to Make Permanent Expanded Child Tax Credit."](https://delauro.house.gov/media-center/press-releases/delauro-delbene-torres-introduce-legislation-make-permanent-expanded) April 9, 2025.
- Economic Policy Institute. ["Pandemic safety net programs kept millions out of poverty in 2021, new Census data show."](https://www.epi.org/blog/pandemic-safety-net-programs-kept-millions-out-of-poverty-in-2021-new-census-data-show/) September 2022.
- McLaughlin, Michael, and Mark R. Rank. "Estimating the Economic Cost of Childhood Poverty in the United States." *Social Work Research* 42, no. 2 (2018): 73–83. ([summary](https://source.washu.edu/2018/04/childhood-poverty-cost-u-s-1-03-trillion-in-a-year-study-finds/))
- Mottamal, Sita, Utami, Bidisha Kaphle, and Anita Huang. "Child Poverty in the United States." Presentation for course 90-704, Carnegie Mellon University, September 21, 2026.
- Parolin, Zachary, Sophie Collyer, and Megan A. Curran. ["Absence of Monthly Child Tax Credit Leads to 3.7 Million More Children in Poverty in January 2022."](https://www.povertycenter.columbia.edu/publication/monthly-poverty-january-2022) Columbia Center on Poverty and Social Policy, February 17, 2022.
- Tax Foundation. [2025 Tax Brackets.](https://taxfoundation.org/data/all/federal/2025-tax-brackets/)
- Tax Policy Center. ["How did the 2021 American Rescue Plan Act change the child tax credit?"](https://taxpolicycenter.org/briefing-book/how-did-2021-american-rescue-plan-act-change-child-tax-credit)
- Thomson Reuters. ["Tax bill fails to pass Senate hurdle."](https://tax.thomsonreuters.com/news/tax-bill-fails-to-pass-senate-hurdle/) August 2024.
- Trisi, Danilo. ["Expiration of Pandemic Relief Led to Record Increases in Poverty and Child Poverty in 2022."](https://www.cbpp.org/research/poverty-and-inequality/expiration-of-pandemic-relief-led-to-record-increases-in-poverty) CBPP, June 10, 2024.

---

[Home](./) · [Data viz examples](dataviz-examples) · [Critique by design](gdp-redesign) · Final project: [Part I](final-project-part-one) · **Part II** · [Part III](final-project-part-three)
