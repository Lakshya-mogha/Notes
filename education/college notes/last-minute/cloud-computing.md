# Cloud computing, last minute

Weeks 1 to 12, everything the decks contain. Tables and arithmetic in LaTeX or markdown, so it renders in Obsidian.

## If you only have twenty minutes

The service model split, the deployment models, virtualization and hypervisor types, container against virtual machine, edge against fog, then the security triangle. Those six carry most single-correct and multiple-correct marks.

## Week 1: networks and the internet

Components of data communication: message or data, sender, receiver, transmission medium, and a set of rules, which are protocols.

Circuit switching sets up a dedicated path and guarantees bandwidth. Packet switching splits data into packets routed independently, which is what the internet does. Virtual circuit switching agrees a route in advance without dedicating a line.

Three quantities that get confused.

$$Throughput\le Bandwidth\qquad Latency=Propagation+Transmission+Queueing$$

Bandwidth is capacity. Throughput is what actually arrives. Latency is delay. A 20 Mbps link delivering 5 MB takes

$$\frac{5\times8\text{ Mbit}}{20\text{ Mbit/s}}=2\text{ s}$$

in the ideal case, and longer once latency and overhead are counted.

Layers, top to bottom, each with its data unit:

| Layer | Job | Unit |
|---|---|---|
| Application | what the user does, HTTP, DNS, SMTP | data |
| Transport | end to end delivery, TCP and UDP | segment |
| Network | addressing and routing between networks, IP | packet |
| Data link | delivery on one link, MAC | frame |
| Physical | bits on the medium | bits |

Encapsulation means each layer puts what it received inside its own header, like a letter in an envelope in a bigger envelope.

OSI is named in the deck but its seven layers are never listed there. Do not recite them from another course.

The Internet is the network of networks. The Web is one way of accessing information over it.

## Week 2 and 3: what cloud computing is

The five characteristics: on demand self service, broad network access, resource pooling, rapid elasticity, measured service. The deck words the last as a pay per use pricing model. Either wording scores.

Who manages what. U means you, P means the provider.

| Layer | On premises | IaaS | PaaS | SaaS |
|---|---|---|---|---|
| Application | U | U | U | P |
| Data | U | U | U | U |
| Runtime | U | U | P | P |
| Middleware | U | U | P | P |
| Operating system | U | U | P | P |
| Virtualization | U | P | P | P |
| Servers | U | P | P | P |
| Storage | U | P | P | P |
| Networking | U | P | P | P |

Data stays yours in every column, including SaaS, which is the trap in that table.

Deployment models. Public is shared and open to all. Private is one organisation. Community is shared by organisations with a common concern. Hybrid mixes two or more. The deck rates private as highest security and highest cost, public as least, and describes private as the most reliable.

Trap. The introduction deck lists Azure and AWS as private cloud examples in one place while calling them public elsewhere. Answer the slide if the question quotes the slide.

## Week 3: distributed computing

A distributed system is several computers that appear to the user as one coherent system. The word transparency carries that idea but the deck never prints it.

Middleware is the software in between, handling communication and coordination.

Client server, peer to peer, and cluster. A cluster is a logical group of interconnected computers acting as one system, and it is defined in the architecture deck, not this one.

Service oriented architecture builds small capabilities and calls them over the network. Web services expose them. WSDL describes what a service offers, UDDI is the directory where descriptions are published and found, SOAP and REST are the ways to call it. The deck expands WSDL two different ways on two slides, and either is accepted.

## Week 5 and 6: virtualization

Virtualization represents physical resources in software, so one machine hosts several isolated guests. Three parts: host, guest, virtualization layer, also called the hypervisor or virtual machine monitor.

| | Type 1, bare metal | Type 2, hosted |
|---|---|---|
| Runs on | hardware | a host operating system |
| Speed | faster, direct access | slower, requests pass through the host OS |
| Drivers | limited, built in | wide, from the host OS |
| Install | harder | easier |
| Use | data centre, cloud | desktop, development |
| Examples | ESXi, Hyper-V, KVM | VirtualBox, VMware Workstation |

Three hardware level techniques.

Full virtualization emulates hardware, the guest runs unmodified and does not know it is virtual, privileged instructions trap to the hypervisor and are translated in software, and the guest kernel runs at ring 1.

Paravirtualization runs a modified guest that knows it is virtual and uses hypercalls instead of sensitive instructions. No emulation, lower overhead, but the guest needs changes.

