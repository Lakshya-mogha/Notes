# Lesson 2: many computers acting as one, and how one computer pretends to be many

## Watch first, then read this

IBM, Virtualization explained: https://www.youtube.com/watch?v=FZR0rG3HKIk

IBM, What is a hypervisor? https://www.youtube.com/watch?v=LMAEbB2a50M

Type 1 against type 2 in sixty seconds, if the difference has not settled: https://www.youtube.com/watch?v=5NlG1c48ugc

Containers against virtual machines, which is the contrast that gets asked: https://www.youtube.com/watch?v=cjXI-yxqGTI

## What this lesson gets you

By the end you can explain why one machine stops being enough, how separate machines are made to look like one system, and how one machine is made to look like many.

## Why one computer is not enough

The university results portal opens instantly in June. On results morning ten thousand students refresh at once, and the page hangs, then times out.

The first limit is **speed**. One processor executes a fixed number of instructions per second, and no chip is ten times faster.

The second is **failure**. One machine has one power supply, one disk, one operating system, and any failing takes the service down. Nothing has a second copy.

The third is **location**. Some answers must come from a machine near the user, and some data must stay in its own country.

The fix is to use several computers and hide the fact. **Distributed computing** is any architecture where computation is broken into units that execute concurrently on different computing elements. A **distributed system** is a collection of independent computers that appears to its users as a single coherent system. That is Tanenbaum's definition.

Notice the word appears. Behind the page four servers answer instead of one, and the student still types a single address. One server saturated at 200 requests per second becomes a group handling roughly 800.

## The hard part is coordination

Four servers that know nothing about each other are four services, not one.

The layer that fixes this is **middleware**. A distributed system has four layers: hardware, system software, middleware, application. Middleware is the layer giving a coherent and uniform runtime environment for application deployment. It lets a program call something on another machine as if the call were local. The slides say it enables distributed computing.

**Client server** is asymmetric. The client asks, the server listens and replies, and both speak an agreed protocol. Your browser asks the college server for a results page. Central control is the strength; the single point of failure is the cost. If the server dies, every client dies.

**Peer to peer** is symmetric. Every peer is both client and server. In BitTorrent you pull pieces from strangers and push the pieces you hold to other strangers. Nothing is central, so nothing is a single point of failure and the system speeds up as people join. Nobody is in charge, which is the cost.

**Cluster** is the third, and there is a trap. It is not defined in this deck. It appears in the architecture deck, on the datacentre and cluster server slides. A cluster is a logical group of interconnected computers working as one system under one IP address. Picture twenty machines holding slices of a search index: a query hits one address, the work splits, the answers merge.

## Services, and why everything became a service

A college runs ten systems: admissions, fees, library, hostel, exams. Connect every pair and that is forty five links. Twenty systems need a hundred and ninety, and every upgrade breaks every caller.

The way out is to stop connecting systems and start connecting capabilities.

**Service oriented architecture**, SOA, is a software style where components called services are provided and consumed across a network, each performing one business function. The **provider** offers the service, the **consumer** uses it. A fee calculator written once is called by admissions, accounts and the student app, and none know how it works inside.

A **web service** is that service hosted on a web server, exposing operations invoked remotely over the internet. Three standards make it work.

**WSDL**, the Web Services Description Language, is an XML language describing a web service interface, its methods, and its parameter and return types. It is the menu: it does not cook, it says what can be ordered and what comes back. The slides also call it Web Service Definition Language, so both are safe.

**UDDI**, Universal Description, Discovery, and Integration, is the standard for publishing and discovering services, and the repository where WSDL files are hosted.

**SOAP**, Simple Object Access Protocol, is a platform independent messaging protocol built for sending XML data as SOAP messages.

The flow: describe in WSDL, publish to UDDI, look up, call over SOAP and HTTP.

**REST**, Representational State Transfer, is the lightweight alternative. It designs network software around client server and HTTP, using four methods: GET to read, POST to create, PUT to update, DELETE to remove. SOAP wraps every message in extra markup. REST wraps nothing and may return JSON instead of XML.

## Now the second half: sharing one machine

The first half made many machines look like one. The second half runs the trick backwards.

A department owns five servers, each running one small application at about eight percent processor use. Five machines, five power supplies, five operating systems to patch, and ninety two percent of the capacity idle.

**Virtualization** is representing physical computing resources in virtual form through software. A layer of software hands out pretend machines, each with its own processor time, memory, disk and network card, each running an OS unaware that it is sharing.

The **host** is the original physical environment. The **guest** is the component that interacts with the virtualization layer instead of the host. The **virtualization layer** recreates the environment in which the guest operates.

## The hypervisor

The hardware virtualization layer is the **hypervisor**, also called the virtual machine monitor, or VMM. It sits between guests and hardware, deciding who runs next.

A **type 1 hypervisor** is native, or bare metal, and installs on the hardware with no operating system underneath. Examples are ESXi, Hyper-V and KVM, all used in clouds.

A **type 2 hypervisor** is hosted, installed as an application on an ordinary operating system. Examples are VirtualBox, VMware Workstation and Parallel Desktop, all used on laptops.

| Property | Type 1, bare metal | Type 2, hosted |
|---|---|---|
| Performance | Better, direct hardware access | Degraded, through the host OS |
| Control | More | Less |
| Drivers | Limited support | Wide, from the host OS |
| Install effort | Harder | Easier |
| Typical use | Data centres and cloud | Desktops |

