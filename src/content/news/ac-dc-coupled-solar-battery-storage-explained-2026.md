---
title: "AC or DC coupling: how solar and batteries share an electrical connection"
description: "A June 2026 guide to AC and DC coupling in solar-plus-storage, from conversion paths to inverter clipping. Retrospective prepared in December 2026."
date: 2026-06-19
kind: technology
category: storage
region: us
tags: [Technology, Solar plus storage, AC coupling, DC coupling, Inverters, Batteries]
image: /images/news/ac-dc-coupled-solar-battery-storage-explained-2026.jpg
imageAlt: "Conceptual side-by-side cutaway of solar and battery systems: a shared DC path and inverter on one side, separate PV and battery inverters meeting on an AC bus on the other."
imageCredit: "AI-assisted conceptual illustration: solarwo.news; schematic concept, not a construction drawing"
keyPoints:
  - "DC-coupled systems connect solar and storage before a shared grid-facing inverter; AC-coupled systems meet on the alternating-current side through separate inverters."
  - "A suitably designed DC path can store some PV output that would otherwise be clipped by an inverter limit, if the battery has spare charging capacity."
  - "AC coupling is often easier to add to an existing PV system because its inverter can remain in place, subject to interconnection and control requirements."
  - "Converter efficiency alone does not determine the best design; operating profile, battery use, equipment cost and grid rules also matter."
facts:
  - label: "PV output"
    value: "Direct current (DC)"
  - label: "Grid connection"
    value: "Alternating current (AC)"
  - label: "DC coupling"
    value: "Shared grid-facing inverter"
  - label: "AC coupling"
    value: "Separate PV and battery inverters"
  - label: "Clipped PV recovery"
    value: "Possible with suitable DC design and spare battery capacity"
sources:
  - https://www.energy.gov/cmei/systems/articles/solar-plus-storage-101
  - https://www.energy.gov/sites/default/files/2022-09/The%20Roles%20and%20Impacts%20of%20PV-Battery%20Hybrids%20in%20a%20Decarbonized%20U.S.%20Electricity%20Supply.pdf
  - https://www.energy.gov/cmei/systems/solar-integration-inverters-and-grid-services-basics
  - https://www.mdpi.com/1996-1073/14/16/4823
sponsored: false
---

*June 2026 archive context. This retrospective explainer was prepared in December 2026 using material available by June 2026; the date above identifies its editorial period, not its original writing date.*

Solar panels generate direct current (DC), while the electricity grid carries alternating current (AC). A battery stores energy on the DC side of a power conversion system. Where a developer joins the solar and battery systems determines how many converters electricity passes through, what energy can be captured and how the plant connects to the grid. This choice is called **DC coupling** or **AC coupling**.

## Two possible routes through the plant

In a DC-coupled design, PV and battery connect on a DC bus before a shared grid-facing inverter. A battery may have its own bidirectional DC-to-DC converter to manage charging voltage and power. The shared inverter converts energy to AC for export and, if designed and permitted for the purpose, can import grid energy to charge the battery. The detailed topology varies by supplier.

In an AC-coupled design, PV feeds a PV inverter and the battery has a separate bidirectional inverter. Their AC outputs meet at a common bus or point of interconnection. When solar energy is stored, it normally crosses a PV inverter into the AC system and is converted again to DC through the battery power converter. On discharge, it is converted back to AC.

These are descriptions of power paths, not promises of a particular round-trip efficiency. Losses depend on each converter's efficiency at its actual operating power, battery losses, transformer and cable losses, standby consumption and controls. The US [Department of Energy's solar-plus-storage guide](https://www.energy.gov/cmei/systems/articles/solar-plus-storage-101) describes both configurations and the need to examine costs as well as performance.

## What inverter clipping changes

Solar arrays are often sized so their DC rating exceeds the inverter's AC output limit. At bright moments, available PV power may exceed what the inverter can export. The unused portion is called **clipped energy**. In a suitable DC-coupled system, some of that energy can charge the battery before reaching the shared inverter, provided the battery is present, has room and can accept the charging power.

An AC-coupled battery sits beyond the PV inverter and generally cannot recover PV energy that the PV inverter did not convert to AC. That difference is important when oversizing is material. It is less valuable if clipping is rare or if the battery is usually already full when clipping occurs. NREL's analysis of PV-battery hybrids models the potential to use otherwise-clipped PV energy; the size of the benefit depends on the array-to-inverter ratio and battery operation.

Clipping recovery should not be confused with creating additional sunlight. It reallocates available PV energy that the plant could not otherwise export at that moment. And neither topology makes an unconstrained export connection: limits at the shared grid connection still apply.

## Retrofit or integrated new build?

For an existing solar plant, AC coupling often lets a developer add a battery without rebuilding the PV DC wiring or replacing the existing PV inverter. The new battery inverter can operate separately, although controls, protection, meter arrangements and grid approval may still require significant work.

For a new plant, DC coupling can share some grid-facing equipment and place PV and storage behind one inverter. That may reduce some duplication but makes design and controls more integrated. Battery availability, inverter capacity and maintenance scheduling can affect both uses of the shared equipment. The right comparison is the cost and performance of complete operating projects, not the count of boxes in a diagram.

One peer-reviewed engineering study compared converter losses for a specified utility-scale PV and battery example and found a more efficient DC layout in that model. It did not establish that DC coupling wins in every location or commercial arrangement. Differences in charging from the grid, equipment selection, dispatch rules and connection charges can change the project result.

## What to check in a real proposal

Ask the designer to show hourly PV output, inverter clipping, battery state of charge and permitted charging sources. Request separate estimates for PV-to-grid, PV-to-battery-to-grid and grid-to-battery-to-grid conversion paths. The grid agreement should specify whether charging from the network and simultaneous PV export are allowed and how the point of interconnection is metered.

Finally, check the services the battery is expected to provide. A system optimised for moving midday solar into evening hours may be designed differently from one primarily supplying fast grid response. A realistic comparison of AC and DC coupling uses the same solar array, battery, market assumptions and connection limit, then measures energy delivered and lifetime cost under each design.