Hardware assisted virtualization uses CPU features, Intel VT or AMD-V, with root and non root modes, so the guest runs privileged instructions directly.

Rings. Kernel at ring 0, applications at ring 3. In full virtualization the guest kernel sits at ring 1 and traps on ring 0 attempts. Xen runs the hypervisor at ring 0 with guests in ring 1.

OS level virtualization has no hypervisor. One kernel creates isolated user space instances called containers. This is containerization.

| | Virtual machine | Container |
|---|---|---|
| Virtualizes | a whole machine | user space in one OS |
| Layer | hypervisor | the kernel |
| OS per instance | full guest OS | shared kernel |
| Startup | full boot, heavy | near instant |
| Isolation | strong, separate kernels | weak, shared kernel |
| Breach impact | contained | can reach siblings |

Two more kinds to name. Programming language level, for example the JVM, which talks about a virtual machine but has no hypervisor. Application level, for example Wine, which emulates only partial libraries and file systems.

Hardware assisted virtualization is a technique, not a hypervisor type. Paravirtualization is the only one of the three needing a modified guest. The deck has nothing on snapshots, migration mechanics, overcommit or consolidation ratios, so do not invent them.

## Week 7 and 8: architecture and economics

The reference architecture is layered: services, resources, physical, with management across the top. The NIST reference architecture has five actors: consumer, provider, auditor, broker, carrier.

Multi tenancy means one copy of the software serves many customers with their data separated. It is an efficiency argument, not a security guarantee.

Datacentre is the physical facility. Cluster is the logical group of machines inside it.

$$CapEx=\text{buy and depreciate}\qquad OpEx=\text{rent and pay monthly}$$

Elasticity means you stop paying for the peak. The deck's three pricing models are tiered, per unit and subscription. Most other courses call them on demand, reserved and spot. A worked comparison: a machine needed for two weeks out of fifty two costs

$$\text{rent}=rate\times 336\text{ h}\qquad \text{buy}=price$$

so renting wins unless the machine is busy nearly all year.

Architectural challenges the deck names include availability, security and managing a distributed environment.

## Week 9 and 10: applications, IoT, edge and fog

Cloud applications in the deck include storage, backup and high performance computing. Clusters and supercomputers are the ones built for HPC.

IoT, the view that survives in the slide text has three layers: device, connectivity, cloud. The four and five layer diagrams are images and their names are not in the text.

Edge computing computes near the device, so results do not travel to a distant data centre. Fog computing sits between edge and cloud, adding local nodes with more capability than a device but closer than the cloud.

| | Cloud | Fog | Edge |
|---|---|---|---|
| Where the compute sits | centralised | between | at or near the device |
| Latency | highest | low | lowest |
| Typical use | analytics, storage | regional aggregation | immediate response |

The jet engine example, 10 GB per second and 500 TB per day, is the deck's argument for why that data cannot all be shipped.

## Week 11 and 12: security

Confidentiality means only authorised parties read it. Integrity means it is not altered. Availability means it is there when needed. The deck adds authentication, authorisation, non repudiation and audit.

Threat is what might happen. Vulnerability is the weakness that lets it. Risk is the two combined with likelihood and impact.

Threats named: six types of malware, social engineering, man in the middle, denial of service, advanced persistent threat. The slide 38 list is split into internal and external, and that split is the likely question.

| | Symmetric | Asymmetric |
|---|---|---|
| Keys | one shared | public and private pair |
| Speed | fast | slow |
| Solves | bulk encryption | key distribution and signatures |

A hash checks integrity. A digital signature is a hash signed with a private key, proving origin. PKI is the certificate system binding a public key to an identity. AAA is authentication, authorisation and accounting, and authorisation is defined only inside AAA in this deck.

Security follows the service model. In IaaS you secure the operating system upward. In PaaS the provider secures the platform. In SaaS the provider secures nearly everything and you secure your users and your data.

Tenancy isolation is what stops one customer reading another's data. NIST cyber security framework: identify, protect, detect, respond, recover.

## The ten lines to check before you walk in

The five characteristics. Who manages what across IaaS, PaaS and SaaS, with data always yours. The four deployment models. Type 1 against type 2. Full against para against hardware assisted. Virtual machine against container. Edge against fog. The three security properties. Threat against vulnerability against risk. Your responsibility at each service level.
