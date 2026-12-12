# Lesson 3: how clouds are built, what sits at the edge, and how it is kept safe

## Watch first, then read this

Edge computing against fog computing, which the course blurs and the exam separates: https://www.youtube.com/watch?v=i-w_vO7WY7M

IBM, What is the CIA triad: https://www.youtube.com/watch?v=kPPFNrlN3zo

Internet of Things in 3 minutes, only if the IoT section feels thin: https://www.youtube.com/watch?v=-M74HobvzGA

## What this lesson gets you

You will be able to name the NIST layers and actors, explain cloud pricing, say why the edge exists, and describe what cloud security protects.

## Part one, architecture

A cloud is not one machine. It is a stack: a building of servers, software that makes them rentable, and interfaces customers touch. Drawn flat, it cannot show where a failure happened or who must fix it. Hence the **layered reference architecture**, where each layer has one job and leans on the layer beneath.

The most quoted one is the **NIST reference architecture**, published in September 2011 by the National Institute of Standards and Technology. It says what a cloud service must provide, not how to build one, so vendors build differently and all still comply.

A **reference model** is a shared vocabulary and a checklist of duties, not a blueprint, so two teams can argue about a design without arguing about words.

Three layers stack. The **physical resource layer** is the hardware: servers, disks, switches, the datacenter. The **resource abstraction and control layer** is the software that hides that hardware and hands out pieces on request. The **service layer** is where the provider places the interfaces a customer calls.

Beside the stack sits **service orchestration**, which lets the provider arrange and manage resources across the three layers. It serves the provider, not the customer. Students drop it on top of the stack as if it were a service; it is not.

Five **actors** have a role. The **cloud consumer** uses a service and may be billed. The **cloud provider** acquires and runs infrastructure and delivers services. The **cloud auditor** independently assesses the provider against agreed policy on performance and security. The **cloud broker** eases interaction between consumer and provider. The **cloud carrier** supplies connectivity and transport over its network.

## The three service layers as stacks

Each model is the same stack cut at a different height. What changes is how much you get against how much you run.

**Infrastructure as a service**, IaaS, hands you virtualized hardware and storage: a **virtual machine**, a simulated computer on shared physical hardware, plus disks and networking. You install the operating system and everything above it. Amazon EC2, S3, GoGrid. Highest control, most work.

**Platform as a service**, PaaS, hands you a runtime plus **middleware**, the software between your code and the machine: databases, load balancers, deployment tools. Its **core middleware** manages resources, provisions load balancers and databases, and scales applications. You write business logic only. Google App Engine, Azure, Aneka.

**Software as a service**, SaaS, hands you the finished application over the internet. Salesforce CRM, Google Apps, Clarizen. You configure and use it and never see a server.

Control falls as you climb, and so does work.

**Multi tenancy** means one instance serves many customers, called tenants, with data and configuration kept isolated. The provider builds one copy rather than a thousand and partitions the data inside it.

Multi tenancy is an efficiency argument, not a security argument. One instance means one patch and one set of servers, so cost per customer collapses. The security question it opens is separate: can tenant A reach tenant B's data. That is solved on top, by the hypervisor keeping virtual machines apart and the application checking whose data it reads. Never answer why it is used with the word security. The answer is cost.

## The economics, in plain words

Old IT was **capital expense**, CapEx: buy servers, own them, depreciate them over years. Cloud makes it **operational expense**, OpEx: rent, take a monthly bill, hold no asset. That turns one large irreversible decision into many small reversible ones.

**Elastic cost** follows. You pay for what you use while you use it, so capacity rises for a busy week and falls after. You stop buying for the peak.

The deck gives three pricing models, and they describe how the bill is structured rather than how long you commit. **Tiered** pricing falls in unit price as volume rises. **Per unit** pricing charges for each thing you use, for example per hour per machine or per gigabyte stored. **Subscription** pricing is a flat recurring charge for a period.

You will also meet the industry names for the same idea, arranged by commitment: on demand, reserved and spot. On demand is per unit with no commitment. Reserved trades a year of commitment for a discount. Spot bids for spare capacity and can be reclaimed. If a question quotes the slides, answer tiered, per unit, subscription. If it asks you to reason about cost, the commitment three are what actually move the bill.

Worked example. A server committed to for a full year costs 2000, bought or reserved, before power, cooling, rack space and staff. Renting the same specification on demand for the two weeks you need it costs 0.30 an hour times 336 hours, about 101. You also stop paying when the two weeks end. Committing wins only when the machine is busy nearly all year.

That is architecture and money. The second topic is what happens when the cloud is too far away.

## Part two, the edge

Cloud centric computing assumes data travels to a distant datacenter, is processed, and returns. For a photo that is fine. A twin engine aircraft produces 10 GB of sensor data per second, over 500 TB a day from its engines, and a self driving car produces gigabytes per second. Sending that away fails three ways.

**Latency** is the delay before an answer arrives, and a car deciding to brake cannot wait for a round trip abroad. **Bandwidth** is how much a link carries per second, and the pipe is smaller than the stream. **Disconnection** is losing the link entirely, and an aircraft over an ocean or a machine in a dead zone still has to work.

So move the compute to the data.

