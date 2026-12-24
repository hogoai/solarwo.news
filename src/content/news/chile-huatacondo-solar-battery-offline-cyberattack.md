---
title: "Cyberattack keeps Chilean solar plant and 312 MWh battery offline for two months"
description: "The 103 MW Huatacondo solar plant and its 98 MW/312 MWh battery in northern Chile have been disconnected from the grid since 27 August after what the grid operator logged as a cyberattack. No restart date has been given."
date: 2026-10-29
kind: news
category: grid
region: global
tags: [Chile, Cybersecurity, Battery storage, Grid, Latin America]
tools: [canadian-solar]
image: /images/news/chile-huatacondo-solar-battery-offline-cyberattack.jpg
imageAlt: "Illustration: a desert solar plant and battery containers in the Atacama, drawn in dark tones, with a broken padlock made of circuit lines above them and a grid status board showing 0% availability since 27 August"
imageCredit: "Illustration: solarwo.news"
keyPoints:
  - "Chile's 103 MW Huatacondo solar plant and its 98 MW/312 MWh battery have been out of service since 27 August 2026."
  - "The National Electric Coordinator lists both as forced disconnections caused by a 'cyberattack on Huatacondo facilities', with 0% availability as of 27 October."
  - "Unlike earlier incidents that hit contractors, analysts say this attack reached the operator's own facility perimeter and blocked dispatch to the grid."
  - "No technical findings, attackers or restart date have been made public."
facts:
  - label: "Plant"
    value: "Huatacondo, Tarapacá, Chile"
  - label: "Capacity"
    value: "103 MW PV + 98 MW/312 MWh BESS"
  - label: "Offline since"
    value: "27 August 2026, 1:10 p.m."
  - label: "Availability"
    value: "0% (report of 27 October)"
  - label: "Battery supplier"
    value: "e-STORAGE (Canadian Solar)"
sources:
  - https://www.pv-magazine.com/2026/10/29/chilean-solar-plant-offline-for-two-months-following-cyberattack/
  - https://www.ess-news.com/2026/10/29/chile-solar-and-battery-system-remain-offline-after-cyberattack/
  - https://www.greenbuildingafrica.co.za/chilean-cyberattack-keeps-103-mw-solar-plant-and-battery-system-offline-raising-alarm-for-south-african-operators/
  - https://solarquarter.com/2026/10/30/cyberattack-forces-103-mw-huatacondo-solar-farm-and-battery-storage-offline-in-chile/
  - https://www.redimin.cl/una-planta-solar-puede-caer-sin-que-toquen-sus-paneles-asi-entran-los-ciberataques
---

A solar plant and a large battery system in the Atacama Desert have been dark for two months, and the reason is not the weather or a broken transformer. According to daily reports from Chile's **National Electric Coordinator (Coordinador Eléctrico Nacional, CEN)**, the **103 MW Huatacondo solar plant** and its **98 MW/312 MWh battery energy storage system (BESS)** in the Tarapacá region have been disconnected from the national grid since **27 August 2026** following a **cyberattack**.

The coordinator's report for **27 October** still listed both facilities as **forced disconnections** with **0% availability**. The cause recorded in the log is a "cyberattack on Huatacondo facilities". No timeline for restarting the plant has been announced.

## What happened

The incident was logged on 27 August at **1:10 p.m.**, when the control center of the plant's operator asked the grid coordinator for a forced disconnection of the solar park and the battery. The nearby Santa Rita substation transformer, which links the plant to the grid, was also affected.

Beyond that, little is known. Neither the owner nor the authorities have said which systems were compromised, whether ransomware was involved or who was behind the attack. On the same day, two thermal power plants in the Coquimbo region reported losing monitoring and remote control, but those incidents were later ruled out as cyberattacks.

## The plant

Huatacondo solar was commissioned in **2019**. The battery is newer: it was developed by AustrianSolar Chile Cuatro SpA, construction started in 2025, **e-STORAGE**, the storage subsidiary of **Canadian Solar**, supplied the battery system, and Tritec-Intervento handled balance-of-plant work. Because the battery was still relatively new, its outage does not represent two months of lost revenue from a long-established operation, but it shows that new storage assets are exposed too.

## Why it matters

Cyberattacks on the power sector are not new, but most of the incidents reported in Chile so far targeted **third-party engineering contractors**. According to Chilean analysts cited by Green Building Africa, the Huatacondo breach hit the **operator's own facility perimeter** and **blocked power dispatch** to the grid. That makes it one of the clearest public cases worldwide of a cyber incident taking a utility-scale solar and storage plant offline for an extended period.

Modern solar and battery plants are highly connected. Inverters, battery management systems, power plant controllers and SCADA systems are monitored and controlled remotely, often by several companies: the owner, the operator, the equipment suppliers and the grid operator. Each connection is a possible entry point. Batteries add a further risk, because their charging and discharging can be controlled within seconds.

Regulators are starting to respond. Europe's NIS2 directive extends cybersecurity duties to more energy companies, and in several countries there is growing debate about remote access to inverters by foreign manufacturers. In the United States, utilities and lawmakers have raised concerns about communication devices found in some imported inverters and batteries.

## Lessons for plant owners

The incident underlines points that security experts have been making for years:

- **Network separation** between plant control systems and office or internet-facing networks.
- **Strict control of remote access**, including by equipment suppliers and O&M contractors.
- **Incident plans** that allow a plant to keep running safely, or restart quickly, in a manual or isolated mode.
- **Regular audits** of firmware and communication links in inverters and battery systems.

## What to watch

- **Restart**: when the plant and battery return to service, and under what security conditions.
- **Investigation**: whether Chilean authorities publish findings on the origin and method of the attack.
- **Rules**: whether Chile tightens cybersecurity requirements for generators connected to the national grid, especially battery systems, which the country is adding at record speed.
