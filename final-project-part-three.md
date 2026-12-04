[Home](./) · [Data viz examples](dataviz-examples) · [Critique by design](gdp-redesign) · Final project: [Part I](final-project-part-one) · [Part II](final-project-part-two) · **Part III**

# Final Project, Part III: Who Gets Left Out?

### How the design of the Child Tax Credit decides which children escape poverty

## The final data story

<!-- Replace this link with your published Shorthand URL once it's live. -->
**Shorthand Presentation: [Who Gets Left Out?](https://preview.shorthand.com/IjsW84WdzZ0GFsEp)**

The story follows a single question through three parts:

- **What happened:** child poverty fell to a record low in 2021 and then more than doubled.
- **Why:** the credit that replaced the 2021 version is tied to earnings, so the lowest-earning families get the least.
- **What could change:** the arguments against a fully refundable credit, the bills Congress has proposed, and a middle path called targeted universalism.

It has seven charts. I built four in Tableau in Part II and three new ones for this final version.

This page is the behind-the-scenes summary of the final week. The earlier stages are documented in [Part I](final-project-part-one) (pitch, outline, sketches, data) and [Part II](final-project-part-two) (feedback, storyboard, user research).

---

## How the story got here

| Section | Part I sketch | Part II draft | Final story |
| --- | --- | --- | --- |
| Hook | Line chart, 2009–2024, mixing two data series | Tableau line chart using the Census Bureau's revised rates, 2019–2025 | Same chart, with a "How to read" note and the source under the chart |
| What is the credit? | Not in Part I | Text explainer, timeline placeholder | Plain-language definitions, the three key terms, and a new timeline chart |
| The safety net | Sketch of with vs. without benefits | Placeholder | New chart: child poverty with and without benefits, 1967–2022 |
| 2021 relief | Not in Part I | Tableau bar chart of every 2021 relief measure (added after feedback) | Same chart, plus wording on the credit's "universal" design and timing evidence |
| Who fell back | Dumbbell sketch | Placeholder | New dumbbell chart, 2021 vs. 2022, for seven groups of children |
| The design | Sketch of credit by earnings | Tableau line chart with a family-type dropdown | Same chart, with a note explaining the minimum-wage line readers misread |
| The debate | Not in Part I | Table of arguments and evidence | Same table, with the cost of child poverty added to the cost row |
| Proposals | Not in Part I | Tableau bar chart of five plans for one family | Same chart, with each credit also given as a share of the family's earnings |
| Closing | Sketch of two design changes | Placeholder | Text conclusion built on the key term targeted universalism |

## Changes made since Part II

**Responding to instructor feedback.** The Part II feedback said the draft felt like a set of facts and charts with nothing connecting them, and that the key terms were introduced but never used again. I made four changes:

- **Three parts:** I grouped the nine sections into three labeled parts. Each part opens with a full-screen divider and has its own link in the story's top menu.
- **Transitions:** Every section now ends with a sentence that leads into the next. For example, the "who fell back" section ends: "Why did the poorest children lose the most? The answer is in how the credit is designed."
- **Key terms:** The three terms from the explainer now return where they apply:
  - *universal* for the 2021 credit
  - *universal* and *targeted* for today's earnings-based credit
  - *universal* again for the debate and the proposals
  - *targeted universalism* as the title of the last section
- **Chart text:** The feedback also asked for sources below the charts, not above them, and for axis titles and descriptions. Each chart now has a short "How to read" note and its source underneath.

**Finishing the charts.** Three sections still had "chart coming" placeholders in Part II. I built those charts as interactive graphics embedded directly in the Shorthand story, using the same blue and orange as the Tableau charts so all seven read as one set:

- **The credit's history (1998–2025):** This timeline shows two lines, the maximum credit per child and what a child got if their parents had no earnings. The second line is $0 every year except 2021. It shows the "catch for the lowest earners" more clearly than a list of dates would.
- **The safety net (1967–2022):** Child poverty with and without government benefits and taxes. The shaded gap between the lines shows how much the safety net does, and it is widest in 2021.
- **Who fell back (2021 vs. 2022):** A dumbbell chart for seven groups of children, sorted by how much their poverty rate rose. Children in single-parent families rose the most, from 11% to 25%.

I dropped two charts I had planned in Part II, the share of children left out by group and the comparison of two design changes. Their key numbers stay in the text of the "design" and "targeted universalism" sections, which keeps the story shorter.

**Acting on the user research.** Section 7 of [Part II](final-project-part-two#7-changes-planned-for-part-iii) listed six changes based on my three interviews. Here is where each one landed:

| Finding from the interviews | What I changed |
| --- | --- |
| Readers credited the CTC alone for the 2021 drop | The 2021 heading now says the credit was "the biggest of many relief measures." A new sentence explains that its universal design reached the poorest children. |
| Readers without a policy background needed more context | The explainer now defines the credit and its refundable part, and introduces the three key terms. A timeline chart shows how the credit has changed. |
| One reader misread the gray minimum-wage line as a credit amount | The note under the chart now explains that the gray vertical line marks full-time minimum-wage earnings ($15,080), and how to read up from the earnings axis to each credit line. |
| Dollar comparisons felt misleading to a policy reader | Each proposal's credit is now shown as a share of the family's earnings as well: 13% under the 2025 law vs. 40% under the 2021 law. |
| The cost argument looked one-sided | The cost row of the debate table now sets the price of the credit against the yearly cost of child poverty (about $1 trillion). |
| No one could name a trade-off between proposals | Each proposal in the list now shows its earnings rule next to its amount, so the trade-off between reach and work requirements is visible. |

**Images.** I added a full-screen background photo to the cover and each part divider:

- **Cover:** empty swings.
- **Part 1:** children walking to school, photographed from behind so no faces are shown.
- **Part 2:** tax forms.
- **Part 3:** the U.S. Capitol.

All four come from Unsplash and Pexels through Shorthand's built-in free image library, and each is credited on the photo and in the story's sources. I darkened them slightly with custom CSS so the white text stays readable.

## The audience

The story is written for **graduate students in public policy and related fields**, such as information systems and data analytics, who will analyze or design government programs. I narrowed the audience to this group in Part II, after feedback that "parents, students, and voters" was too broad.

My two personas shaped the final version:

- **Jordan, a public policy student,** distrusts one-sided stories. For him, the final story:
  - keeps the debate table, with evidence on both sides
  - names a source under every chart
  - flags where the Census and CBPP poverty rates differ, rather than mixing them silently
- **Priya, an information systems student,** reads charts closely but has never studied tax policy. For her, the story adds the plain-language explainer, the key terms, and a "How to read" note under every chart.

The interviews confirmed this audience split. All three interviewees described the story as written for policy readers, and the clarity ratings fell as familiarity with the credit dropped (5, 4 and 3). Most of the Part III changes aim at the reader with the least background, without removing the evidence the policy readers asked for.

## Final design decisions

- **One idea per section, stated in the heading.** Every heading is a full sentence that states the finding, such as "When the credit expired, the poorest families fell furthest," so a reader who only skims the headings still gets the argument.
- **Consistent color meaning.** Across all seven charts, blue marks the 2021 credit or the result with benefits, and orange marks 2022, the 2025 law, or families with no earnings. Gray is used for context. In the new charts, every color is paired with a text label, so no chart relies on color alone.
- **Interactive where it helps, static where it doesn't.**
  - The credit-by-earnings chart keeps its Tableau dropdown, because comparing family types is the point of that chart.
  - The three new charts are lightweight SVG graphics with hover details. They load instantly in Shorthand and stay sharp on any screen.
- **Two poverty series, clearly labeled.** The hook uses the Census Bureau's 2026 revised rates, the most current. The safety net and "who fell back" charts need CBPP's long-run series, which goes back to 1967. Their numbers differ slightly, so each chart names its series and the Methods section explains why.
- **Honest emphasis.** The 2021 section was the hardest to get right. Part I feedback and the interviews both showed that readers want to credit the CTC alone. The final version centers that section on the chart that ranks all 2021 relief measures and makes the narrower claim the evidence supports: the credit was the largest single measure for children, and poverty rose right after its monthly payments stopped.

## What I learned

<!-- Edit this section into your own words: it should reflect your experience. -->

The biggest lesson was how differently people read the same chart. Chart 5 seemed obvious to me because I had built it, yet one interviewee read the minimum-wage line as the answer. Watching that happen changed how I wrote every caption afterward. I started asking what a reader needs to know before looking at a chart, not just what the chart shows.

I also learned that story structure matters as much as the charts. The Part II draft had most of the same facts, but the instructor was right that it felt like a list. Grouping the sections into three parts and adding one transition sentence to each did more for the flow than any single chart change.

Finally, working with policy data meant the numbers could change under me. The Census Bureau revised its poverty estimates in the middle of the project, which made me more careful about labeling every source and date.

## Data and code

- **Part II charts:** All data files and scripts are in [data/part-two](data/part-two/), described in its [README](data/part-two/README.md).
- **New charts:** The three charts added in Part III use three files from that folder: [ctc_policy_timeline.csv](data/part-one/ctc_policy_timeline.csv), [safety_net_1967_2022.csv](data/part-two/safety_net_1967_2022.csv) and [who_fell_back_2021_2022.csv](data/part-two/who_fell_back_2021_2022.csv). The script that draws them is [build_story_charts.py](data/part-three/build_story_charts.py).
- **The credit-history chart:** The maximum credit for each year comes from the laws that set it: the Taxpayer Relief Act of 1997, the 2001 and 2003 tax laws, the 2017 Tax Cuts and Jobs Act, the 2021 American Rescue Plan, and the 2025 law. In every year except 2021, a family needed earnings to receive any refundable credit, so a family with no earnings got $0.

## References

The full source list is at the end of the Shorthand story and on the [Part II page](final-project-part-two#sources). This page adds only the image credits and the sources used for the new charts.

**Image credits** (used under the [Unsplash License](https://unsplash.com/license) and [Pexels License](https://www.pexels.com/license/), which allow free use without permission; credited anyway):

- Cover: Jonathan Cosens Photography, empty swings, Unsplash
- Part 1: note thanun, children with backpacks, Unsplash
- Part 2: Nataliya Vaitkevich, tax forms and calculator, Pexels
- Part 3: Benjamin Ashton, United States Capitol, Unsplash

**Sources for the new charts:**

- Trisi, Danilo. ["Expiration of Pandemic Relief Led to Record Increases in Poverty and Child Poverty in 2022."](https://www.cbpp.org/research/poverty-and-inequality/expiration-of-pandemic-relief-led-to-record-increases-in-poverty) Center on Budget and Policy Priorities, June 10, 2024, Excel appendix. Used for the safety net and "who fell back" charts.
- Tax Policy Center. ["How did the 2021 American Rescue Plan Act change the child tax credit?"](https://taxpolicycenter.org/briefing-book/how-did-2021-american-rescue-plan-act-change-child-tax-credit) Used for the timeline chart.
- Tax Foundation. [2025 Tax Brackets.](https://taxfoundation.org/data/all/federal/2025-tax-brackets/) Used for the timeline chart.

## AI acknowledgements

I used Claude (Anthropic) as an assistant throughout the project, as described on the [Part I](final-project-part-one) and [Part II](final-project-part-two) pages. In Part III, Claude:

- Drew the three new charts (timeline, safety net, who fell back) as SVG graphics from my data files and inserted them into the Shorthand story
- Drafted the section transitions, the key-term callbacks and the "How to read" notes after the Part II feedback, which I reviewed and edited
- Added the earnings shares to the proposals list and found the background images in Shorthand's free image library
- Drafted this Part III page from my project materials, which I reviewed and edited

My own work:

- Built the four Tableau charts
- Wrote and edited the Shorthand story, including the explainer
- Ran the three interviews
- Presented the story in class
- Made the final decisions about what to keep, cut and change

---

[Home](./) · [Data viz examples](dataviz-examples) · [Critique by design](gdp-redesign) · Final project: [Part I](final-project-part-one) · [Part II](final-project-part-two) · **Part III**
