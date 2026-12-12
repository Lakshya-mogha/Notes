# Weeks 1 to 3: Networks, the internet, and cloud introduction

## What this covers

The first deck builds the vocabulary the cloud sits on: data communication, switching, the TCP/IP layers, and bandwidth, throughput, data rate and latency. The second gives the NIST definition of cloud, the IaaS PaaS SaaS stack, the five characteristics, the enablers, and the four deployment models.

## Definitions you must be able to state

- **Computer network.** A system of interconnected computing devices, such as computers and servers, that share resources and communicate.
- **Physical topology.** The actual physical layout of the network.
- **Logical topology.** How data is transmitted across the network, regardless of the physical layout.
- **LAN and WAN.** Local area network and wide area network. The deck's only sentence on the slide is that the Internet is arguably the largest WAN ever created by mankind.
- **Internet.** A mesh of core routers belonging to multiple ISPs.
- **Internet API.** The set of rules the sending process must follow so Internet Protocol can deliver data to the destination process.
- **Data communication.** The exchange of data between two devices via some form of transmission medium.
- **Protocol.** Rules that the sender, the receiver, and all intermediate devices must follow to communicate.
- **Circuit switching.** A dedicated circuit is established between source and destination before any data is sent.
- **Packet switching.** Data is split into packets, each carrying address information and data, routed independently.
- **Datagram.** Connectionless service. Each packet is independent, forwarding uses the destination address, and arrival order is not guaranteed.
- **Virtual circuit.** Connection-oriented service. Packets of a message are related, forwarding uses a packet label, and order is preserved.
- **OSI model.** The reference model designed by the International Organization for Standardization for how different computer systems communicate over a network. The deck names it but does not list its seven layers.
- **TCP/IP protocol suite.** Designed in the 1970s by DARPA scientists Vinton Cerf and Robert Kahn, the men the deck calls the fathers of the Internet.
- **Bandwidth, analog.** The difference between the highest and lowest frequencies in the signal, in hertz.
- **Bandwidth, digital.** The number of bits transmitted in a fixed amount of time, in bps.
- **Data rate.** How fast we can send data over a channel, in bps. It depends on available bandwidth, the levels used for encoding, and channel quality.
- **Throughput.** How fast we actually send data through a network, in bps.
- **Latency.** How long an entire message takes to arrive, measured from the first bit leaving the source.
- **Round trip time.** The time from the start of transmission to the receipt of the acknowledgement.
- **Cloud computing, NIST.** A model for enabling ubiquitous, convenient, on-demand network access to a shared pool of configurable computing resources that can be rapidly provisioned and released with minimal management effort or service provider interaction.
- **Cloud service consumer and provider.** The two players, CSC and CSP, meeting over the Internet.
- **Multi-tenant model.** Pooled provider resources serve multiple consumers, with physical and virtual resources assigned and reassigned by demand. The customer has no knowledge of the exact location.
- **Rapid elasticity.** Capabilities are provisioned and released elastically, sometimes automatically, to scale outward and inward with demand.
- **Vertical scaling.** Increasing CPU, memory, or storage on a single server.
- **Horizontal scaling.** Adding more identical systems in parallel.
- **IaaS.** Infrastructure on demand, as virtual hardware, virtual storage, and virtual networking.
- **PaaS.** Runtime environment and middleware on demand, with the provider supplying scalability, elasticity, and fault tolerance.
- **SaaS.** Applications and services on demand, replicated on the provider's infrastructure and reached through a browser, shared across users.
- **Distributed system, Tanenbaum.** A collection of independent computers that appears to its users as a single coherent system.
- **Virtualization.** Abstraction of hardware, runtime environment, storage, and networking. It is the fundamental component of cloud.
- **SOA.** A software design paradigm for reusable components called services, invoked over a network.
- **ESB.** Enterprise Service Bus. It carries interoperability between services.
- **SLA.** Service Level Agreement. The service contract is how SOA gets QoS.
- **Utility computing.** Computing sold like gas, water, or power, on a pay-per-use basis.

## Formulas and numbers