Type 2 is not worse: it trades speed for compatibility and a five minute install.

Five servers at eight percent each hold forty percent of one machine's capacity between them. Move all five guests onto one host and it runs at forty percent with sixty percent free. Four physical machines switch off. That packing is **consolidation**, putting workloads on fewer machines. Virtualization is the technique that permits it, so the two words are not synonyms.

Two costs remain. Every instruction touching hardware is intercepted and adds latency, and one host failure now takes five applications down.

## The three hardware level techniques, in plain words

Processors assign code a **ring**, a level of privilege. Ring 0 is the most privileged, ring 3 the least. The kernel runs at ring 0 because it must touch memory, devices and registers. Drivers sit in rings 1 and 2, applications at ring 3.

Virtualization breaks that. A guest kernel expects to be alone at ring 0, and a real ring 0 would let it switch the hypervisor off.

### Full virtualization

**Full virtualization** gives the guest emulated hardware and does not tell it that it is virtual. The guest is unmodified and unaware, and the hypervisor runs its kernel at ring 1. Any instruction needing ring 0 causes a **trap**, an interrupt that passes control to the hypervisor. Kernel code that cannot be trapped cleanly is rewritten before it runs, and that rewriting is **binary translation**. User code runs directly.

The gain is that any operating system runs unmodified. The cost is trap overhead and a hypervisor complex enough to be a single point of attack.

### Paravirtualization

**Paravirtualization** takes the other deal. The guest kernel is modified, knows a hypervisor is present, and stops pretending. Instead of a sensitive instruction that must be trapped, it makes a **hypercall**, a direct call into the hypervisor.

No traps means no translation, so overhead is lower. The price is that unmodified operating systems will not run, and each patched kernel needs maintaining. Xen is the standard example, with the hypervisor at ring 0 in domain 0 and guests at ring 1 in domain U.

### Hardware assisted virtualization

**Hardware assisted virtualization** moves the fix into the processor. Intel VT and AMD-V add two modes. The hypervisor runs in **root operation mode**, which holds the highest privilege. Guests run in **non root operation mode**, which lets a guest kernel sit at ring 0 without real hardware privilege, and the processor stops any instruction that would affect the host.

Overhead sits on the chip, so this is the fastest and the least portable. It is a technique, not a hypervisor type, so it can sit under either.

| Property | Full | Paravirtualization | Hardware assisted |
|---|---|---|---|
| Guest aware | No | Yes | Yes |
| Guest OS modified | No | Yes | No |
| Sensitive instructions | Trap and binary translation | Hypercall | Direct run in non root mode |
| Guest ring | 1 | 1 | 0 in non root mode |
| Overhead | Higher | Lower | On the processor |
| Weakness | Complexity | Portability | Needs VT or AMD-V |
| Example | VMware, ESXi | Xen | Intel VT, AMD-V |

## Containers, and why they are not virtual machines

There is a cheaper way to share one machine, and it removes the hypervisor.

**OS level virtualization**, also called containerization, uses the host kernel to create several isolated user space instances. Each is a **container**, with its own file system view, its own IP address and device access, and no sight of its siblings.

Nothing is emulated. All containers share one kernel already running, so a container starts a process instead of booting an operating system.

The trade is isolation. A virtual machine cannot reach its host without a real vulnerability. Containers sit inside one kernel, so a kernel flaw can let one container damage its siblings.

| Property | Virtual machine | Container |
|---|---|---|
| What is virtualized | A whole machine | User space inside one OS |
| Layer | Hypervisor | OS kernel |
| OS per instance | Full guest OS | Shared kernel |
| Startup | Full OS boot | Kernel already running |
| Overhead | Emulation and interception | Little or none |
| Flexibility | Any OS | One OS |
| Isolation | Strong | Weak, shared kernel |
| Breach effect | Contained | May reach siblings |

The slides place containers under virtualization, but the mechanism differs. There is no hypervisor, no guest kernel and no emulated hardware, so it is process level, not hardware level.

## Check yourself, answers below

1. State the definition of a distributed system and name who gave it.
2. Which layer enables distributed computing, and what does it provide?
3. In peer to peer, what role does each peer play, and what failure property follows?
4. What does WSDL describe, and what does UDDI do with it?
5. Name both hypervisor types, one example of each, and why the hosted one is slower.
6. In full virtualization, which ring does the guest kernel use, and what happens on a privileged instruction?
7. Why does a container start faster than a virtual machine, and what does it give up?

**Answers**

1. A collection of independent computers that appears to its users as a single coherent system. Tanenbaum.
2. Middleware, giving a coherent and uniform runtime environment for application deployment.
3. Each peer is both client and server, so nothing is central and there is no single point of failure.
4. WSDL describes the interface, methods and types in XML. UDDI publishes and discovers services and hosts those files.
5. Type 1 bare metal, such as ESXi or Hyper-V. Type 2 hosted, such as VirtualBox or VMware Workstation. Type 2 is slower because requests pass through the host OS.
6. Ring 1. The instruction traps to the hypervisor, which performs it on the guest's behalf.
7. It shares the host kernel, already running, so it starts a process instead of an OS boot. It gives up strong isolation.
