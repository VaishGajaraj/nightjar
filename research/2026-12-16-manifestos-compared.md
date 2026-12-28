# Manifestos of defense-tech, intelligence and open-source investigation groups

Research date: 2026-12-16. Every quote below was returned as verbatim text by a page fetch of the URL given. Quotes are kept under 25 words. The fetch tool summarises pages through a small model, so re-check any quote against the live page before it goes into anything public.

Labels used for factual claims:

- **confirmed**: read on the primary page (the organisation's own page, or for a third-party fact, the official source named).
- **likely**: reported by secondary sources that agree, but not read on the primary page.
- **unverified**: asserted somewhere, not checked.

Where a manifesto makes a claim, "confirmed" means confirmed that the document says it. Whether the claim is true is labelled separately where it was checked.

---

## American Intelligence Corporation (AIC): basic facts

All from its own pages unless noted.

- Tagline: "AI infrastructure for systems integration" (confirmed, homepage).
- Self-description: "The American Intelligence Corporation builds artificial intelligence technologies for the United States of America." (confirmed, homepage)
- Location: New York, NY dateline (confirmed, press releases).
- CEO: Hamzah Daud (confirmed, manifesto byline and FedRAMP release). Founders are not named on the pages read.
- Incorporation: date not stated. The Tradewinds release says the platform was submitted "two months after incorporation" (confirmed); the manifesto says Tradewinds selection came under three months after incorporation (confirmed).
- News items (confirmed, /news): 23 Jul 2026 Tradewinds "Awardable" status; 14 Sep 2026 FedRAMP High (Class D) via Second Front's Game Warden, achieved "under 60 days" while pre-seed; 19 Nov 2026 open-sourced 18,685 STEP AP242 CAD models of public military-spec submarine parts (tdp.americanintelligence.com, not fetched); 27 Nov 2026 Iron Bank supply-chain findings.

---

## The manifestos

### 1. American Intelligence Corporation: "Manifesto"

- **URL:** https://www.americanintelligence.com/manifesto
- **Date:** none shown. The text says the author "landed" on the idea in March 2026, so written in or after March 2026 (likely).
- **Author:** Hamzah Daud, CEO (confirmed).
- **Subtitle:** "On proceduralism and technological straightjackets in the American military and industrial base" (confirmed).
- **Thesis (their words):** the aim is to make integrating, modernising and automating the nation's "systems as easy, fast, and secure as possible." Closing line: "It's time to modernize America's systems." (confirmed)
- **Structure:** one continuous essay of about 1,600 words, no subheadings. Its movement: opens on Pearl Harbor at dawn, 8 December 1941 ("the Pacific Fleet rests on the seabed of Pearl Harbor"); WWII production; postwar slowdown and regulation; failed software and integrator projects; the founder's question; the technical approach; team and milestones; "We're hiring." (confirmed)
- **Voice:** "we" is the company and its "small, elite team"; the CEO switches to "I" for the founding story. Urgent, patriotic, combative toward regulators, legacy vendors and systems integrators. Short punch lines such as "That's insane." (confirmed)
- **Kinds of claims:**
  - Historical-factual: WWII output (a bomber every 63 minutes, three Liberty ships every two days, 37,000 medium tanks to allies); Nautilus built in about three years from an August 1951 contract (confirmed the essay says these; truth not checked, unverified).
  - Institutional-factual: "The Code of Federal Regulations has ballooned eightfold since 1960." (essay confirmed; truth unverified). Marine Corps has 17 manpower systems, Navy more than 250 logistics systems (essay confirmed; truth unverified). VA processed 204,000 overseas medical claims worth $128.3M in FY2024 with 33 manual steps (essay confirmed; truth unverified).
  - DCHRMS: "scoped as a one-year, $36 million effort", reaching $316M after eight years and cancelled (essay confirmed). **Checked against DoD:** a DoD article dated 21 March 2025 says DCHRMS was expected to take a year "at a cost of $36 million", started in 2018 and ran "$280 million over budget" before being cut ($36M + $280M = $316M). **Claim confirmed.**
  - Comparative: one Chinese shipbuilder exceeds all US tonnage built since WWII, per year (essay confirmed; truth unverified).
  - Product-predictive: integration "in an afternoon", data reconciled at runtime, no ETL or migration; says it has solved AI's non-determinism and cost problems and will share details with customers (essay confirmed; truth unverified, no public evidence).
  - Moral: modest. The moral weight comes from readiness and national survival, not ethics of use.
- **Evidence cited:** the historical and government figures carry no citations on the page. The only links are to the company's own FedRAMP and Tradewinds releases (confirmed).
- **Commits to:** "quiet, useful AI infrastructure that simply works"; connect systems "as they exist today"; hiring (confirmed).
- **Refuses:** nothing explicit. Implicitly rejects custom per-customer engineering and traditional integrators (likely reading).

**AIC's published finding, for contrast with its manifesto** (https://www.americanintelligence.com/news/iron-bank-supply-chain-findings, 27 Nov 2026, no individual byline):

- Says 22 Iron Bank images depend on code from four Section 1260H companies (Alibaba 19, Tencent 8, Huawei 4, Baidu 3); 16 depend on versions with CISA known-exploited flaws; 40 run past-end-of-life software; 1,616 hardening manifests read (claims confirmed on page; truth unverified).
- Sources named: Iron Bank manifests on repo1.dso.mil, GitHub and deps.dev, OSV, CISA KEV (30 Oct 2026), 91 FR 35189 (10 Jun 2026) for the 1260H list, endoflife.date, all read 1 Nov 2026 (confirmed).
- Method: "an agent swarm" across six systems (confirmed). The company "is not publishing its exact methodology at this time", sharing with government on request (confirmed). No dataset or code linked.
- Reuters (via GV Wire, 10 Dec 2026): Air Force restricted Platform One per two people familiar; Reuters "could not confirm" the restriction was due to the code; AIC declined to comment; DoD described "planned, highly coordinated upgrades" (confirmed on the syndicated page; the cause is unverified).

### 2. Palantir: 22-point post and *The Technological Republic*

- **URLs:** the post is https://x.com/PalantirTech/status/2045574398573453312 (**unreachable**: X blocks fetching). Read instead: the publisher's sample of the book (cdn.penguin.co.uk, primary text) and press coverage (TechCrunch, Fortune, Gizmodo, Al Jazeera, Torre).
- **Date:** posted Saturday 18 April 2026 (TechCrunch, confirmed there; Gizmodo's text says Sunday while the embed shows 18 April, so minor conflict). Book: 2025 (Crown / Bodley Head) (confirmed, sample).
- **Thesis (their words):** "Silicon Valley owes a moral debt to the country that made its rise possible." (point 1, via Gizmodo) The book's preface: "the software industry should rebuild its relationship with government." (confirmed, publisher sample)
- **Structure:** post opens "Because we get asked a lot." then 22 numbered points (likely, via Gizmodo and Fortune; full text not read). Book: four parts, 18 chapters, from "Lost Valley" to "An Aesthetic Point of View" (confirmed, sample).
- **Voice:** "we" is Palantir speaking for a civilisational "West"; declarative, polemical, aphoristic ("free email is not enough", via TechCrunch).
- **Kinds of claims:** mostly moral and predictive. Predictive: "the atomic age is ending" (TechCrunch quote); hard power "will be built on software" (Torre quote). Moral-cultural: some cultures "middling, and worse, regressive and harmful" (Fortune quote); against "a vacant and hollow pluralism" (TechCrunch quote). Policy: conscription; undoing "the postwar neutering of Germany and Japan" (Torre quote). All **likely** (several outlets agree; primary post not read).
- **Evidence cited:** none visible in the quoted points (likely). The book has its own apparatus, not checked.
- **Commits to:** an "affirmative obligation to participate in the defense of the nation" (book preface, confirmed). On AI weapons: adversaries "will not pause to indulge in theatrical debates" (Fortune/TechCrunch), i.e. the question is who builds them, not whether (likely).
- **Refuses:** nothing found.

### 3. Anduril: "Rebooting the Arsenal of Democracy: Anduril Mission Document"

- **URL:** https://blog.anduril.com/rebooting-the-arsenal-of-democracy-anduril-mission-document-67fdbf442799 (Anduril's Medium blog). Companion op-ed by co-founder Trae Stephens: https://warontherocks.com/rebooting-the-arsenal-of-democracy/
- **Date:** 6 June 2022 (confirmed, both pages).
- **Thesis (their words):** "Only superior military technology can credibly deter war." and "We need a new breed of defense technology companies to reboot the arsenal of democracy." (confirmed)
- **Structure:** about 7,000 words plus roughly 35 numbered references. Opens with a six-sentence "What We Believe" creed, then Introduction; How Did We Get Here? (The Golden Years; A New Regime); The Defense Industry Today; The Rise of Software; A New Model; The Government Response; Call to Action; References (confirmed).
- **Voice:** corporate "we" that widens to "America and its allies"; confident, historical sweep, sardonic toward incumbents ("one of the world's last bastions of central planning", attributed to Rumsfeld) (confirmed).
- **Kinds of claims:** factual-historical (Pentagon lost about 20,500 suppliers 2000-2018; DoD about 36% of world R&D in 1960; about 90% of major systems cost at least twice estimates; nearly two-thirds of major contracts single-bidder) and predictive (tech lead "in jeopardy") (document confirmed). Principles: outpace the threat, build to mission not spec, software first, control budgets through competition (confirmed).
- **Evidence cited:** the most of any company here: footnoted references for many numbers. Some unfootnoted: F-35 at $1.6T, floppy disks until 2019, top ten firms over 80% of revenue, Tesla AI comparison (confirmed unfootnoted in the document; truth unverified). One possible mismatch: the supplier-loss figure cites a shipbuilding article (as read).
- **Commits to:** being one of many new companies, not the only one; continued advocacy for acquisition reform; a call to engineers: "There is no secret government silo of advanced technology that will save us if war breaks out — you must build it." (confirmed)
- **Refuses:** nothing. It concedes "there is no reason in a liberal democracy that one should be forced to work on things that one finds objectionable." (confirmed)

### 4. Helsing: Company page

- **URL:** https://helsing.ai/en/company
- **Date:** none shown (site copyright 2026).
- **Thesis (their words):** "We founded Helsing to help protect our democratic values and open societies." (confirmed)
- **Structure:** about 500 words; mission block plus an Ethics section with five subheads: Our responsibility; Ethics at the core; Navigating the ethical landscape; Our opportunity; A joint effort (confirmed).
- **Voice:** earnest, civic-duty "we"; asserts defence "has become a software problem" (confirmed).
- **Kinds of claims:** normative (democracies need AI to deter); self-description ("software-native", has "earned the trust" of its governments); a nuanced point that human-in-the-loop effectiveness depends on cognitive load and fatigue (confirmed).
- **Evidence cited:** none quantitative; "significant contracts" unnamed (confirmed).
- **Commits to:** selecting customers by "quantitative and qualitative guidelines" for democracies via "transparent and standardised" processes; technology that is "understandable, transparent and auditable"; giving "sovereign democracies control" over ethical trade-offs; ethics workshops and ethics questions in hiring (confirmed).
- **Refuses:** no named excluded customer or use; the customer guidelines themselves are not published (confirmed).

### 5. Bellingcat: Who We Are, and Editorial Standards & Practices (contrast: open-source investigation)

- **URLs:** https://www.bellingcat.com/about/who-we-are ; https://bellingcat.com/about/editorial-standards-practices
- **Dates:** Who We Are last modified 18 June 2026; Standards last updated 24 February 2026 (page metadata, confirmed).
- **Thesis (their words):** "We design and share verifiable methods of ethical digital investigation." (confirmed)
- **Structure:** About page is four short paragraphs. The standards page has 14 sections from "Who We Are and What We Do" to "Generative AI" (confirmed).
- **Voice:** institutional; third person then "we"; low drama.
- **Kinds of claims:** track record (founded 2014; MH17, police violence in Colombia, wildlife trade in the UAE; cited by courts and investigative missions; 30+ staff in 20+ countries) (confirmed the page says it; court citations asserted without specifics).
- **Evidence cited:** little on the About page itself; the work is the evidence.
- **Commits to:** "We will always seek to be open about the methods and tools we use as well as the sources of our information." Corrections "clearly noted at the bottom of articles". Researchers "must not go beyond what is reasonably required to obtain evidence of suspected wrongdoing." (confirmed)
- **Refuses:** generative AI for article copy, images or video; plagiarism; partners whose standards fall below its own (confirmed).

### 6. Khthon: About and Methodology (contrast: humanitarian OSINT/SATINT)

- **URLs:** https://khthon.org/about/ ; https://khthon.org/methodology/
- **Date:** About published 6 May 2026, modified 9 July 2026 (confirmed). Methodology has a version history section (confirmed).
- **Thesis (their words):** "Locating, analysing, and reporting mass graves and war crimes in hidden conflicts around the world." (confirmed)
- **Structure:** About: 18+ content gate, identity, four principles (neutrality, impartiality, independence, dignity), team, press, FAQ. Methodology: 14 sections by intelligence discipline (OSINT, GEOINT/SATINT, HUMINT, SOCMINT, AI/ML), verification, limitations, legal admissibility, data acquisition, four case studies, version history (confirmed).
- **Voice:** mission-driven "we", emotive in the About page (a record "that might otherwise vanish into silence"), technical and sober in the Methodology (confirmed).
- **Kinds of claims:** institutional (formed 2022; over 100 contributors; founder Sam McKnight) and method claims (confirmed the page says it).
- **Evidence cited:** names its data sources (Sentinel-1 and -2, Landsat, MODIS, Maxar, Planet, court records, HRW, Amnesty, UN OHCHR and others) (confirmed).
- **Commits to:** two independent sources before an OSINT claim is established; SHA-256 hashing and chain of custody; public dated corrections; a four-level confidence scale (Confirmed / Probable / Possible / Preliminary-Unverified); "We do not publish unverified testimony as fact."; "Uncertainty is not a weakness to be concealed." (confirmed)
- **Refuses:** hacked material, scraping that bypasses access controls, promising anonymity it cannot keep; graphic images of remains without substantive justification; its Mass Grave Detector is "a screening and prioritisation tool, not a determination system." (confirmed)
- **Gap:** funding sources not described on the About page (confirmed absence on that page).

### Forensic Architecture: not read

https://forensic-architecture.org returned only a "requires JavaScript" stub to the fetch tool, and the host is blocked from the shell here. No claims about its mission are made in this file.

---

## Comparison

### What makes these documents work

1. **An opening scene, not a definition.** AIC opens on the sunk fleet at Pearl Harbor; Anduril on 1960s weapons stability; Palantir on a debt Silicon Valley "owes". Each starts with a story of loss and decline before it says what the company does.
2. **A one-line creed that can be quoted alone.** "Only superior military technology can credibly deter war." "Silicon Valley owes a moral debt..." "Locating, analysing, and reporting mass graves..." The best ones survive being screenshotted.
3. **A named villain.** Incumbent primes and cost-plus contracts (Anduril), integrators and regulation (AIC), a "hollow pluralism" and engineers who sit out defence (Palantir). The NGOs name no villain; their adversary is unverified claims.
4. **A call to a specific reader.** Anduril and AIC end by recruiting engineers ("you must build it"; "We're hiring."). The manifesto is a hiring document.
5. **Proof of motion.** AIC lists FedRAMP in under 60 days and Tradewinds within three months. Bellingcat lists MH17. Khthon lists case studies. A thesis with a receipt reads stronger than a thesis alone.

### Common moves

- WWII and the "arsenal of democracy" as the reference period (AIC, Anduril).
- China as the pacing comparison (AIC's shipbuilding line; Anduril's 16 years vs under seven).
- Software as the new hard power (Palantir, Anduril, Helsing's "software problem").
- "We" sliding from the company to the nation. The defense companies speak as if for America or the West; the NGOs speak only for themselves.

### Where they overclaim or rely on assertion

- **Unsourced numbers.** AIC cites none of its historical or government figures on the page; one checked (DCHRMS) holds up against a DoD article, the rest are unverified. Anduril footnotes most but not all, and at least one footnote looks mismatched.
- **Product claims presented as settled.** AIC says integration takes "an afternoon" and that AI's non-determinism and cost are solved, with details shared only with customers. No public evidence was found.
- **Method withheld for the headline finding.** AIC's Iron Bank finding names its public datasets but withholds its method, so nobody outside can reproduce the 22-image figure. Bellingcat and Khthon both commit to the opposite.
- **Moral and predictive claims without evidence.** Palantir's points ("the atomic age is ending", cultures "regressive and harmful") are assertions; nothing in the quoted points cites data.
- **Ethics without teeth.** Helsing commits to customer guidelines for democracies but does not publish them or name an exclusion. None of the three US defense documents states a refusal.
- **NGOs are not immune.** Khthon's About page uses emotive language and does not state its funding. Bellingcat's "cited by several courts" is asserted without naming them on that page.

---

## Sources (read)

- https://www.americanintelligence.com/
- https://www.americanintelligence.com/manifesto
- https://www.americanintelligence.com/news
- https://www.americanintelligence.com/fedramp-high
- https://www.americanintelligence.com/tradewinds
- https://www.americanintelligence.com/news/iron-bank-supply-chain-findings
- https://www.americanintelligence.com/news/modernizing-submarine-specifications
- https://gvwire.com/2026/12/10/us-air-force-restricts-software-delivery-platform-after-chinese-code-discovery-sources-say/ (Reuters syndication)
- https://www.jbsa.mil/News/News/Article/4130744/dod-to-cut-580-million-in-spending
- https://fortune.com/2026/04/22/palantir-alex-karp-mini-manifesto-national-security-defense-tech-ai/
- https://techcrunch.com/2026/04/19/palantir-posts-mini-manifesto-denouncing-regressive-and-harmful-cultures/
- https://gizmodo.com/palantir-posts-very-long-x-post-denouncing-vacant-and-hollow-pluralism-2000748318
- https://aljazeera.com/news/2026/4/21/technofacism-why-palantirs-pro-west-manifesto-has-critics-alarmed
- https://torre.news/whats-in-palantirs-technofascist-manifesto
- https://cdn.penguin.co.uk/dam-assets/books/9781847928528/9781847928528-sample.pdf
- https://www.realclearpolitics.com/articles/2025/02/16/palantir_technology_and_american_republic_152368.html (review by Peter Berkowitz; not Palantir's text)
- https://blog.anduril.com/rebooting-the-arsenal-of-democracy-anduril-mission-document-67fdbf442799
- https://warontherocks.com/rebooting-the-arsenal-of-democracy/
- https://acquisitiontalk.com/2022/06/anduril-releases-mission-document-rebooting-the-arsenal-of-democracy/
- https://www.anduril.com/llms.txt (page list only; first 100,000 characters read)
- https://helsing.ai/en/company
- https://www.bellingcat.com/about/who-we-are
- https://bellingcat.com/about/editorial-standards-practices
- https://khthon.org/about/
- https://khthon.org/methodology/

## Unreachable

- https://x.com/PalantirTech/status/2045574398573453312 (robots disallowed; the 22 points were read only as quoted by the press)
- https://forensic-architecture.org/project/ (fetch returned only a JavaScript-required stub)
- https://forensic-architecture.org/about/agency (host blocked by this session's network settings)
- tdp.americanintelligence.com (named on AIC's page; not fetched)
- Anduril's own mission page on anduril.com (listed by title in llms.txt, but no URL was given and it was not fetched)
