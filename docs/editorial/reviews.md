# Reviews: editorial standard

This document sets the rules for everything published with `kind: review` on this site, and for buyer's guides and comparisons that rate products. It applies in addition to `EDITORIAL.md`, the preset guide (`docs/editorial/<preset>.md`) and `docs/article-template.md`.

Two goals decide every rule below:

1. **Readers can trust the verdict.** Every rating can be traced to a named source or to a method we publish.
2. **The site stays out of legal trouble.** No copied tables, logos or photos, no claims we cannot prove, and no wording that suggests a lab test we did not run.

> This is an editorial standard, not legal advice. Before the first reviews go live, and again before we start our own testing (stage 2), have a German media and competition lawyer check this document and one sample review.

---

## 1. Two stages

| Stage | What we do | What we call it |
|---|---|---|
| **Stage 1 (now)** | We collect and summarise results that independent labs, universities and public bodies have already published, plus manufacturer documents and terms. For software, we also try the product ourselves. | **Review** or **desk review**. Never "test", "Warentest" or "test winner" of our own. |
| **Stage 2 (later)** | Our own measurements in Germany, with a published test protocol. | **Test**, only once the protocol, equipment and independence rules in section 10 are in place. |

German readers understand the word "Warentest" to mean a neutral, objective comparison test carried out by the publisher. Until we run our own tests, we do not use "Test", "Testsieger", "Warentest" or similar words for our own conclusions, in titles, teasers, scores or images. We may report that a product was rated highest *in someone else's test*, with the source and year.

---

## 2. Review types

Every review states its type in the "How we reviewed" box (section 6).

| Type | Basis | Example |
|---|---|---|
| **Desk review** | Published independent test results + datasheets + warranty and contract terms | A home battery based on the HTW Berlin study, the warranty document and the datasheet |
| **Hands-on software review** | We use the software ourselves (trial or demo account) and describe what we did | A PV design program used to plan a real roof |
| **Comparison / buyer's guide** | Several products rated with the same rubric | Home batteries in the 10 kW class |
| **Offer review** | Published prices, contract terms and conditions of a service | Renting versus buying a home solar system |

---

## 3. Evidence: what we may use

### 3.1 Source tiers

| Tier | Sources | How to use them |
|---|---|---|
| **A: Independent tests** | University and lab studies (for example the Stromspeicher-Inspektion of HTW Berlin and aquu; Kiwa PVEL's PV Module Reliability Scorecard; RETC's PV Module Index; Fraunhofer ISE publications), consumer testing organisations (Stiftung Warentest, Öko-Test), certification bodies (TÜV, VDE) | Core of the rating. Always cite institution, edition or year, exact model, and link. |
| **B: Official data** | Bundesnetzagentur (Marktstammdatenregister), EU Safety Gate and other recall databases, grid-code and standards bodies | Safety, compliance and market facts. |
| **C: Manufacturer documents** | Datasheets, manuals, warranty documents, certificates, price lists | Allowed, but always labelled as the manufacturer's figures ("according to the datasheet"). |
| **D: Trade press** | pv magazine, PV Tech, Solarserver and similar | Context and dates only. Never as the only source for a rating. |
| **Not allowed** | Forum posts, anonymous user reviews, affiliate "test" sites, AI-generated comparisons, results paid for by the manufacturer without disclosure | — |

### 3.2 Rules for using test results

- **Name the exact model.** A result applies only to the tested model and configuration (battery size, inverter combination, firmware where stated). Do not transfer results to other sizes or successor models.
- **Use the latest edition.** Before publishing, check whether a newer edition of the study exists. Older results are labelled with their year.
- **Say how the sample was obtained**, if the source states it. Some studies test systems supplied by manufacturers and only a few bought independently; we pass that on.
- **Report ranges and limits.** If a study covers only some manufacturers, say so. Not appearing in a study is not a negative result.
- **Mark what we did not verify.** Manufacturer claims stay manufacturer claims.

---

## 4. Copyright, database rights and trademarks

These rules protect the site from claims. When in doubt, leave it out and link to the source.

