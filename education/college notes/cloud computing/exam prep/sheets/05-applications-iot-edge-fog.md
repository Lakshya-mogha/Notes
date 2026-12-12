# W09 to W10: Cloud applications, IoT, edge and fog

## What this covers

Week 9 covers cloud application domains and the case study for each. Week 9 part 1 and week 10 cover IoT fundamentals, architecture and platforms, then edge and fog, which exist because cloud-centric IoT does not scale.

## Definitions you must be able to state

**Cloud applications deck, W09**

- **Scientific and engineering applications**: the class wanting near-infinite compute and storage at sustainable prices, split into HPC, HTC and data-intensive.
- **HPC, High Performance Computing**: compute-intensive work finished in a short period, run on clusters and supercomputers, measured in FLOPS.
- **HTC, High Throughput Computing**: large compute over a long period, such as simulations or statistical analyses, run on grids of heterogeneous resources, measured in jobs completed per month.
- **Data-intensive computing**: work dominated by volume, needing data stored, indexed, accessible and analysed, often also compute-intensive.
- **CRM**: a system managing all of a company's interactions with its customers, spanning marketing, sales, digital commerce and service.
- **Force.com**: the cloud development platform that Salesforce.com is built on.
- **LAMP**: the Linux, Apache, MySQL, PHP stack that forms Facebook's reference stack.
- **Animoto**: the media application example, turning user images, music and clips into rendered video.

**IoT deck, W09 part 1 and W09-W10**

- **IoT**: the network of smart physical objects embedded with sensors, a computation unit, memory, a power source and network connectivity, able to sense, exchange, analyse and respond. Goal: connect the unconnected.
- **IoT Core**: sensors and actuators, microcontrollers, internet connectivity, and the service platform including security.
- **IoT Gateway**: the component ensuring bidirectional communication between IoT networks and other networks.
- **Cloud, as an IoT component**: accepts, accumulates, maintains, stores and processes an application's data.
- **Analytics, as an IoT component**: conversion and analysis of data producing recommendations and future decisions.
- **IoT architecture**: the graphical structure of an IoT solution, using 3 or 4 layers, IoT-WF, oneM2M and similar.
- **Cloud-centric IoT, also CIoT**: the dominant model where all sensed data travels to the cloud and control signals travel back.
- **IoT platform**: middleware letting an end user interact with smart objects seamlessly, handling discovery, connectivity, configuration, patch updates and data for millions of devices.
- **AEP**: IoT Application Enablement Platform, meaning full-stack tools to build, deploy and manage IoT applications, typically delivered as SaaS.
- **DMP**: IoT Device Management Platform, meaning provisioning, authenticating, health-monitoring and OTA-updating devices.
- **Fog computing**: an intermediate layer of fog nodes inside the LAN that preprocess, reduce and analyse data locally, forwarding only what is necessary upward.
- **Fog node**: an industrial controller, network gateway or connected device sitting in the local network.
- **Edge computing**: processing data directly on or near the device that generates it, at the edge of the network.

## Formulas and numbers

- FLOPS scale: Tera = 10^12, Peta = 10^15 floating point operations per second.
- HTC metric: jobs completed per month. HPC metric: FLOPS.
- Jet engine: thousands of sensors, 10 GB of data per second. A twin-engine aircraft flying 8 hours a day produces over 500 TB daily, from the engines alone.
- Self-driving car: gigabytes per second.
- Satellite remote sensing: hundreds of gigabytes of raw images.
- Facebook: more than 3 billion active users.
- IoT history: Coca-Cola vending machine early 1980s, John Romkey's internet toaster 1990, Cambridge coffee pot camera 1991, term coined by Kevin Ashton 1999, takeoff 2010/2011, mass market 2013-14. WWW 1989.
- No capacity or cost formulas appear in these three decks.

## Comparisons and traps

