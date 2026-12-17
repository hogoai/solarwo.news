---
title: "Grid-forming inverters: how batteries are learning to hold the grid steady"
description: "As coal and gas plants close, the grid loses the spinning machines that kept it stable. Grid-forming inverters let batteries and solar plants take over that job. How they work and where they are becoming mandatory."
date: 2026-12-15
kind: technology
category: grid
region: global
tags: [Technology, Inverters, Grid-forming, Grid stability, Battery storage, SMA, Huawei]
tools: [sma, huawei-digital-power, sungrow]
image: /images/news/grid-forming-inverters-explained-2026.jpg
imageAlt: "Illustration: a conductor's baton made of an inverter leading a wavy sine curve, with a steady wave on the grid-forming side and a jittery, following wave on the other side, over a battery storage yard"
imageCredit: "Illustration: solarwo.news"
keyPoints:
  - "Most inverters today are grid-following: they need a stable grid voltage to lock onto. Grid-forming inverters create their own voltage and frequency, like a power station's generator."
  - "They can provide synthetic inertia and short-circuit current, the stabilising services that spinning turbines in coal and gas plants used to deliver."
  - "Scotland's Blackhillock battery, built with SMA grid-forming inverters, became one of the first in the world to sell these stability services commercially in 2025."
  - "Rules are tightening: Texas requires grid-forming for new storage from April 2026, Portugal from October 2026 for large batteries, and an EU grid code update would cover new plants above 1 MW."
facts:
  - label: "Technology readiness"
    value: "TRL 8 of 9 (Idaho National Laboratory)"
  - label: "Portugal"
    value: "Mandatory for BESS >45 MW since 23 Oct 2026"
  - label: "Texas (ERCOT)"
    value: "Required for new storage from 1 Apr 2026"
  - label: "EU proposal"
    value: "Grid-forming for new plants >1 MW (NC RfG 2.0)"
  - label: "Flagship project"
    value: "Blackhillock, Scotland: 200 MW/400 MWh phase 1"
sources:
  - https://gridtechpedia.inl.gov/?p=26928
  - https://pv-magazine-usa.com/2026/10/15/grid-inertia-is-the-new-reliability/
  - https://www.energy-storage.news/portugal-makes-grid-forming-mandatory-for-large-scale-bess-and-launches-1gw-tender/
  - https://taiyangnews.info/storage/portugal-mandates-grid-forming-batteries-grid-stability
  - https://www.ess-news.com/2026/10/26/portugal-makes-grid-forming-mandatory-for-large-battery-storage-plants/
  - https://www.ess-news.com/2025/11/12/europe-moves-to-mandate-grid-forming-capability-for-new-storage-over-1-mw/
  - https://www.pv-magazine-australia.com/2026/05/13/grid-forming-tech-on-centre-stage-as-search-for-system-resilience-steps-up/
  - https://www.sma.de/en/newsroom/news-details/sma-solution-secures-grid-stability-in-europes-largest-battery-system
  - https://spectrum.ieee.org/grid-scale-battery-scotland
  - https://www.neso.energy/news/why-grid-forming-important
  - https://www.pv-tech.org/indias-cea-proposes-mandatory-storage-for-new-solar-wind-projects/
  - https://www.ees-europe.com/news/resilient-grids
---

The power grid runs on a rhythm: 50 hertz in Europe and China, 60 in North America. For a century that rhythm was kept by huge spinning turbines in coal, gas, nuclear and hydro plants. Solar panels and batteries have no spinning parts; they connect through **inverters**, power electronics that turn direct current into alternating current. As more of the grid runs through inverters, a new kind, the **grid-forming inverter**, is becoming essential for keeping it stable.

## Following versus forming

Almost all solar and battery inverters installed so far are **grid-following**. They measure the voltage and frequency that the grid already provides and inject current in step with it. That works well as long as something else, usually a large power plant, sets a strong, stable voltage. If the grid becomes weak or disturbed, a grid-following inverter can lose its reference and disconnect, just when support is most needed.

A **grid-forming** inverter works the other way round. Its control software behaves like a synchronous generator: it creates its own voltage waveform and frequency and adjusts its power output to hold them steady. Several grid-forming inverters can share load among themselves, and they can keep part of the grid running even if it is cut off from the rest.

## What they do for the grid

Spinning turbines provide stability services that operators long took for granted:

- **Inertia.** The stored rotational energy of heavy turbines slows down how fast frequency can change after a sudden loss of a power plant. Grid-forming inverters can mimic this with **synthetic inertia**, responding within milliseconds.
- **Short-circuit current.** During faults, generators push strong currents that help protection systems work and keep voltage from collapsing. Grid-forming inverters can supply part of this.
- **Black start and islanding.** They can help restart or run a section of the grid after a blackout.

Batteries are the natural home for grid-forming controls, because they have stored energy to back up their response. Idaho National Laboratory rates the technology at readiness level 8 out of 9: commercially available in battery systems, though less common in solar plants.

## The Scottish test case

Great Britain moved early. Its system operator buys stability services in competitive tenders and has set grid-forming specifications in its Grid Code (GC0137). In northeast Scotland, where wind power is plentiful but conventional plants have closed, **Zenobē's Blackhillock** battery started commercial operation in 2025. Its 200 MW/400 MWh first phase was built by Wärtsilä with 62 **SMA** medium-voltage power stations equipped with grid-forming inverters, and it supplies inertia and short-circuit level to the transmission grid. Zenobē estimated that Blackhillock alone would save consumers about £309 million over 15 years.

## Where it is becoming mandatory

What began as a paid service is turning into a connection requirement:

- **Texas:** ERCOT requires grid-forming capability, which it calls advanced grid support, from new battery storage with interconnection agreements signed from 1 April 2026, and in May 2026 offered a one-off incentive for existing batteries to upgrade.
- **Portugal:** Since 23 October 2026, new batteries above 45 MW connected to the transmission grid must run in grid-forming mode and provide synthetic inertia; plants of 10 to 45 MW face specific terms.
- **European Union:** A 2025 technical report by grid operators' association ENTSO-E prepared binding grid-forming obligations for new storage and renewable plants above 1 MW in the revised network code for generators.
- **Germany and India:** German transmission operators began buying inertia in January 2026, and India's Central Electricity Authority has proposed grid-forming controls for all battery power conversion systems from 2027.

## The trade-offs

Grid-forming capability is not free. Inverters need headroom in current and energy to respond to disturbances, which can mean oversizing. Each grid code defines the behaviour differently, so manufacturers must test and certify for each market, and grid operators need detailed models to study how many inverter-based plants interact. Major inverter makers, including SMA, Sungrow and Huawei, now sell grid-forming products for large batteries, and Huawei's 506 kW grid-forming string inverter won an award at The smarter E Europe in 2026.

## What it means for developers

For battery projects starting design today, grid-forming capability should be treated as standard, not optional: it is increasingly required to connect, and it opens extra revenue from stability services where markets pay for them. Developers should check which grid code version applies, whether the inverter has proven compliance, and how stability services affect warranties and battery cycling.
