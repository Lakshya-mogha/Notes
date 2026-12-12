# W07 to W08: Cloud architectures

## What this covers

The deck builds a layered view of cloud architecture, then the NIST reference architecture and its five actors. It continues with IaaS, PaaS and SaaS reference models, four cloud types, economics and pricing, and architectural challenges.

## Definitions you must be able to state

- **Cloud computing**: a utility oriented, Internet centric way of delivering IT services on demand.
- **Datacenter**: the physical facility that houses IT infrastructure and the data of its applications.
- **Cluster**: a logical group of interconnected computers working as one system under one IP address.
- **XaaS**: everything as a service, the acronym for the cloud vision.
- **Primary enablers**: the Internet and Web, distributed systems, virtualization, service oriented architecture, utility oriented computing.
- **Layered view**: the cloud stack from hardware appliances up to software systems, built on a datacenter.
- **Pure IaaS, Pure PaaS, Pure SaaS**: labels for the unmixed form of each service layer in the stack.
- **Adaptive management** and **autonomic cloud economy**: the two cross cutting layers beside the service stack.
- **NIST reference architecture**: a neutral model of September 2011 stating what services must provide, not how to build them.
- **Service orchestration**: composition of components supporting the provider in arranging and managing resources.
- **Physical resource layer**: the layer housing all physical computing resources.
- **Resource abstraction and control layer**: the layer where software abstracts physical resources.
- **Service layer**: the layer where the provider places interfaces for consumers.
- **Cloud consumer**: the actor that uses a service and may be billed.
- **Cloud provider**: the actor that acquires and manages infrastructure and delivers services.
- **Cloud auditor**: the actor that independently assesses compliance with agreed policy on performance and security.
- **Cloud broker**: the actor that eases interaction between consumers and providers.
- **Cloud carrier**: the actor that supplies connectivity and transport over its network.
- **IaaS**: the model giving virtualized hardware and storage to build on.
- **PaaS**: the model giving middleware, APIs and deployment tools for hosting applications.
- **Core middleware**: the PaaS component that manages resources, provisions load balancers and databases, and scales applications.
- **PaaS-III**: the PaaS category for any distributed application, not only web ones, with Azure and Aneka as examples.
- **SaaS**: a delivery model giving access to applications through the Internet as a web service.
- **Multi-tenancy**: one instance serving several tenants that share resources but keep isolated data and configuration.
- **Cloud bursting**: the hybrid technique of temporarily leasing external resources above owned capacity.
- **Community cloud**: a cloud shared by organisations with shared concerns, marked by a multi administrative domain.
- **Tiered pricing**: fixed specification and SLA per tier, at a price per unit of time.
- **Per-unit pricing**: charging in units of one service, such as data transfer or memory.
- **Subscription pricing**: a periodic fee for software use, mostly by SaaS providers.

## Formulas and numbers

No formula appears in the deck. Its numbers are these. NIST published the reference architecture in September 2011. The IaaS reference model has three principal layers. SaaS vendors aim for 99 percent or 99.9 percent uptime. Scaling is vertical, adding power to existing servers, or horizontal, adding servers.

## Comparisons and traps

| Service model | Customer gets | Deck examples | Control |
|---|---|---|---|
| **IaaS** | virtualized hardware and storage | EC2, S3, GoGrid, Nirvanix | highest |
| **PaaS** | platform to develop and host applications | Google App Engine, Microsoft Azure, Aneka | middle |
| **SaaS** | working applications | Salesforce CRM, Clarizen, Google Apps | lowest |

| Cloud type | Definition | Issue the deck notes |
|---|---|---|
| **Public** | open to the wider public | loss of control, privacy and security risk |
| **Private** | on private premises, open to institution members | cannot scale on demand, cannot address peak loads |
| **Hybrid** | a combination of public and private | none listed, cloud bursting answers scaling |
| **Community** | shared by organisations with shared concerns | multi administrative domain |