### 4.1 Text and figures
- **Facts and individual figures are free to report** with attribution, for example "a System Performance Index of 97% (HTW Berlin / aquu, Stromspeicher-Inspektion 2026)".
- **Quotes:** short, marked as quotes, attributed, at most one per source per article (as in `EDITORIAL.md`). Paraphrase everything else in our own words.
- **No copied tables, rankings or charts.** Do not reproduce a study's results table, ranking list or graphic, not even as a screenshot. If a chart helps, draw our own with a few selected figures and credit it: "Data: [source, year]; chart: solarwo.news".
- **Databases:** do not systematically extract or rebuild a substantial part of someone else's database or list (for example a full "Top Performer" list or a complete ranking from an online comparison tool). Pick the few products the review is about.
- **No hosting of third-party documents.** Link to the original PDF or page; never upload it to our site.
- **Respect terms of use.** If a source requires registration or states terms of use (for example a scorecard that sits behind a sign-up), read the terms before using it and cite only the published key findings.

### 4.2 Logos, seals and images
- **No test seals or institution logos.** Do not show the Stiftung Warentest "test" logo, TÜV or VDE marks, "Top Performer" badges or award logos. Licences for these are granted to manufacturers and retailers for advertising, not to us. Refer to them in words.
- **No manufacturer product photos** unless the press area explicitly allows editorial use; then credit the source in `imageCredit`. Default: our own illustration, as for all covers.
- **Company logos** only as described in `EDITORIAL.md` (official brand kits, directory avatars), never in a way that suggests the company endorses the review.

### 4.3 Names and trademarks
- Product and company names are used only to identify the product.
- No "solarwo recommends" badges for third parties' marketing in stage 1.

---

## 5. Fairness and legal care

German case law accepts critical product comparisons by the press if they are neutral, made with expertise, aimed at objective accuracy and reach conclusions that are defensible. We follow that standard in stage 1 as well.

1. **Neutral:** the same rubric for every product in a category; no product included or left out for commercial reasons.
2. **Factual:** every factual statement can be checked through a link. Keep facts ("the warranty covers 6,000 cycles") separate from our assessment ("this is shorter than most rivals").
3. **Proportionate wording:** criticism stays as strong as the evidence and no stronger. No words like "dangerous", "fraud" or "scam" unless an official source (recall, court ruling, authority) says so, and then quote that source.
4. **Right of reply for critical findings:** before publishing a clearly negative finding about a named product or company, send the manufacturer the specific points and give at least three working days to respond. Note the response, or the lack of one, in the review.
5. **No anonymous product disparagement** in headlines or social posts. Headlines describe; they do not mock.
6. **Corrections:** errors are corrected promptly with a dated italic note, as in `EDITORIAL.md`. Manufacturer complaints are answered in writing and archived.

---

## 6. Required structure of a review

Front matter as in `docs/article-template.md` (`kind: review`, `reviewOf`, `verdict`, `pros`, `cons`), 450–700 words of body, plus:

1. **How we reviewed** (blockquote at the top), always with:
   - review type (desk review, hands-on, comparison, offer review);
   - the sources used, with year/edition;
   - for desk reviews, the sentence: *"We did not measure this product ourselves. This review summarises published independent test results, manufacturer documents and terms, checked on [date]."*;
   - any relationship with the manufacturer (none / advertiser / sample loaned / affiliated).
2. **What it is:** product, version, what is included.
3. **What the evidence says:** results per source, each with institution, year and model.
4. **In practice:** features, warranty and service terms, compatibility.
5. **Pricing:** table with date and source, marked "indicative".
6. **Who it suits / who should look elsewhere.**
7. **Alternatives:** at least two, linked to directory entries where possible.
8. **Bottom line** with the score breakdown (section 7).
9. **Sources** in front matter, primary sources first.

The "At a glance" facts box shows the overall score, the score date and the evidence base (for example "Desk review · HTW 2026 + datasheet").

---

## 7. Scoring

- Scores run from 0 to 10 per criterion, weighted into an overall score with one decimal.
- **Missing data scores "not rated"**, never a guess. If more than a third of the weight is not rated, publish no overall score.
- The overall score is the weighted average of the rated criteria only (the weights of "not rated" criteria are left out), and the review says how many criteria were not rated.
- Rubrics are fixed per category and published in this document. Changes to a rubric apply to all reviews in that category at the next update.
- Price-value is rated against products in the same class on the same date.