- Latency = transmission time + propagation time + queuing time, plus processing time where it applies.
- Transmission delay = message size / data rate.
- Propagation delay = distance / travel speed.
- Processing delay = the time needed to process the message.
- Queuing delay = the time an intermediate device holds the message before it can be processed.
- Throughput T is less than bandwidth B at any moment, even though the link can carry B.
- Round trip time = start of transmission to receipt of the acknowledgement.

Units: analog bandwidth in hertz, digital bandwidth, data rate and throughput in bps. No numeric capacities, no worked arithmetic and no pricing figures appear in either extracted deck.

## Comparisons and traps

Circuit against packet, the classic first question.

| Point | Circuit switching | Packet switching |
|---|---|---|
| Setup | Dedicated circuit built before sending | No circuit, packets routed independently |
| Bandwidth | Guaranteed | Shared, so used efficiently |
| Latency | Low once established | Higher |
| Scalability | Limited | Scalable |
| Loss and order | Ordered by construction | May arrive out of order, may be lost |

Datagram against virtual circuit, both are packet switching.

| Point | Datagram | Virtual circuit |
|---|---|---|
| Service | Connectionless | Connection-oriented |
| Forwarding decision | Destination address | Packet label |
| Arrival order | Not guaranteed | Same order as sent |
| Relation between packets | None, each is independent | A relationship exists across the message |

Metrics, and the one fact each hides.

| Metric | What it measures | Unit | Likely trap |
|---|---|---|---|
| Analog bandwidth | Frequency range in the signal | Hz | Not bits per second |
| Digital bandwidth | Bits per fixed time | bps | Capacity, not current speed |
| Data rate | How fast a channel can send | bps | Depends on encoding levels and channel quality |
| Throughput | How fast data actually moves | bps | T < B, always at a given moment |
| Latency | First bit out to whole message in | seconds | Sum of parts, processing is optional |

TCP/IP layers. The deck gives functions, not a protocol map.

| Layer | Job | Data unit | Trap |
|---|---|---|---|
| Application | Send and receive user data, taking service from transport | Message | Its protocols are removable, they consume transport service and give none back |
| Transport | End-to-end communication, reliability, flow and congestion control, QoS | Segment | End-to-end, at process level |
| Network | Logical addressing, routing, forwarding, fragmentation, NAT | Datagram | Host-to-host delivery only |
| Data link | Framing, physical addressing, channel access, error control | Frame | Node-to-node |
| Physical | Bit-by-bit transmission, encoding, modulation, synchronization | Bits | No addressing at all |

Application protocols named: HTTP, FTP, SMTP, TELNET, DHCP, DNS. The bottom four layers must be standardized and normally ship with the operating system.

Who manages what. This is the highest-value table in the cloud deck.

| Stack | On-premise | IaaS | PaaS | SaaS |
|---|---|---|---|---|
| Applications | User | User | User | Provider |
| Data | User | User | User | User |
| Runtime | User | User | Provider | Provider |
| Middleware | User | User | Provider | Provider |
| OS | User | User | Provider | Provider |
| Virtualization | User | Provider | Provider | Provider |
| Servers, storage, networking | User | Provider | Provider | Provider |

The extracted figure lists the nine stack rows but not the colour boundary, so check slide 16 before quoting the exact split. The pattern it is built to show is that each model moves the line one band up.

Vertical against horizontal scaling.

| Point | Vertical, scaling up | Horizontal, scaling out |
|---|---|---|
| Action | Add CPU, memory, storage to one machine | Add more identical machines in parallel |
| Limit | Bounded by one box | Bounded by the pool |

Internet against Web, a standard trap.

| Point | Internet | Web |
|---|---|---|
| What it is | The network of networks, the transport for cloud services | A way to access information through the Internet |
| Dependency | Does not need the Web | Needs the Internet |

Monolithic, SOA, microservices. Read from the figure labels only.

| Point | Monolithic | SOA | Microservices |
|---|---|---|---|
| Logic | All business logic in one block | Services on an ESB | Services on APIs or a lightweight protocol |
| Data | One shared database | Shared data interface over databases | One database per service |

