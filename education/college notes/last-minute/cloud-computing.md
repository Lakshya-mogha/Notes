# Cloud computing, last minute

Plain text on purpose, so it reads on a phone with no maths rendering. Covers weeks 1 to 12.

## If you only have twenty minutes

Read in this order: the service model split, the deployment models, virtualization and hypervisor types, containers against virtual machines, edge against fog, and the security triangle. Those six are where most single-correct and multiple-correct marks sit.

## Week 1: networks and the internet

Components of data communication: a message or data, a sender, a receiver, a transmission medium, and a set of rules, which are protocols.

Circuit switching sets up a dedicated path and guarantees bandwidth. Packet switching splits data into packets that route independently, which is what the internet does. Virtual circuit switching is in between, with a fixed route agreed in advance but no dedicated line.

Bandwidth is the capacity of the link. Throughput is what actually gets delivered. Latency is the delay. Bandwidth can be high while throughput is low, and that is the usual exam trap.

Layers, from top: application, transport, network, data link, physical. Each data unit is named: data, then segment, then packet, then frame, then bits. Encapsulation means each layer wraps what it received in its own header.

OSI is named in the deck but its seven layers are never listed there. Do not recite them from another course.

The Internet is the network of networks. The Web is one way of accessing information over it. They are not the same thing.

## Week 2 and 3: what cloud computing is

The five characteristics on the slides: on demand self service, broad network access, resource pooling, rapid elasticity, and measured service. The deck words the last one as a pay per use pricing model. Either wording scores.

Service models and who manages what.

IaaS gives you virtual machines, storage and networking, and you manage the operating system, middleware, runtime, data and application.

PaaS gives you a runtime and middleware, and you manage the data and the application only.

SaaS gives you the finished application, and you manage nothing but your data and your users.

The higher you go, the less you control and the less you manage.

Deployment models. Public is shared and open to anyone. Private is for one organisation. Community is shared by several organisations with a common concern. Hybrid mixes two or more.

The slides rate private cloud as highest security and highest cost, public as least. Private is often described as the most reliable in the same table.

Trap. The introduction deck lists Azure and AWS as private cloud examples in one place while listing them as public elsewhere. Answer the slide if the question quotes the slide.

## Week 3: distributed computing

A distributed system is several computers that appear to the user as one coherent system. The word transparency is often used for that property but the deck never prints it.

Middleware is the software in between that handles communication and coordination.

Client server, peer to peer, cluster. A cluster is a logical group of interconnected computers acting as one system, and it is defined in the architecture deck, not here.

Service oriented architecture builds small capabilities and calls them over the network. Web services are how they are exposed.

WSDL describes what a service offers. UDDI is the directory where descriptions are published and found. SOAP and REST are the ways to call it.

Quirk. WSDL is expanded two different ways on two slides, Web Service Definition Language and Web Services Description Language. Either is accepted.

## Week 5 and 6: virtualization

Virtualization represents physical resources in software, so one machine can host several isolated guests. Three parts: the host, the guest, and the virtualization layer.

The hypervisor, also called the virtual machine monitor, manages the virtual hardware.

Type 1 runs directly on hardware, is faster, harder to install, and is what data centres use. Examples ESXi, Hyper-V, KVM.

Type 2 runs on a host operating system, is slower, easier to install, and is what desktops use. Examples VirtualBox, VMware Workstation.

Three hardware level techniques.

Full virtualization emulates hardware, runs an unmodified guest that does not know it is virtual, and traps privileged instructions so the hypervisor can translate them in software.

Paravirtualization runs a modified guest that knows it is virtual and uses hypercalls instead of sensitive instructions. No emulation, less overhead, but the guest needs changes.

Hardware assisted virtualization uses CPU features such as Intel VT or AMD-V, with root and non root modes, so the guest can run privileged instructions directly.

Rings. The kernel normally runs at ring 0, applications at ring 3. In full virtualization the guest kernel runs at ring 1 and traps when it tries ring 0.

OS level virtualization has no hypervisor. One kernel creates isolated user space instances called containers. Also called containerization.

Virtual machine against container. A virtual machine carries a full guest OS and is strongly isolated, slow to start. A container shares the host kernel, starts almost instantly, and has weaker isolation, so a breach can affect sibling containers.

Two other kinds worth naming. Programming language level, for example the JVM. Application level, for example Wine, which emulates only partial libraries and file systems rather than a machine.

Hardware assisted virtualization is a technique, not a hypervisor type. Paravirtualization is the only one of the three that needs a modified guest.

The deck has nothing on snapshots, live migration mechanics, overcommit or consolidation ratios. Do not invent them.

## Week 7 and 8: architecture and economics

The reference architecture is layered: services, resources, and the physical layer, with management on top. The NIST reference architecture has actors: consumer, provider, auditor, broker, carrier.

Multi tenancy means one copy of the software serves many customers with their data separated. It is an efficiency argument, not a security one.

Datacentre is the physical facility. Cluster is the logical group of computers inside it.

Capital expense is buying. Operational expense is renting. Cloud turns the first into the second, and elasticity means you stop paying for the peak.

The deck's three pricing models are tiered, per unit and subscription. Tiered falls in unit price as volume rises. Per unit charges for each thing used. Subscription is a flat recurring charge. Most other courses call these on demand, reserved and spot.

Architectural challenges the deck names include availability, security, and managing a distributed environment.

## Week 9 and 10: applications, IoT, edge and fog

Cloud applications in the deck include storage, backup, and high performance computing. Clusters and supercomputers are the ones built for HPC.

IoT, the view that survives in the slide text is three layers: device, connectivity and cloud. The four and five layer diagrams are pictures and their names are not in the text.

Edge computing puts computation near the device so results do not travel to a distant data centre. Fog computing sits between the edge and the cloud, adding a layer of local nodes with more capability than a device but closer than the cloud.

Cloud, fog, edge: highest latency to lowest, most centralised to most distributed.

The jet engine example, 10 GB per second and 500 TB per day, is the course's argument for why the data cannot all be shipped to the cloud.

## Week 11 and 12: security

Three properties. Confidentiality means only authorised parties read the data. Integrity means it is not altered. Availability means it is there when needed. The deck adds authentication, authorisation, non repudiation and audit to that list.

Threat is what might happen. Vulnerability is the weakness that lets it happen. Risk is the combination of the two with likelihood and impact.

Threats the deck names: malware in six types, social engineering, man in the middle, denial of service, and advanced persistent threats. The slide 38 list is split into internal and external, and that split is the thing most likely to be asked.

Symmetric encryption uses one shared key and is fast. Asymmetric uses a public and a private key and solves key distribution. A hash checks integrity. A digital signature combines a hash with asymmetric encryption to prove origin. PKI is the system of certificates that binds a public key to an identity.

AAA is authentication, authorisation and accounting. Authorisation is only defined inside AAA in this deck, never on its own.

The security layers follow the service models. In IaaS the customer secures the operating system upward. In PaaS the provider secures the platform. In SaaS the provider secures nearly everything and the customer secures their users and their data.

Tenancy isolation is what stops one customer reading another's data.

NIST cyber security framework: identify, protect, detect, respond and recover.

## The ten lines to check before you walk in

The five characteristics. Who manages what across IaaS, PaaS and SaaS. The four deployment models. Type 1 against type 2. Full against para against hardware assisted. Virtual machine against container. Edge against fog. The three security properties. Threat against vulnerability against risk. The user's responsibility at each service level.