### 7.1 Home batteries (solar storage systems)
| Criterion | Weight | Evidence |
|---|---|---|
| Efficiency in independent tests (e.g. System Performance Index, standby consumption) | 30% | Tier A |
| Warranty terms (years, cycles or energy throughput, minimum remaining capacity, what happens if the supplier goes bankrupt) | 20% | Warranty document, tier A analyses |
| Usable capacity versus datasheet | 10% | Tier A |
| Features (backup power, dynamic tariffs, energy management) | 15% | Datasheet, manuals |
| Safety and certification, recalls | 15% | Tier A/B |
| Price-value | 10% | Price lists, dated |

### 7.2 PV modules
| Criterion | Weight | Evidence |
|---|---|---|
| Reliability in independent tests (scorecards, module indexes) for the exact BOM/model family | 30% | Tier A |
| Efficiency, temperature coefficient, bifaciality | 20% | Datasheet, tier A |
| Product and performance warranty (years, annual degradation) | 20% | Warranty document |
| Certification, supply-chain traceability | 10% | Certificates, official sources |
| Availability and service in Europe | 10% | Manufacturer, distributors |
| Price-value | 10% | Dated prices |

### 7.3 Inverters
| Criterion | Weight | Evidence |
|---|---|---|
| Efficiency (independent where available) | 25% | Tier A, datasheet |
| Grid compliance and grid support functions | 20% | Certificates, grid codes |
| Cybersecurity and data handling | 15% | Manufacturer statements, certifications |
| Warranty and service in Europe | 15% | Warranty document |
| Monitoring and software | 15% | Hands-on where possible |
| Price-value | 10% | Dated prices |

### 7.4 Software (hands-on)
| Criterion | Weight |
|---|---|
| Ease of use | 25% |
| Features for the target user | 25% |
| Accuracy and validation (published validations, plausibility of results) | 15% |
| Data export and openness | 10% |
| Price and licence terms | 15% |
| Support, languages, documentation | 10% |

### 7.5 Offers and contracts
| Criterion | Weight |
|---|---|
| Total cost over the contract term, compared with buying | 30% |
| Flexibility (early exit, transfer when selling the house, buy-out) | 20% |
| Transparency of the offer and contract | 20% |
| Warranty, maintenance and service included | 20% |
| Data and software (who owns the data, app quality) | 10% |

---

## 8. Independence and disclosure

- **No payment for reviews.** Manufacturers cannot buy a review, a score or a mention.
- **Advertisers** are reviewed like anyone else; the review states the relationship.
- **Loaned devices and trial accounts** are disclosed; loaned hardware is returned.
- **Affiliate links:** none in stage 1. If introduced later, each link is labelled and never affects the score.
- **Our own or related companies' products** (`affiliated: true`) are not given scores, only described, with the disclosure shown.
- **Sponsored content** is never a review and never carries a score.

---

## 9. Updating

- Every review shows the date it was checked (`updated` when facts change).
- When a new edition of a source study appears, reviews based on it are re-checked within one month: update, or add a note that newer results exist.
- Products that are discontinued stay online with a note.

---

## 10. Stage 2: our own testing (outline)

Before anything we publish is called a test:

1. A **published test protocol** for each category (what is measured, how, with which equipment, conditions and tolerances).
2. **Independent sourcing:** products bought on the open market where possible; supplied samples are marked as such.
3. **Same rules for all:** results are published whether good or bad; manufacturers who pay a testing fee (if that model is used) get no influence on method, result or publication.
4. **Right of reply** before publication of results.
5. **Quality management** aimed at recognised lab practice (for example the structure of ISO/IEC 17025), and calibration records for instruments.
6. **Legal review** of the protocol, the commercial model and any seal or badge licensing before launch.

Commercial use of our own results (paid full reports, licensing a "tested by" mark) is only possible in stage 2 and only under these rules.

---

## 11. Checklist before publishing a review

- [ ] Review type stated; no "test"/"Testsieger" wording for our own conclusions
- [ ] Every rating traceable to a cited source with year and exact model
- [ ] Manufacturer figures labelled as such
- [ ] No copied tables, charts, screenshots, seals or institution logos
- [ ] Own illustration or licensed image with credit
- [ ] Critical findings sent to the manufacturer, response noted
- [ ] Relationship with the manufacturer disclosed
- [ ] Score uses the category rubric; missing data marked "not rated"
- [ ] Prices dated and marked indicative
- [ ] Sources listed, primary sources first; newest edition of each study checked