| Layered model | Parts the deck names |
|---|---|
| Layered view | IaaS, PaaS, SaaS, each with a pure form, plus adaptive management and autonomic cloud economy |
| NIST reference architecture | service layer, resource abstraction and control layer, physical resource layer, service orchestration |
| IaaS reference model | user interface, infrastructure management, physical infrastructure |
| PaaS | core middleware over a runtime framework |

| Pricing model | Basis of charge | Deck example |
|---|---|---|
| **Tiered** | fixed specification and SLA per tier, per unit of time | Amazon EC2 |
| **Per-unit** | units of one service, such as data transfer or memory | GoGrid RAM per hour |
| **Subscription** | periodic fee for software use | SaaS providers |

Traps. The four NIST parts are not a service stack, and service orchestration supports the provider, not the consumer. Azure appears under both PaaS and IaaS, so calling it SaaS only is false. Aneka sits in PaaS-III, not IaaS. Pay as you go is the umbrella claim, not one of the three pricing models. Limited control over the operating system is a PaaS drawback, while management complexity and internet dependency are IaaS ones. Inability to scale on demand belongs to private clouds. The IaaS second case, tools such as Eucalyptus, covers only the upper two layers.

## Twenty likely questions

1. Which is NOT one of the five NIST actors: cloud consumer, cloud carrier, cloud certifier, cloud broker?
Answer: cloud certifier. The fifth is the cloud provider.
2. Which actor independently assesses a service against agreed policy?
Answer: the cloud auditor.
3. Does the NIST reference architecture prescribe how to build a cloud?
Answer: no. It states what services must provide.
4. Which NIST part houses physical computing resources?
Answer: the physical resource layer.
5. Which NIST part supports the provider in coordinating resources?
Answer: service orchestration.
6. Name the three layers of the IaaS reference model.
Answer: user interface, infrastructure management, physical infrastructure.
7. Where are core IaaS features implemented?
Answer: the infrastructure management software layer.
8. Which is NOT an IaaS disadvantage: vendor lock-in, management complexity, limited control over the operating system, internet dependency?
Answer: limited control over the operating system. That is a PaaS drawback.
9. Which IaaS case offers only the upper two layers?
Answer: the second, for example Eucalyptus.
10. Which PaaS characteristic separates it from IaaS?
Answer: abstraction. PaaS targets applications, IaaS gives raw access.
11. Which is NOT a core middleware duty: managing resources, provisioning load balancers, scaling on demand, writing business logic?
Answer: writing business logic. That stays with the developer.
12. Which PaaS category targets any distributed application, not only web ones?
Answer: PaaS-III.
13. Adding servers to share the work is which scaling?
Answer: horizontal. Vertical means more power per server.
14. Which SaaS feature lets one instance serve many groups with isolated data?
Answer: multi-tenancy.
15. Which is NOT a listed SaaS disadvantage: internet dependency, downtime, long term subscription cost, loss of control over the hypervisor?
Answer: loss of control over the hypervisor.
16. What defines a community cloud?
Answer: a multi administrative domain shared by organisations with common concerns.
17. What is cloud bursting?
Answer: temporary leasing of external resources above owned capacity.
18. Which is NOT a public cloud issue: loss of control, privacy and security risk, inability to address peak loads?
Answer: inability to address peak loads. That is a private cloud issue.
19. GoGrid charging by RAM per hour illustrates which pricing model?
Answer: per-unit pricing.
20. Which challenge stems from proprietary architectures and missing open protocols?
Answer: cloud interoperability.

## If you only remember five things

1. The NIST reference architecture, published in September 2011, says what a cloud must offer and names four parts and five actors.
2. IaaS sells virtualized hardware, PaaS sells middleware and a runtime, SaaS sells an application, and control falls as you go up.
3. The IaaS reference model is user interface, infrastructure management and physical infrastructure, with core features in the management layer.
4. Public, private, hybrid and community clouds differ by who is served, and each carries a specific weakness.
5. Cloud economics rests on pay as you go, priced as tiered, per-unit or subscription.