Deployment models, with the deck's own ratings.

| Model | Scalability | Reliability | Security | Cost | Example given |
|---|---|---|---|---|---|
| Private | Limited | Very high | High | Very high | VMWare, Azure, AWS, OpenStack |
| Community | Limited | Very high | Moderate | Moderate | SolaS Community Cloud |
| Public | High | Moderate | Depends on the provider | Low | Amazon EC2, Google App Engine |
| Hybrid | Any combination of the above models | n/a | n/a | n/a | n/a |

The deck does list Azure and AWS as private cloud examples, which is odd given they are public clouds. Quote it as given if the question comes from these slides.

Two extraction gaps. The physical topology page, slide 7, is a picture with only an image credit, so the individual layout names bus, ring, star and mesh are not recoverable from the extracted text. The TCP/IP data delivery page, slide 30, is a diagram with no text either, so the encapsulation path has to come from the layer table above.

## Twenty likely questions

1. Per NIST, cloud gives on-demand access to what? **Answer:** a shared pool of configurable computing resources. Reason: shared and configurable are the words that carry the mark.
2. Which is NOT a component of data communication: message, sender, protocol, switch? **Answer:** switch. Reason: the four are message, sender and receiver, medium, protocol.
3. What are the three fundamental characteristics of data communication? **Answer:** delivery, accuracy, timeliness. Reason: correct destination, correct data, correct time.
4. Circuit switching's main disadvantage? **Answer:** inefficient use of bandwidth. Reason: the circuit stays reserved while idle.
5. Which is a packet switching advantage? **Answer:** efficient bandwidth use, flexible data rates, scalability. Reason: sharing beats reservation.
6. A datagram network forwards on what? **Answer:** the destination address. Reason: each packet is handled independently.
7. Which approach preserves packet order? **Answer:** virtual circuit. Reason: connection-oriented, label-based forwarding.
8. Which body designed the OSI model? **Answer:** ISO. Reason: International Organization for Standardization.
9. Who are called the fathers of the Internet? **Answer:** Vinton Cerf and Robert Kahn. Reason: they designed TCP/IP for DARPA in the 1970s.
10. Which is NOT a network layer function: logical addressing, routing, fragmentation, framing? **Answer:** framing. Reason: framing belongs to the data link layer.
11. The transport layer delivers to what? **Answer:** a process, end to end. Reason: the network layer only reaches the host.
12. Analog bandwidth is measured in? **Answer:** hertz. Reason: it is a frequency difference, not a bit count.
13. How do throughput and bandwidth relate? **Answer:** throughput is less than bandwidth at any moment. Reason: bandwidth is capacity, throughput is the current rate.
14. Which term is optional in the latency sum? **Answer:** processing time. Reason: the slide writes it in brackets.
15. How does the deck separate Internet and Web? **Answer:** the Internet is the network of networks, the Web is a way to access information over it. Reason: the Web is not the Internet.
16. Which characteristic allows provisioning with no human interaction? **Answer:** on-demand self-service. Reason: unilateral and automatic.
17. Multi-tenant pooling belongs to which characteristic? **Answer:** resource pooling. Reason: resources are assigned and reassigned by demand.
18. Vertical scaling does what? **Answer:** adds CPU, memory, or storage to one machine. Reason: scaling up, not adding machines.
19. IaaS delivers virtual storage as what? **Answer:** raw disk space or an object store. Reason: storage is one of the three IaaS deliverables.
20. Which deployment model is moderate security and moderate cost? **Answer:** community cloud. Reason: shared by organizations with shared concerns, so it sits between private and public.

## If you only remember five things

1. Learn the NIST sentence word for word, since every cloud definition question starts there.
2. Circuit switching reserves and guarantees, packet switching shares and scales.
3. Datagram is connectionless and may reorder, virtual circuit is labelled and ordered.
4. Latency is transmission plus propagation plus queuing, and throughput never reaches bandwidth.
5. IaaS sells virtual hardware, storage and network, PaaS adds runtime and middleware, SaaS hands over the finished application.