**Edge computing** means processing data on or immediately beside the device that produces it, at the edge of the network. The decision happens in the sensor, the camera, the vehicle.

**Fog computing** means an intermediate layer of **fog nodes** inside the local network that preprocess, reduce and analyse data locally and forward only what is necessary. A fog node is an industrial controller, network gateway or connected device in that network.

The difference. Fog sits one hop away in your own network and serves many devices, aggregating and filtering them. Edge sits on the device and serves that one device.

| | Cloud | Fog | Edge |
|---|---|---|---|
| Where compute sits | Central datacenter, far away | Fog nodes inside the local network | On the device or sensor |
| Latency | Highest, a network round trip | Low, one local hop | Lowest, on the spot |
| Typical use | Long term storage, analytics | Aggregating and filtering many devices | Braking decisions, machine vision, safety cutoffs |

Two corrections. Only cloud needs permanent internet access, since fog and edge work offline. And edge is not cheaper: less processing power, more installation and management overhead, so work moves there only when latency forces it.

## IoT, briefly

The **Internet of Things**, IoT, is a network of smart physical objects with sensors, a computation unit, memory, a power source and network connectivity, able to sense, exchange, analyse and respond. The goal is to connect the unconnected. A **connected device** is one such object: it senses through sensors, acts through actuators, and reports upward. Actuators matter as much as sensors.

The three layer view is device, connectivity, cloud.

The **device layer** senses and acts. The **connectivity layer** carries data off the device through a **gateway**, which ensures bidirectional communication between the IoT network and other networks, translating device protocols into HTTP, MQTT, CoAP, XMPP or AMQP. The **cloud layer** stores and processes what arrives, running statistics and machine learning.

Some decks add platforms and analytics as extra layers. That diagram is a picture in the slide and unreadable in the text, so answer with these three.

That is the edge. The third topic is what happens when someone attacks it.

## Part three, security

Start from what can go wrong, not from a list. Your data sits on hardware someone else owns, reached over a public network, managed by software you did not write, behind a password you may have reused. Someone can read it, change it, or stop you reaching it. Security is the controls that make each hard.

**Cloud security** means the policies, controls, practices, tools and technologies that secure cloud applications, storage, networks and infrastructure. Three properties are fundamental, together called the **CIA triad**.

**Confidentiality** means only the sender and intended receiver read a message. It fails when a storage bucket is left open and anyone with the link reads customer records.

**Integrity** means data is not changed in transit. It fails when an attacker edits the amount on a bank transfer between browser and server.

**Availability** means reliable access for authorised parties. It fails when a flood of junk traffic takes a storefront offline on its busiest day.

Three words get confused. Fix each with an example.

A **vulnerability** is the weakness: a flaw, bug, misconfiguration or bad default. A database reachable from the internet with the vendor password still set.

A **threat** is what could exploit it, and it needs an adversary with opportunity or ability. A criminal group scanning for open databases.

A **risk** is the probability of harm costing you something through exposure to a threat. A strong chance the database is copied within the month, costing records and a fine.

Vulnerability is the hole, threat is who walks through it, risk is how likely and how expensive.

**Encryption** defends the first two by turning data into gibberish that only a key reverses. **In transit** means while data moves, so an eavesdropper sees noise instead of your password. **At rest** means while it is stored, so a stolen disk or leaked backup is useless without the key. Encrypting only in transit leaves data readable on the provider's disks; only at rest leaves it readable on the wire. You need both.

**Multi tenancy and isolation** are one situation seen from two sides. Because customers share one platform, isolation holds them apart. The **hypervisor** runs virtual machines and stops one tenant reading another's memory, and storage is partitioned the same way. When isolation fails, the shared platform becomes the attack path, which is why auditors ask first.

Finally, **shared responsibility**. The split moves as you climb. Physical security of the building and the hardware always belongs to the provider. Your data, your identities and who may touch them always belong to you. In IaaS you also own the operating system, network configuration and patching. In PaaS the provider takes runtime and middleware and you keep code and data. In SaaS the provider runs nearly everything and you still own data, users and access decisions. The provider secures the building and the hardware, the customer secures their own data and access. Nobody fixes your open bucket for you.

## Check yourself, answers below

1. Name the five NIST actors.
2. Why is service orchestration not a customer facing service?
3. Which service model leaves you patching an operating system?
4. Is multi tenancy a cost argument or a security argument, and why?
5. Why can a jet engine not rely on cloud centric processing?
6. State the difference between fog and edge in one sentence.
7. A default password on an exposed database: threat, vulnerability or risk?

Answers.

1. Consumer, provider, auditor, broker, carrier.
2. It helps the provider arrange resources across the layers, so it lives inside the provider's operation.
3. IaaS leaves you the operating system. PaaS removes it and gives you a runtime.
4. Cost. One instance and one patch serve every tenant, so cost per customer falls. Keeping tenants apart is a separate problem.
5. It emits 10 GB per second, over 500 TB a day, which exceeds the link and cannot survive the round trip, and it must work while disconnected.
6. Fog is a shared layer of nodes inside the local network; edge is compute on the device.
7. A vulnerability. The threat is whoever exploits it, and the risk is the probability and cost of that happening.
