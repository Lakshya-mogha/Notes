# Lesson 1: from two computers to the cloud

## Watch first, then read this

Simplilearn, Cloud computing in 6 minutes: https://www.youtube.com/watch?v=M988_fsOSWo

Then the service models, which is where the marks are, IBM on IaaS: https://www.youtube.com/watch?v=XRdmfo4M_YA

If you would rather have all three models in one video: Cloud fundamentals, IaaS PaaS SaaS, https://www.youtube.com/watch?v=YpXpmc6lTEg

## What this lesson gets you

By the end you can say what cloud computing is, in the exam's own words, and name its models.

## How data actually travels

You take a photo on your phone and upload it to a website. Each part of what follows has a name.

A **network** is two or more computers joined so they can pass data. Your phone is one. The machine that runs the website is another. **Data** is the photo file, a long run of ones and zeros.

Machines cannot swap ones and zeros without agreeing how. A **protocol** is that agreement: a written set of rules for sending, receiving, and recovering from failure. Two people on a call need the same language. Computers need the same, written down.

Moving a photo is several stacked jobs: decide what to send, cut it into pieces, keep the pieces in order, find a route across the world, push bits down a wire. One program doing all of that would be a mess, because every new network would force a rewrite. So the jobs are split into **layers**. A layer does one job, passes its result down like a bucket along a line, and talks only to the layers above and below. Because the jobs are separate, you can swap the bottom layer, wifi for a mobile signal, and nothing above it notices.

The **TCP/IP stack** has five layers.

The **application layer** is what your program is doing, here the upload page preparing the photo. Its protocols include HTTP, the language browsers and websites speak.

The **transport layer** cuts the photo into numbered pieces and checks that all of them arrive. The piece here is called a **segment**.

The **network layer** puts the destination address on each piece and picks a path across many networks. The unit is called a **datagram**.

The **data link layer** moves data one hop, from this device to the next device on the same local network, and checks that hop for errors. The unit is called a **frame**.

The **physical layer** turns everything into signals, electrical, light or radio. The unit is a **bit**, one single one or zero. This layer has no addresses.

The slides also name the OSI model from ISO, the International Organization for Standardization, but never list its seven layers, so just recognise the name.

Each addressed piece of the photo is called a **packet**. Packets can take different paths and arrive out of order. That is **packet switching**, and it is why one cable serves thousands of people instead of being reserved for one conversation.

Adding a header at each layer is **encapsulation**. A piece of photo plus a transport header is a segment. That plus a network header is a datagram. That plus a data link header is a frame. The physical layer sends it as bits. It is a letter in an envelope, inside a bigger envelope, inside a bigger one. At the far end each layer opens its own envelope and passes the contents up, and the photo comes out whole.

Three words describe how well data moves.

**Bandwidth** is capacity: the number of bits a link can carry in a fixed time, in bits per second.

**Throughput** is what the link is doing now. It is always at or below bandwidth, because others share the link.

**Latency** is how long one message takes, from the first bit leaving to the whole message arriving.

Bandwidth is the number of lanes on a road. Throughput is how many cars get through per minute, lower because of traffic and toll booths. Latency is how long one car takes to drive the whole road, and adding lanes does not shorten the road.

Latency is a sum. Transmission time is message size divided by data rate. Propagation time is distance divided by travel speed. Add queuing time at each device, and processing time where it applies.

Your photo is 5 megabytes, so 40 megabits. On a 20 megabit per second line it takes 2 seconds to push out. If real throughput is 8 megabits per second, it takes 5. The round trip is 40 milliseconds, so the site's first reply comes back before any of the photo moves.

## What the Internet is, and what the Web is

The **Internet** is a network of networks, a mesh of core routers owned by many **ISPs**, internet service providers, the companies that sell connections. A **router** reads the destination address on each packet and sends it out on the best link toward that address. The course notes it is arguably the largest **WAN**, wide area network, ever created. The **World Wide Web** is different: a way of accessing information through the internet, using pages named by addresses and fetched with HTTP. The internet is the road system, and the web is one kind of traffic on it. Email also uses the internet and is not the web.

## What a server and a data centre are

A **server** is a computer whose job is answering requests from other computers, called clients. It has the same parts as your laptop, but far more memory, a faster network connection and no screen, because nobody sits in front of it. It waits and answers.

A **data centre** is a building full of racks of servers, with power, cooling, backup generators, several network links in case one fails, locked doors and staff on shift all night.

Owning one is a bad deal for a small company, which is why cloud exists. You buy for the busiest hour and idle the machines the rest of the year. You pay up front, hire staff, guess demand months ahead, and stop when the power fails.

