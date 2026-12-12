# DA301 Cloud Computing: plan

## What this course is

Eleven decks, 410 pages, but only about 25,000 words, so roughly 60 words a page. Most of every slide is a diagram. That makes this course cheap to revise: the slides have less to read than the deep learning ones, and the questions are mostly naming and classification rather than computation.

The catch is that the same sparseness makes it easy to skim a diagram and think you know it. The bank is how you find out.

## Where the marks are

The 200-question bank puts 110 single-correct questions at 2 marks each. That is 220 marks of pure recall, the most winnable block in either paper. Then 70 multiple-correct or match questions at 4 marks, then 20 numericals at 4.

So the winning shape is: secure the single-correct block with precise definitions, then fight for the multiple-correct block with the contrast tables, and treat the numericals as a bonus.

| Week | Material | Why it matters |
|---|---|---|
| W01 | Networks and the Internet | Background, but it seeds easy MCQs. Cheap to secure. |
| W02 to W03 | Introduction to cloud, service and deployment models | The densest scoring area. IaaS, PaaS, SaaS, public, private, hybrid, community. |
| W03 | Distributed computing | Distributed system properties, middleware, client server, P2P, SOA and web services. Cluster and grid are not in this deck. |
| W05 to W06 | Virtualization | The heaviest deck and the most examinable single topic. |
| W07 to W08 | Cloud architectures | Layered models and reference architectures. |
| W09 to W10 | Applications, IoT, edge, fog | Definitional. Edge versus fog is a favourite. |
| W11 to W12 | Security | A full deck, but thin in the bank. Do not skip it on that basis. |

## What the real proctored papers change

Two real papers are saved in `02-real-papers.md`. Each was 18 questions and 50 marks: seven multiple-correct at 4 marks and eleven single-correct at 2 marks.

There are no numericals at all. And the multiple-correct block is 28 of 50 marks, which is 56 percent.

So in cloud the entire paper is the contrast tables. A student who can state every definition and every boundary takes the paper, and a student who only half knows them loses most of it, because multiple-correct is all or nothing. That is why the sheet tables matter more here than the prose.

## The sheets

`sheets/01-networks-and-cloud-intro.md`, then `02-distributed-computing.md`, `03-virtualization.md`, `04-architectures.md`, `05-applications-iot-edge-fog.md`, `06-security.md`.

Each has definitions, comparison tables, twenty questions with answers, and a five item last resort list. Read the comparison tables first, because in a paper that is 70 percent single-correct plus multiple-correct, the contrasts are the questions.

## How to use the bank

Ten sets of 20, 58 marks each, about 35 minutes a set. The first 18 questions of each set are exactly a 50-mark blueprint, so a set is a realistic short sitting.

Sets 1 to 5 are block one, weeks 1 to 4. Sets 6 to 10 are block two, weeks 5 to 9.

Two sets per sitting is the right pace. Sets 1 and 6 in one sitting get you a sample of both blocks in 70 minutes, and that is the best single use of an hour in this course, because it tells you which deck to reread.

One gap worth knowing: the bank's block two stops at week 9. Weeks 11 and 12, security, have a full 63 slide deck and barely appear in the bank. Mark that from the security sheet instead, and expect two or three security questions to be new to you on the day.

## The order to do things in

Read `03-virtualization.md` first even though it is week 5. It is the largest deck, the most contrast-rich, and the topic most likely to appear in both the single-correct and the multiple-correct block.

Then `01` and `02`, which are the models and the distributed computing vocabulary.

Then the bank sets, starting with 1 and 6.

Then `04` and `05`, which are lighter, and finally `06` for security.

If time runs short, the order to drop things is: the W01 network layers, then the W07 architecture detail, then the IoT deck. Do not drop virtualization or the service models.

## Things the decks do not contain

Worth knowing before you go looking and find nothing.

Cluster computing is defined in the W07 to W08 architecture deck, on the datacentre and cluster server slides, not in W03. Grid computing appears only once, as a word in a milestones slide, and the bank never asks about it.

OSI is named but its seven layers are never listed anywhere. The decks give the TCP/IP layer functions only. Do not recite an OSI stack from another course and assume it matches.

Snapshots, live migration mechanics, overcommit ratios and consolidation ratios do not exist in the virtualization deck. Migration is named once, as a feature enabled by hardware assisted virtualization.

Federation and key management do not appear in the security deck. Authorisation is only defined inside AAA, never on its own.

The four layer IoT architecture and the network access technology comparison are pictures on the slides, so only the three layer cloud centric view survives in the text. If a question needs the four layer names, that comes from the lecture and not from any file here.

Two quirks keep as the deck has them, because a question may well be written from the slide. The introduction deck lists Azure and AWS as private cloud examples while listing them as public elsewhere. The distributed computing deck expands WSDL as Web Service Definition Language on slide 34 and Web Services Description Language on slide 37.

## Ground rules

Cloud is a subject where rereading works better than it does for deep learning, because the content is classification rather than derivation. So read, then immediately do the set, then reread only what you got wrong.

Keep the mistakes on the same running page as the deep learning ones. One page, two subjects, Sunday morning.

If a question turns on a distinction you cannot state out loud, for example edge versus fog, write the distinction in your own words on that page. Don't copy the table.
