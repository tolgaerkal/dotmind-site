# What our audit found in Delaware's online voter registration form

*Tolga Erkal · December 2, 2026*

After auditing Delaware's paper SNAP application, we pointed Service Simulator at an online form: Delaware's voter registration on ivote.de.gov. It is a far better starting point than the paper form. It fits a phone, shows your progress and reads at about grade 8. But its first screen has a problem a single change would fix.

> **Studio experiment. Not a commissioned project.** We audited the public new-registration page only. We did not type anything into the form or submit it. To check the later steps, we displayed them in our own browser, and we tested one tap on the first screen there too; nothing was sent. The Delaware Department of Elections was not involved and has not reviewed or endorsed this post. This post is about the form's design only. It says nothing about who can register, deadlines or parties. For anything about registering, go to the [Delaware Department of Elections](https://elections.delaware.gov/).

## What we tested

The form is a nine-step wizard: terms, eligibility, personal information, address, previous registration, contact information, party, signature and confirmation. All nine steps load with the page and are shown one at a time, so Service Simulator could read every question without filling any in. It found 52 questions. 15 of them appear only after certain answers, such as a separate mailing address.

We ran Service Simulator's [UX audit](what-delawares-snap-form-taught-our-simulator.html) on it: an accessibility scan with axe-core, a check at phone size, reading level, a time-to-complete estimate and a review of every question. We ran it once for each of Delaware's three counties, using the same Census figures as the SNAP study. The findings were identical in all three, which is what you'd expect: it is the same form everywhere.

## What works

- **It fits a phone.** The page scales to a phone screen and doesn't scroll sideways.
- **It shows where you are.** A numbered progress bar (1 to 9) sits above every step.
- **It's short to read.** About 610 words of instructions, around grade 8, or two to four minutes of reading. Delaware's paper SNAP application has nearly 6,000.
- **The signature step offers choices.** People can use the signature already on file with the Division of Motor Vehicles, sign on screen, or print the application and sign it by hand.

We estimate the whole form takes about 9 to 28 minutes, mostly typing answers.

## What the audit found

### 1. The first checkbox isn't connected to its words

![The first step on a phone: a list of terms, a small checkbox next to "I agree to the Terms and Agreement", and Cancel and Next buttons](images/voter-registration-step-1-phone.jpg)

Step 1 ends with a required checkbox: "I agree to the Terms and Agreement". In the page's code, the words are tied to a box ID that doesn't exist. The box's real ID is different. The only label connected to the box is an empty error message. We confirmed the effects in a browser at phone size:

- **Tapping the words does nothing.** Only the box itself ticks.
- **The box is 13 × 13 pixels.** On a phone, that is a small thing to hit with a thumb. Our phone check flags anything under 24 pixels.
- **Screen readers have no name to read out for the box.** A blind user can find a required checkbox but not what it's for.

The fix is to change one ID so the words point at the box. That makes the words tappable and gives the box its name. A larger box would help as well.

### 2. Low-contrast links in the state header

The accessibility scan found four links that fail the contrast rule. They are in the delaware.gov header at the top of the page (Agencies, News, Topics, Contact), not in the form itself. They are still the first thing on the page, and people with low vision may struggle to read them.

### 3. Four phone numbers

The contact step asks for a phone, cell phone, fax and work phone. All are optional, but each is another box to read and decide about. One optional phone number field would ask the same thing more simply.

### 4. Birth date in three dropdowns

The birth date is three dropdowns: month, day (31 options) and year (122 options). Scrolling a 122-item list on a phone is slow. The US Web Design System suggests a month dropdown with day and year as text boxes, and notes that dropdowns for day and year tend to be harder to use than typing.

### 5. Small things on a phone

Three fields use text under 16 pixels, which makes iPhones zoom in when someone taps them. The page then jumps, and people have to zoom back out. A few links at the top of the page are also smaller than 24 pixels tall.

## Compared with the SNAP application

| | Paper SNAP application (Form 100) | Online voter registration |
| --- | --- | --- |
| Length | 19 pages | 9 steps |
| Questions | 50 on the food path | 52 (15 only in some cases) |
| Can be completed on screen | No | Yes |
| Fits a phone | Not applicable (PDF) | Yes |
| Reading level of the instructions | Grade 9.3 | Grade 8.1 |
| Words to read | 5,964 | 610 |
| Estimated time to complete | 36–116 minutes | 9–28 minutes |
| High-severity findings | 2 | 2 (one in the state header) |

Both have two high-severity findings, but they are different in kind. The SNAP form's problems need a redesign. The voter form's main problem needs one ID changed.

## About the simulation

We also ran Service Simulator's simulation, with 200 simulated residents in each county. It ranked the last four digits of a Social Security number and the opening eligibility statement as the hardest questions. As we explained in the SNAP post, the simulator isn't calibrated against real data, so we treat that as a weak signal and haven't built any findings on it. Everything above comes from the automated checks and from reading the form.

## What we'd change

1. **Connect the words "I agree to the Terms and Agreement" to the checkbox**, and make the box larger.
2. **Raise the contrast of the header links** to meet WCAG AA.
3. **Replace the four phone fields** with one optional phone number.
4. **Use text boxes for the day and year of birth**, keeping the month as a dropdown.
5. **Set form text to at least 16 pixels** so phones don't zoom in.

None of these change what the form asks or who can register. They make the same form easier to complete.

## Why this one

The SNAP post showed what an audit finds on an old paper form. This one shows the other end: a modern online form where the most serious finding is a single broken connection on the first screen, the kind of problem that's easy to miss in review and quick to fix once someone sees it. That is what an initial audit is for.

If you run a public form and want to know what it looks like to someone on a phone or a screen reader, [bring us a service](https://dotmind.org/#contact).

## Sources

- [Delaware Department of Elections: new voter registration (ivote.de.gov)](https://ivote.de.gov/VoterView/registrant/newregistrant)
- [Delaware Department of Elections](https://elections.delaware.gov/)
- [U.S. Web Design System: memorable date](https://designsystem.digital.gov/components/memorable-date/)
- [W3C: Understanding WCAG 2.2 Success Criterion 2.5.8, Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)
- [axe-core rule: form elements must have labels](https://dequeuniversity.com/rules/axe/4.14/label)
- [axe-core rule: color contrast](https://dequeuniversity.com/rules/axe/4.14/color-contrast)
- [U.S. Census Bureau American Community Survey 2024, 1-year estimates, via Census Reporter](https://censusreporter.org/)