| Feature | Cloud | Fog | Edge |
|---|---|---|---|
| Data processing location | Central cloud server | Fog nodes in LAN | On the device or sensor itself |
| Processing power and storage | High | Medium | Low |
| Internet connectivity | Needs 24/7 access | Not required | Not required |
| Data security | Less secured, all data enters cloud | Secured, distributed among fog nodes in LAN | Highly secure, data stays on device |
| Installation and management | Easy and cost-efficient | More overhead and cost | More overhead and cost |

| Cloud-centric IoT layer | Job |
|---|---|
| Smart device layer | Sensing at the device |
| Connectivity layer | Gateway to cloud transport, using HTTP, MQTT, CoAP, XMPP, AMQP |
| Cloud layer | Storage and processing of sensed data, statistical and ML/DL analysis |

| Trap | Correct reading |
|---|---|
| Fog is a synonym for edge | No. Fog is an intermediate LAN layer, edge is on or at the device |
| Edge needs internet | No. Neither fog nor edge requires 24/7 connectivity, only cloud does |
| Cloud is the most secure | No. Cloud is least secure here because all data leaves the premises |
| Edge is cheap | No. Edge has more overhead and cost than cloud, and less processing power |
| IoT is only sensors | No. Core needs sensors and actuators, gateway, cloud, analytics, UI |
| HPC vs HTC | HPC is short bursts, HTC is long duration throughput |
| AEP vs DMP | AEP is full application lifecycle, DMP is device lifecycle only |

## Twenty likely questions

1. Which metric evaluates HPC performance? Answer: FLOPS, because HPC is judged on floating point operations per second.
2. Which is NOT a scientific and engineering application type? Answer: CRM, which belongs to business applications.
3. HTC is best described as? Answer: large compute over a long period, measured in jobs per month.
4. Which application uses grids of heterogeneous resources? Answer: HTC, per the deck.
5. Salesforce.com runs on which platform? Answer: Force.com.
6. Which is NOT part of the LAMP stack? Answer: Python, since LAMP is Linux, Apache, MySQL, PHP.
7. Satellite image processing uses middleware named? Answer: Aneka, cited at the PaaS level.
8. Which cloud benefit is stressed for ECG analysis? Answer: elasticity and low CapEx with remote monitoring.
9. Who coined the term Internet of Things? Answer: Kevin Ashton, 1999, MIT Auto-ID Center.
10. Which is NOT a component of IoT Core? Answer: the analytics dashboard, which is a separate component.
11. What does an IoT gateway do? Answer: bidirectional communication between IoT networks and other networks.
12. Which protocol is NOT listed for gateway to cloud exchange? Answer: SMTP, the listed set is HTTP, MQTT, CoAP, XMPP, AMQP.
13. Which layer of cloud-centric IoT does the storage and processing? Answer: the cloud layer.
14. Why does cloud-centric IoT fail for a jet engine? Answer: 10 GB per second cannot be shipped and returned within latency limits.
15. Fog nodes are located where? Answer: within the LAN, as controllers, gateways and connected devices.
16. Which is NOT a fog node example? Answer: a hyperscale data centre, which is the cloud tier.
17. Edge computing is best for? Answer: autonomous vehicles, where real-time decisions are critical.
18. Which model requires 24/7 internet access? Answer: cloud only.
19. Which is a stated disadvantage of edge computing? Answer: low processing power, plus cost and complexity.
20. AEP is usually delivered as? Answer: SaaS, covering device control to visualisation.

## If you only remember five things

1. Cloud applications split into scientific, business and consumer, and each case study names a real product.
2. IoT is smart physical objects with sensing, compute, memory, power and connectivity, plus gateway, cloud, analytics and UI around them.
3. Cloud-centric IoT sends everything to the cloud, which costs bandwidth, latency and privacy.
4. Fog sits in the LAN, edge sits on the device, cloud sits far away, and only cloud needs permanent connectivity.
5. Security and processing power run opposite to distance, so edge is most secure and least powerful.
