# What Delaware's SNAP form taught our simulator

*Tolga Erkal · December 1, 2026*

Service Simulator (first called Service Lab) is the tool we built at dotmind to test a public service before residents meet it. We pointed it at Delaware's paper application for food benefits. It found real problems in the form, and it showed us exactly where a simulation stops being useful without real data.

> **Studio experiment. Not a commissioned project.** We used only the public application form from Delaware Health and Social Services (DHSS) and public Census data. Every resident in this experiment is simulated. No DHSS data, systems or staff were involved, and DHSS has not reviewed or endorsed this post.

*Updated December 2, 2026: we ran both forms, and the public start page of Delaware's online application, through Service Simulator's new UX audit. See "What the new audit found" below.*

## Meet Service Simulator

Most problems with a public form show up only after launch: in call volumes, in incomplete applications, in people who give up. Service Simulator tries to find them earlier.

![How Service Simulator tests a form: the form and Census data become simulated residents, who walk through the form and produce a report](images/service-simulator.svg)

1. **It reads the form.** Every question becomes a step, tagged by type: a date, an amount, a signature, a document to bring.
2. **It builds simulated residents from Census data.** For the county you choose, it draws a population that matches local age, disability, poverty, English proficiency and internet access. No real people are modeled.
3. **It walks each resident through the form.** At every question it estimates whether that person gets confused, asks for help, or gives up, based on the question and the person.
4. **It reports what to fix first.** Which questions cause the most trouble, which groups struggle most, and what is likely to generate calls.
5. **It audits the form.** Automated checks that don't depend on the simulation: accessibility, how the form works on a phone, reading level, time to complete and, for PDFs, whether it can be filled in on screen.

Service Simulator can also ask Claude to review the wording of every question. For this run we used its built-in rules instead, so every result can be traced back to a rule anyone can read.

## What we tested

Delaware's Form 100 is one application for four programs: food benefits (SNAP), cash assistance, medical assistance and child care. It runs to 19 pages. The version on the DHSS forms page is dated April 2016; the copy posted in June 2026 as the "ASSIST Paper Application" is the same file. Residents can also apply online through ASSIST, but the paper form is still offered, and it sets out every question the state asks in one place.

We followed one path through it: a household applying for food benefits only. By hand, we mapped the 50 questions and decisions that household faces, in page order. Then we ran 200 simulated residents in each of Delaware's three counties, built from the Census Bureau's 2024 American Community Survey.

| County | Age 65+ | Speak English less than very well | With a disability | Below poverty line | Broadband at home |
| --- | --- | --- | --- | --- | --- |
| New Castle | 18% | 6.7% | 12.5% | 10.0% | 95% |
| Kent | 19% | 3.6% | 16.8% | 9.0% | 93% |
| Sussex | 32% | 4.8% | 15.2% | 9.1% | 95% |

## What mapping the form showed

Mapping every question by hand is slow, and it turned out to be the most useful part of the experiment. These findings come straight from the form, not from the simulation.

- **Icons do the work of instructions.** Because one form covers four programs, small pictures in each section header tell you which sections apply. A food-only applicant has to work out from icons alone that the health care, tax deduction and child care sections don't apply to them.
- **Mixed signals on assets.** A banner says "Complete this section for Cash Assistance Only". The asset questions that follow continue on the next page with no icon, so it's unclear whether a food-only household should answer them.
- **Questions run out of order.** The employment questions tell you to skip to question 28 or 30. Question 30, on other income, is printed after question 35.
- **Key notes are written for health coverage.** The footnote on Social Security numbers says they are needed "if you want health coverage". The citizenship column applies "to applicants for health coverage only". A food-only applicant could reasonably skip both.
- **Two signatures, five pages apart in legal text.** The first signature, on page 2, is a good design: it locks in the date benefits can start. The second comes on page 15, after about five pages of penalties, rights and agreements.
- **Agency vocabulary.** "HUD/WHA/DSHA (utility allowance check)", "Excess Utilities Only" and "Head of Household Designee" appear without plain explanations.
- **Details people may not have to hand.** The form asks for account numbers and balances for seven kinds of accounts, and for an absent parent's Social Security number and employer.

The form also gets important things right. The first page tells people to sign and send the application even if they don't have everything, and it explains how to get help by phone, in person, in Spanish and in other languages.

## What the simulation could, and couldn't, tell us

The first run was a useful failure: every simulated resident gave up. Service Simulator was built for shorter forms. Frustration never eased once it built up, and the automatic reader stopped after the first six pages.

So we improved the tool:

- **A hand-made question map** replaces the automatic reader for long forms.
- **Frustration can ease** when a resident moves to a new section or gets help.
- **Questions apply only to the people they fit.** Self-employment questions reach only some residents. The medical expenses section reaches older residents and people with disabilities.

Even with these changes, between 82% and 100% of simulated residents gave up, across nine different settings. All three counties came out almost the same.

The reason is in the model, not the form. Service Simulator starts from built-in estimates of how often each type of question confuses people. Those estimates were never checked against real completion data. On a short form, small errors in them barely matter. Over 50 questions, they compound until almost everyone quits. The most consistent pattern, most simulated residents quitting on page 2, comes from those same estimates. So we don't treat it as a finding either.

**We are not publishing a drop-off rate for Delaware's SNAP form, because we don't have one we'd stand behind.** A tool that produces a confident number without the data to support it is a risk in government, not a help.

## A second form, for comparison

