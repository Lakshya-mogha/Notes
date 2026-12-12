# W03: Basics of distributed computing

## What this covers
The deck moves from sequential to parallel to distributed computing, then defines a distributed system as independent computers appearing to users as one coherent system. It covers the four layers of such a system, the software and system styles, and the communication models from sockets to REST.

## Definitions you must be able to state
- **Distributed computing**: any architecture where computation is broken into units that execute concurrently on different computing elements.
- **Distributed system**: a collection of independent computers that appears to its users as a single coherent system. Tanenbaum, slide 10.
- **Properties of a distributed system**: reliability, availability, scalability, fault tolerance, obtained by distributing services and data across nodes.
- **Transparency**: what the phrase "appears as a single coherent system" names, where users see one system and not many machines. The word never appears on a slide, so do not hunt for it.
- **Middleware**: the layer giving a coherent and uniform runtime environment for application deployment. Slide 13 says this layer enables distributed computing.
- **Cluster computing** and **grid computing**: neither is defined anywhere in this deck, and neither word appears in the 40 slides. Answer from the lecture, not from these slides.
- **Peer to peer**: a symmetric architecture where all peers play the same role and every peer acts as both client and server.
- **Client server**: an architecture where client and server interact over a network using a given protocol, suited to many clients and one server.
- **Service oriented architecture**: a software style where components called services are provided and consumed across a network, each performing one business function.
- **Web service**: a service hosted in a web server exposing operations invocable remotely over the internet.
- **RPC**: a mechanism extending procedure calls beyond one process and one address space, following the client server model.
- **REST**: a model for designing network software around the client server model and HTTP, and the lightweight alternative to the SOAP and XML pair.
- **SOAP**: a platform independent messaging protocol built for sending XML data as SOAP messages.
- **WSDL**: an XML language describing a web service interface, its methods, and its parameter and return types.
- **UDDI**: a standard for publishing and discovering services, and the repository where WSDL files are hosted.

## Formulas and numbers
- Four layers of a distributed system: hardware, system software, middleware, application.
- Three tiers in layered architecture: presentation, logic, data.
- Two roles in SOA: provider and consumer.
- Two system reference models: client server and peer to peer.
- Two classes of architectural style: software and system.
- Four HTTP methods in REST: GET, PUT, POST, DELETE.
- Socket components: IP address and port number.
- Web service workflow is seven steps, slides 34 and 35.
- No formulas or performance figures appear.

## Comparisons and traps

| Axis | Cluster | Grid | Cloud |
|---|---|---|---|
| Source | not in this deck | not in this deck | not in this deck |
| Standard distinction | tightly coupled, homogeneous, one admin domain | loosely coupled, heterogeneous, many admin domains | elastic, on demand, provider owned, metered |
| Likely trap | asks which is NOT tightly coupled | grid is the odd one for heterogeneity | cloud is the odd one for ownership |

None of that table is recoverable from the extracted text. Confirm with the lecture.

| Axis | Client server | Peer to peer |
|---|---|---|
| Symmetry | asymmetric, roles differ | symmetric, all peers equal |
| Roles | client requests, server listens and responds | each peer is both client and server |
| Failure | single point of failure | fault tolerant |
| Cost | central control, resource optimisation | cost efficient, scales well |
| Examples | the default web model | BitTorrent, Skype |

| Axis | SOA | Microservices |
|---|---|---|
| Unit | service performing a business function | small independent service, one function each |
| Communication | standardised protocols or a service bus | APIs or lightweight protocols, often HTTP |
| Data | not stated on the slide | each service owns its data |
| Deployment | not stated | independently deployable and scalable |

| Axis | SOAP with XML | REST |
|---|---|---|
| Weight | heavy, extra markup required | lightweight and simple |
| Payload | XML only | XML retained, or JSON as the alternative |

Borderline traps. A multiprocessor system shares memory, a multicomputer system does not. Parallel computing talks through shared memory, while distributed nodes may be heterogeneous and spread out. RPC moves a procedure, a distributed object framework moves an object via stub and skeleton, through CORBA, DCOM, Java RMI or .NET remoting. Slide 34 calls WSDL the Web Service Definition Language and slide 37 the Web Services Description Language, so both are safe. Layered architecture is also called multi-tier.

| Pattern | Who knows whom | Direction |
|---|---|---|
| Point to point | components know each other, no central dispatcher | sender initiates |
| Request reply | server dispatches | one reply per request, most popular |
| Publish subscribe | nobody knows anybody, topics only | one to many |

## Twenty likely questions

1. Who defined a distributed system as independent computers appearing as one coherent system? Answer: Tanenbaum, slide 10.
2. Which layer is said to enable distributed computing? Answer: middleware, via a uniform runtime.
3. Which is NOT a layer of a distributed system: hardware, middleware, hypervisor, application? Answer: the hypervisor, in system software.
4. What separates distributed computing from distributed systems? Answer: computing splits tasks, systems spread services and data.
5. Which style is a logical arrangement of software components? Answer: software architectural style.
6. Which is NOT a software style: layered, data centred, client server, microservices? Answer: client server is a system style.
7. How many tiers does layered architecture use? Answer: three, presentation, logic, data.
8. Which architecture suits many-to-one scenarios? Answer: client server.
9. In peer to peer, what role does each peer play? Answer: both client and server.
10. Which is NOT a peer to peer advantage: fault tolerance, scalability, cost efficiency, centralised control? Answer: that one is client server.
11. Which RPC step converts parameters into transportable bytes? Answer: marshaling.
12. What gives the illusion of a local object? Answer: stub and skeleton.
13. Which is NOT a distributed object technology: CORBA, DCOM, MQTT, Java RMI? Answer: MQTT is a messaging protocol.
14. Which protocol carries XML in the classic stack? Answer: SOAP.
15. Which standard publishes services and hosts WSDL files? Answer: UDDI.
16. Which methods form the minimal REST set? Answer: GET, PUT, POST, DELETE.
17. Which is NOT a communication pattern: point to point, request reply, publish subscribe, broadcast storm? Answer: broadcast storm, invented.
18. Which pattern has no central dispatcher? Answer: point to point, the sender initiates.
19. Which pattern supports one-to-many at scale? Answer: publish subscribe, through topics.
20. Which socket component pairs with the IP address? Answer: the port number.

## If you only remember five things

1. A distributed system hides many independent computers behind one coherent view, and transparency names it.
2. Middleware makes distribution possible by giving every application the same runtime.
3. Styles split into software styles, meaning logical layout, and system styles, meaning physical layout with client server and peer to peer.
4. Client server is asymmetric with a single point of failure, while peer to peer is symmetric and faults better.
5. Web services stack HTTP, SOAP, WSDL and UDDI, and REST is the lightweight replacement for the SOAP and XML pair.