## So what is cloud computing

The definition to memorise, from the National Institute of Standards and Technology, NIST: Cloud computing is a model for enabling ubiquitous, convenient, on demand network access to a shared pool of configurable computing resources that can be rapidly provisioned and released with minimal management effort or service provider interaction.

Here are its five characteristics in plain words. There are always two players: the **cloud service consumer**, who rents, and the **cloud service provider**, who owns the hardware.

**On demand self service** means you provision what you need yourself, automatically, with no human at the provider involved. You click, and a server exists in minutes.

**Broad network access** means you reach those capabilities over an ordinary network from standard devices, phone or laptop, using standard mechanisms. No special cable, no special client.

**Resource pooling** means the provider's machines are shared across many customers at once, with slices assigned and reassigned by demand. The word is multi tenancy: several tenants in one building. You do not know which machine you are on.

**Rapid elasticity** means you grow and shrink quickly, sometimes automatically. Growing upward means adding power to one machine, called vertical scaling. Growing outward means adding more identical machines in parallel, called horizontal scaling.

**Measured service** means usage is metered and billed, so you pay for what you use rather than what you reserved. The slides phrase this as the pay per use pricing model. If a question asks for five characteristics, this is the fifth.

## The three service models, with the pizza analogy

The three **service models** differ in one thing only: where the line falls between what the provider manages and what you manage.

**IaaS**, infrastructure as a service, is buying dough and toppings: you still assemble, bake and wash up. **PaaS**, platform as a service, is buying an unbaked pizza: the kitchen is handled, you just bake. **SaaS**, software as a service, is a pizza at your door, ready to eat.

IaaS delivers infrastructure on demand as virtual hardware, virtual storage and virtual networking. Virtual hardware arrives as virtual machine instances, software copies of a computer that act like real ones. Virtual storage is raw disk space or an object store. PaaS delivers a runtime environment and middleware on demand, and the provider supplies their scalability, elasticity and fault tolerance. Middleware is the software between your application and the operating system, such as a web server or a Java runtime. SaaS delivers finished applications on demand, shared across users and reached through a browser.

Here is the table that carries the marks. U means you are responsible, P means the provider is.

| Stack | On premises | IaaS | PaaS | SaaS |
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

Read the table by its boundary. In IaaS the line sits above virtualization, so you still patch the operating system. In PaaS it sits above the runtime, so you only push code. In SaaS nothing is yours except the data. Data stays yours in every column, because the provider holds it but does not own it.

Choose IaaS for control of the machine, as when moving an existing system across without a rewrite. Choose PaaS to write code without ever seeing a server. Choose SaaS when the need is ordinary, like email.

## The four deployment models

**Public cloud** is provisioned for open use by the general public. Scalability is high, reliability moderate, security depends on the provider, cost is low. Examples are Amazon EC2 and Google App Engine.

**Private cloud** is provisioned for the exclusive use of one organisation, even if that organisation has many internal users. Scalability is limited, reliability very high, security high, cost very high. Examples are VMWare, Azure, AWS and OpenStack.

**Community cloud** is provisioned for a specific community of organisations with shared concerns, for example several universities under the same rules. Scalability is limited, reliability very high, security and cost moderate. An example is SolaS Community Cloud.

**Hybrid cloud** is any combination of the above, for example private machines for patient records and public machines for the public website.

One trap. The slides list Azure and AWS as private cloud examples, while elsewhere calling them public, which they are. If the question comes from these slides, answer what the slide says. If it asks you to reason, say both are public.

## Check yourself, answers below

1. Name the five characteristics of cloud computing.
2. A link has 100 megabits per second of bandwidth but a file downloads at 30. Which word describes each number?
3. In one sentence each, what is the internet and what is the web?
4. You want to deploy code but never touch an operating system. Which service model?
5. In IaaS, who patches the operating system, and who owns the data?
6. Which deployment model has moderate security and moderate cost, and who uses it?

Answers.

1. On demand self service, broad network access, resource pooling, rapid elasticity and measured service, which the slides call pay per use.
2. 100 is bandwidth, the link's capacity. 30 is throughput, the rate achieved now, lower because the link is shared.
3. The internet is the network of networks, a mesh of routers owned by many providers. The web is a way of reaching information over it, using pages fetched with HTTP.
4. PaaS, because it delivers the runtime and middleware while the provider keeps the operating system and below.
5. You patch the operating system, because the provider's responsibility stops at virtualization. The data is always yours.
6. Community cloud, used by organisations with shared concerns, so it sits between private and public.