To see what the tool can show, we ran a much shorter SNAP form through it: the one-page SNAP Stolen Benefits Form (Form 306), which DHSS created in May 2025. Households used it to report food benefits stolen from their EBT card. Since a change in federal rules, benefits stolen after December 20, 2024 can no longer be replaced, so we chose it as an example of a modern one-page SNAP form, not for its current use. We used the same 600 simulated residents and the same nine settings.

![Simulated residents who gave up: on Form 100, 98% of residents with low digital confidence and 94% of everyone else; on Form 306, 73% and 7%](images/snap-two-forms.svg)

The levels are still uncalibrated, so the useful part is the differences:

- **The two forms never overlap.** Between 8% and 22% of simulated residents gave up on the one-page form, against 82% to 100% on the application, in every setting.
- **A long form hides who struggles.** On the 19-page application nearly everyone fails, so no group stands out. On the short form, one group does: residents with low digital confidence gave up about ten times as often as everyone else. That held in every county and every setting.
- **The counties didn't differ.** Their order changed from one setting to the next on both forms. With 200 residents each, the differences between New Castle, Kent and Sussex are noise.

The second point matters most for agencies. Shortening a form helps everyone, but it also brings out the people who still need another way in, such as a phone line, a caseworker or someone to help them fill it in. On Form 306, the question that confused the most residents in every county was the list of stolen transactions, which means finding them in the EBT app or website first.

## What the new audit found

Since we first published, we've added an initial UX audit to Service Simulator. It runs checks that don't rely on the simulator's estimates: an accessibility scan, a phone-size check, reading level, time to complete and, for PDFs, whether the form can be filled in on screen. Every finding comes with its evidence and a suggested fix. We ran it on both forms, using the same question maps.

| | Form 100 (application) | Form 306 (stolen benefits) |
| --- | --- | --- |
| Pages | 19 | 1 |
| Questions on the food path | 50 | 13 |
| Can be filled in on screen | No | Yes (49 fillable fields) |
| Tagged for screen readers | Yes | Yes |
| Language set for screen readers | No | Yes |
| Reading level of the instructions | Grade 9.3 | Grade 6.7 |
| Words to read | 5,964 | 480 |
| Estimated time to complete | 36–116 minutes | 3–8 minutes |
| High-severity findings | 2 | 0 |

- **The application has to be printed.** Form 100 has no fillable fields, so residents either print it and write by hand or apply online. That is the audit's top finding.
- **Most of the time goes on reading.** About 25 to 40 minutes of the estimate is reading nearly 6,000 words of instructions and rules. 52 sentences run over 25 words.
- **The short form passes the basics.** Form 306 is fillable, tagged for screen readers, has its language set and reads at about grade 7. Its one medium finding is the same question the simulation flagged: listing the stolen transactions.

The time estimate uses rules of thumb (seconds per type of question, a reading speed, minutes to find each document), so treat it as a range, not a measurement. Unlike the simulation's drop-off rates, though, it doesn't compound across 50 questions.

We also ran the audit on the public start page of ASSIST, where the online application begins. The application itself sits behind an account, which the audit can't reach. The start page has no viewport setting, so on a phone it shows a shrunken desktop page that people have to pinch and zoom. The accessibility scan found 18 failing elements, all of moderate impact, mostly content outside page landmarks and skipped heading levels. It also found 14 links and buttons smaller than the 24-pixel minimum for tapping.

## What would make the numbers real

The missing piece is calibration. With a few weeks of real data, Service Simulator could tune its estimates to Delaware's actual applicants. Then the county comparisons and what-if tests (such as a food-only version of the form) would carry weight. The data would be:

- Where people stop in the online application (ASSIST), page by page
- How many paper applications arrive incomplete, and which sections are blank
- The most common reasons people call about their application

That is the kind of pilot we'd propose to an agency: start with the data it already has, calibrate, and only then simulate changes.

## What we'd change today

None of these depend on the simulation:

1. **Give food benefits its own path.** Either a short food-only application, or written lines like "Food benefits: answer this section" instead of icons.
2. **Put questions in number order**, and make every skip instruction point forward.
3. **Rewrite the notes on Social Security numbers and citizenship** so they say what each program needs.
4. **Explain agency terms** like "utility allowance" in plain words, next to where they appear.
5. **Move penalties and rights to the separate handout** the form already refers to, and keep a short plain-language statement next to the final signature.
6. **Make the PDF fillable**, so people can complete it on a computer, and set its language so screen readers pronounce it correctly.
7. **Make ASSIST's pages fit a phone screen**, with buttons and links large enough to tap.

## Why we're sharing this

We could have tuned the model until it produced a tidy headline. Instead, we're showing what our tool found, what it couldn't find, and why. That's the standard we want from any AI used in public services: know what you don't know, and say so.

If you run a service with a form residents struggle with, and you have data on where they stop, [bring us a service](https://dotmind.org/#contact). We'll show you what Service Simulator finds.

## Sources

- [DHSS Form 100: Application for Food Benefits, Cash, Medical, and Child Care Assistance (Rev. 04/2016)](https://dhss.delaware.gov/wp-content/uploads/sites/2/dss/pdf/Form100_Application_42016ENGLISH.pdf)
- [DHSS Form 306: SNAP Stolen Benefits Form (Created 5/2025)](https://dhss.delaware.gov/wp-content/uploads/sites/2/2025/05/SNAPStolenBenefitsForm.pdf)
- [DHSS: SNAP](https://dhss.delaware.gov/dss/divison-of-social-services/snap/)
- [Delaware ASSIST](https://assist.dhss.delaware.gov/Common/AssistHome)
- [U.S. Census Bureau American Community Survey 2024, 1-year estimates, via Census Reporter](https://censusreporter.org/)
