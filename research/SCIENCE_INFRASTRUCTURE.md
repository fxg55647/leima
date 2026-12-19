# Trustless Science – Leima and the next infrastructure for science

*Independent observation, science with AI agents, cumulative verification capital and the reorganization of global scientific collaboration*

December 2026

- **English** · [HTML](https://leima.io/docs/trustless-science) · [GitHub](https://github.com/fxg55647/leima/blob/staging/research/SCIENCE_INFRASTRUCTURE.md)
- **Suomi** · [HTML](https://leima.io/docs/trustless-science-fi) · [GitHub](https://github.com/fxg55647/leima/blob/staging/research/SCIENCE_INFRASTRUCTURE.fi.md)

## Key ideas and contributions

**For AI agents to collaborate effectively on research at scale, they need to be able to independently verify and reuse one another’s results.**

- **Trustless Science.** Scientific collaboration without requiring participants to know, hold in high regard or trust one another in advance. The value of an individual contribution can be assessed independently of its author's standing, reputation and formal qualifications.
- **Cumulative verification capital.** Work already done to check research can become a lasting, transferable and reusable scientific resource.
- **Verifiability as a prerequisite for science with AI agents.** If checking another agent’s result takes nearly as much work as repeating the entire task, much of the benefit of collaboration is lost.
- **Automating the role of an independent witness.** AI can extend the use of independent third parties to situations where arranging for one has previously been too expensive or impractical.
- **An active, critical oracle.** An independent observer can receive information, set minimum requirements for evidence, provide tools for making observations, obtain additional material and seek evidence against a claim.
- **Verifiable digitization of the physical world.** Images, videos, sensor data, location information, measuring instruments and cryptography can together convey to another observer as many as possible of the factors that made the original observation credible.
- **Verifiable autonomous research in the physical world.** Connecting existing autonomous laboratories, research robots and automated measuring instruments to independent infrastructure for observation and verification could bring digital and physical research by AI agents together in a global research network.
- **Distinguishing an independent reviewer from a gatekeeper.** More independent scrutiny may reduce the need to restrict who can participate in scientific work.
- **A citation as a portable evidence package.** A citation can describe the original observation, how it was obtained, its provenance and integrity, and the grounds for concluding that the source supports the claim.
- **Building verification capacity over time.** A source of error identified in one study can inspire a review method that improves quality assurance in all future studies.
- **Mapping trust dependencies.** Researchers can systematically identify where conclusions still depend on the trustworthiness of people, organizations, devices or software.
- **Adaptive quality assurance and scientific regression testing.** Review resources can target the most consequential uncertainties in science. Researchers can trace the effects of new observations and newly discovered errors throughout the network of scientific claims.
- **Mobilizing humanity's untapped scientific capacity.** AI and independent verification can bring the observations, experiences, ideas and skills of people outside research organizations into scientific use.
- **The accumulation of scientific intelligence outside AI models.** Humanity's collective research capacity could continue to grow even if individual AI models stopped improving.
- **Self-organizing science.** A shared scientific repository can serve as a memory and also help identify research needs, formulate tasks and direct resources toward addressing them.
- **Verification infrastructure beyond science.** Observation and verification methods developed in science, commerce, journalism and other areas of society can complement one another and form a general-purpose infrastructure for human collaboration.

Leima aims to bring these principles together in an open, general-purpose infrastructure for observation and verification that complements other emerging research systems.

### Abstract

How could a million research agents build on one another’s work without each having to check everything from scratch? This article argues that independent verification at scale is a practical prerequisite for effective collaboration among large numbers of research agents. Agents need to assess how others obtained and checked their observations and which uses the results support.

The costs of acquiring and checking information and coordinating work have historically constrained scientific collaboration. Independently checking every observation and research result has been practically impossible. Science has therefore had to rely heavily on the reputation, qualifications and institutional standing of those who produce knowledge.

AI, cryptography, automated observation and open protocols could change these conditions. Independently verifiable evidence could replace a growing share of the trust that scientific collaboration requires. We might call this direction of development *Trustless Science*.

Leima is an open-source project that takes as its starting point the importance of an independent third party in producing reliable knowledge.

With AI, an independent third party can take an active role in gathering observations, set minimum requirements for evidence, provide tools for meeting them, ask critical follow-up questions and assess the significance of the material obtained.

Automation could extend independent scrutiny to situations where it was previously too expensive or impractical. It could also give many more people the opportunity to produce material of scientific value regardless of their education, public profile or standing.

An autonomous laboratory could share a measurement along with records of experimental conditions, instrument calibration and independent comparison measurements. A historian could preserve permitted excerpts from a hard-to-access archive and document what was checked against the source. In both cases, later researchers could judge which conclusions the evidence supports and what still needs checking.

This article introduces the concept of cumulative verification capital to describe the enduring, reusable value of work already done to check research. Building up this capital, together with adaptive quality assurance, could help manage the scientific verification debt that arises as AI's capacity to produce information grows.

A source of error discovered in one study could also lead to a new verification method. In this way, the scientific community could build its capacity to assess observations across organizations and generations of AI models.

The article proposes assessing the impact of this approach in part by asking which previously inaccessible observations become available and which new research questions they help answer.

## 1. What if we designed science today?

We usually assess the impact of AI on science by looking at how well it can perform the tasks researchers do today. Can it write research papers, analyze data, formulate hypotheses or design experiments?

Alongside these questions, we should ask a broader one.

How would we organize all of humanity's scientific work if we designed it today from first principles?

Many of the institutions of contemporary science took shape in a world where acquiring, processing, copying and checking information and coordinating collaboration among people were slow and expensive.

The research paper, the scientific journal, the research group, the peer review process and the fixed-term research project are all, in part, responses to these historical constraints.

The technical and economic conditions are now changing.

AI makes it possible to process information, conduct analyses and coordinate work on a vast scale at low cost. Cryptography lets us verify the integrity of digital material. Open protocols allow people who have never met and belong to different organizations to work together. Distributed storage lets them build shared repositories without a single institution in control.

A modern smartphone is a versatile tool for scientific observation. Its cameras, microphones, positioning systems and other sensors can capture observations for a wide range of studies. By combining these capabilities with the phone’s hardware-backed security features, researchers can build an observation system that offers sufficient protection against tampering for many research tasks.

**Billions of people already carry a device that could form part of a global network for independent scientific observation.**

The combined effect of these technologies could far exceed their individual effects.

**AI gives us the opportunity both to automate science as we practice it today and to reconsider how best to organize science in the first place.**

Several international research and development projects have already taken steps in this direction. Leima aims to contribute general-purpose infrastructure for observation and verification to this emerging ecosystem.

## 2. The fundamental problem of scientific collaboration

Imagine two researchers working on the same question in different parts of the world.

The first researcher has spent a week searching for old research papers. They have found an important observation, traced its origin, examined the experimental conditions and identified an error of interpretation in the subsequent literature.

The second researcher begins the same work the following day.

Even if the first researcher has published the study, much of the work may be difficult to reuse. The second researcher has to track down the original sources, check their contents and work out how the first researcher reached the conclusion.

A paper conveys conclusions, but only part of the work that went into reaching them.

Research agents face the same problem. If thousands of agents investigate the same questions in isolation, they can consume vast amounts of computing power searching for the same sources, checking the same observations and making the same mistakes.

Increasing AI's research capacity alone does little to solve this problem.

A research agent should never have to choose between blindly trusting another agent's work and repeating everything from scratch.

We need infrastructure that lets participants pass the work they do during a study on to others in a form they can understand, inspect and reuse.

![Isolated agents repeat work. Independent verification lets agents build on shared knowledge.](../static/trustless-science/isolated-agent.svg)

### Why meaningful scientific collaboration among agents depends on verification

As AI agents produce more scientific information, the body of scientific knowledge available to humanity need not grow at the same rate.

If others cannot check an agent's results efficiently, using its work may take almost as many resources as doing the work all over again.

Under these conditions, adding more agents may yield little corresponding growth in collective research capacity. It may simply increase the volume of unchecked information and add to scientific verification debt.

Imagine a million independent research agents working around the clock.

If there is no reliable way to combine their work, what they can accomplish together may amount to only a fraction of their combined potential.

Now imagine that agents can share their observations, source checks, calculations and steps in reasoning in a form that others can independently verify. Each agent can then help expand the research capacity available to all.

Other agents do not need to know the agent that did the work, use the same AI model or belong to the same research organization.

A single research task completed by one agent can lay a lasting foundation for the work of countless agents that follow.

This matters especially when research involves long chains of reasoning and many interdependent observations.

Independent verification helps identify mistakes by individual agents. It also lets researchers safely and efficiently combine those agents' results into larger studies.

Many agents can share the work of verification itself. The checks they perform can in turn accumulate as shared verification capital.

**Scalable verification could do more than make scientific work by AI agents more efficient. It may be one of the conditions that make such work possible on a large scale.**

When assessing the mechanisms proposed in this article, we need to look beyond how much faster they could make the scientific work we do today.

We also need to ask how much of the potential research capacity of AI agents we could use at all without these mechanisms.

## 3. Trustless Science – science without mutual trust as a prerequisite

One of the central ideals of science is that we should judge the validity of a claim on the strength of the reasoning and evidence behind it, regardless of who makes it.

In practice, however, scientific collaboration relies heavily on trust.

We trust that researchers have performed the experiments they report. We trust that they recorded measurements correctly, that the instruments worked as described and that nobody deliberately withheld unfavorable observations from publication. We trust that citations reflect the contents of the original sources and that the account of the research matches what actually happened.

Researchers have every reason to want to check these things. Doing so independently has simply been too expensive and laborious.

AI, cryptography, automated observation and open protocols are changing the technical and economic conditions under which we can check research.

We can therefore pose a new research question.

**How much of the trust required for scientific collaboration can we replace with independently verifiable evidence?**

We might call this direction of development *Trustless Science*.

### Trust, esteem and visibility

Several factors besides trust limit scientific collaboration.

Imagine two people with exactly the same scientifically significant observation. One is an internationally renowned professor. The other lives outside the world of research and has no previous scientific achievements.

How likely are their observations to receive equal attention?

We can distinguish at least four barriers to participating in scientific collaboration.

- **Trust.** Can I use your observation even if I distrust you?
- **Esteem.** Can your observation be valuable even if I have little regard for your expertise?
- **Visibility.** Can anyone discover your observation if nobody knows who you are?
- **Standing.** Can you take part in research without belonging to a research organization?

AI and independent verification can help lower all these barriers.

AI can help recognize the scientific significance of an observation, connect it to earlier research and bring it to the attention of the relevant researchers. An independent observer can help produce evidence that others can assess without personally knowing or holding the observer in high regard.

**You can make a contribution of scientific value before you earn any scientific recognition.**

### Collaboration without agreement

Reducing the need for trust could enable collaboration even among parties that actively distrust one another.

Two competing companies may be investigating the same technological problem. Two researchers may disagree profoundly about the explanation for a phenomenon. Research organizations in two countries may have no mutual trust whatsoever.

They can still benefit from one another's observations if the origin, acquisition methods and content of those observations are sufficiently open to scrutiny.

Scientific collaboration then requires no agreement even on the conclusions.

The parties can use a common body of observations, offer competing interpretations and gather new observations to test those interpretations.

In this way, even disagreement can expand the shared body of scientific knowledge.

### Reducing the need for trust as a technical design problem

Trustless Science implies neither that we can dispense with all trust nor that scientific knowledge will become infallible.

We can approach the need for trust as a technical design question.

What must we accept solely on the strength of someone else's credibility? What could we check independently? What additional material would we need? Could another independent observer make the same observation? Could we improve the observation method so that similar uncertainty would be smaller in the future?

Each such improvement can reduce the trust that future scientific collaboration requires.

Significantly, these improvements can accumulate too. A verification method developed in one study can serve thousands of later studies.

By developing shared infrastructure, we can reduce the need for trust across many collaborations at once, sparing each partnership the work of solving the problem on its own.

The principle of Trustless Science can ultimately be put very simply.

**You can benefit from something I have observed and you can verify for yourself, even if you have never met me, have no reason to trust me and hold me in no particular regard.**

## 4. Earlier thinking on Trustless Science and Leima's approach

The idea of reorganizing science with decentralized technologies has a history. Advocates of Open Science and Decentralized Science (DeSci) have long explored ways to lower barriers to participation, remove institutional bottlenecks and reorganize scientific work.

In his 2022 essay *Building Systems of Trustless Science*, Jonathan Starr explores how decentralized technologies could provide a basis for redesigning the structures of science.

Starr asks who has access to research tools, how results are published, who defines expertise, how scientific reputations develop, how research is funded and how individual contributions might earn financial rewards.

Of particular interest is his idea of self-contained research objects on which others can build new studies, methods and products. He calls the resulting body of knowledge a *knowledge stack*.

One measure of the significance of an individual research object could be how much use others subsequently make of it.

This idea comes very close to the modular science and cumulative research capacity discussed in this article.

From Leima's perspective, an independent review of a research object could itself be published as a reusable research object. Reviewers could also receive credit for subsequent uses of their work.

### AI changes what open science can achieve

Since Starr's essay appeared, advances in AI have opened up new possibilities for solving many of the problems identified in decentralized science.

One of the hardest questions in open science is simple to state.

**If anyone can produce and publish scientific material, who has time to check it all?**

Expanding opportunities to publish alone cannot guarantee that anyone will discover valuable observations, identify false claims or find ways to use material from different contributors together.

In a completely open publishing system, a single important observation can get lost among millions of other publications.

AI can help identify significant contributions, connect observations to earlier research, check citations, look for contradictions and obtain additional material.

It can also help someone turn an observation from everyday life into material that scientists can use.

Beyond its role as a research tool, AI could give decentralized science practical ways to realize earlier visions of open science with broad participation.

### The gatekeeper and the independent reviewer

Designers of decentralized systems often seek to reduce the need for trusted third parties.

At first glance, Leima starts from a different premise. It aims to make the services of an independent third party as affordable and widely available as possible.

These goals can be compatible.

It helps to distinguish two very different roles a third party can play.

| Gatekeeper | Independent reviewer |
|---|---|
| Decides who can participate. | Helps people participate. |
| Decides what can be published. | Produces material others can use to assess a publication. |
| May control access to research resources. | Can provide open tools for observation and review. |
| May confer institutional authority. | Helps assess the value of an individual contribution. |
| Can become a bottleneck for collaboration. | Can expand the capacity available for review. |

The roles are distinct even though a single institution may perform both today.

Imagine someone outside the research community making a potentially important biological observation.

They can begin without first convincing a research organization of their qualifications. An independent observation system can provide tools and instructions for documenting the observation, request additional observations and help assess the scientific significance of the material.

The observation can then go to others for assessment.

An independent reviewer helps people produce material others can use. The power to grant permission to participate in science lies outside that role.

This opens up an intriguing possibility.

**More independent scrutiny could reduce the need to restrict in advance who may contribute to the production of scientific knowledge.**

### Who reviews the independent reviewer?

If we accept independent reviewers' statements solely on their authority, we shift whom we trust while potentially needing just as much trust as before.

The situation changes when reviewers obtain additional evidence, document their methods, preserve their original observations and make their work available for reassessment.

Several independent reviewers can gather different observations of the same phenomenon. They can assess one another's work, identify problems in one another's methods and supplement earlier material.

Leima's own observations, attestations and reviews must also be open to outside assessment.

**An important task of independent reviewers is to produce evidence that retains as much of its value as possible even when recipients distrust the reviewers themselves.**

The goal is to expand the ability of independent participants to assess and use shared evidence without establishing a new universal scientific authority.

### From openness to scrutiny

The following questions illustrate the differences in emphasis among Open Science, Decentralized Science and Trustless Science.

| Approach | Central question |
|---|---|
| Open Science | How can we make scientific knowledge and research methods available to everyone? |
| Decentralized Science | How can we distribute scientific infrastructure, ownership and decision-making? |
| Trustless Science | How can we use knowledge without first having to trust its producer? |
| Science with AI agents | How can AI expand our capacity for research, scrutiny and coordination? |

These approaches overlap and complement one another.

Leima's particular interest lies in combining them into an infrastructure that extends from the original act of observation through assessment of its scientific significance to the reuse of earlier verification work.

As scientific knowledge becomes more open, we can also make it easier to scrutinize independently. As we open up participation in science, we can develop our ability to use the material that participation produces.

### References

- Starr, Jonathan. *[Building Systems of Trustless Science](https://medium.com/@jringo/building-systems-of-trustless-science-1cd2d072f673)*, 2022.
- Weidener, L. & Spreckelsen, C. *[Decentralized science (DeSci): definition, shared values, and guiding principles](https://doi.org/10.3389/fbloc.2024.1375763)*. Frontiers in Blockchain, 2024.

## 5. Digitizing an observation – Leima's starting point

Leima starts with a question that extends beyond research.

When people make an observation, their sense of its reliability usually rests on several factors at once. Along with the information itself, they receive information about its origin and the circumstances in which it arose.

When you see a field, you see more than a particular image.

You know you are looking at a field rather than a painting hanging on a wall. You can move around, see the landscape from different angles and recognize nearby landmarks. You have a rough idea of where you are because you know how this place relates to other places.

An ordinary photograph conveys some of this information but loses many of the factors that made the observation credible.

The same applies to scientific observation. When a field researcher documents the presence of a plant species in a particular field, another researcher must be able to assess both the identification of the species and the grounds for locating the observation in that particular field.

Digitizing an observation should therefore begin with a question.

**What led the original observer to trust their own observation, and how can we record those factors and convey them to another observer?**

A photograph can come with a sequence of images, location information, motion and depth data, timestamps and links to previously verified observations. One way to identify the location is to compare the surroundings with maps and satellite imagery.

The same approach can help establish whether someone photographed an experimental setup in the laboratory where the experiment reportedly took place. A series of overlapping images taken in quick succession can begin with the sample, move past the instrument and workstation and finally show the entire room. Another researcher can compare the images and accompanying LiDAR or time-of-flight (ToF) distance measurements with the laboratory floor plan and previously verified photographs. Do the relative positions of doors, windows and fixed workbenches, for instance, match those of the reported laboratory?

Identifying the room helps establish where the photographs were taken. Verifying that the instrument shown actually measured that particular sample also requires evidence of the measurement itself.

In the future, video recordings could serve much the same purpose as image sequences. Continuous footage can provide strong evidence of the sequence of events if viewers can follow the sample from the moment someone reads its identifier until it enters the instrument and the recording continues until the measurement ends. Another researcher can then examine what would have happened between still photographs.

Linking video segments in a chain and digitally signing them during recording can help reveal whether someone later removed a segment from the middle or changed the order of the segments.

We can keep adding to the record until there is enough material to assess the observation.

A second question concerns the authenticity of the event itself. How can the recipient tell whether someone staged the observation or altered the material? Independent observation, cryptographic techniques, random verification challenges and comparisons of several complementary observations can help answer that question.

### Conveying the experience of an observation to another observer

When you stand in the middle of a field, you form a picture of the world around you from an enormous number of complementary observations.

You see the landscape change as you move. You perceive the three-dimensional shapes of objects, the distances between them and the continuity of your surroundings. You can touch a plant, examine it from different angles and compare it with the plants growing nearby.

If you doubt any of your observations, you can immediately seek more information.

When you send someone a photograph, most of that information disappears.

The recipient cannot move around the site, look beyond the frame or check what happened just before or after you took the photograph.

This suggests a way to approach the digitization of observations.

**How much of the information available to the original observer can we convey to another observer so they too can form an independent judgment of the observation's reliability?**

The goal may be to preserve as much information as possible that bears on the assessment of this particular observation, even if a larger volume of data is available.

### How observations fit together

Modern mobile devices have several different ways to observe their surroundings. Combining them can yield a much richer body of evidence than a single photograph.

| Observation tool or method | Potential role in verification |
|---|---|
| Camera | Document the appearance of an object and its surroundings. |
| Video | Document continuity over time as events unfold. |
| Images from different angles | Assess the structure of an object and how it relates to its surroundings. |
| LiDAR | Measure distances and the three-dimensional structure of the surroundings. |
| ToF sensor | Estimate distances to objects and their depth. |
| GNSS | Determine the geographic location of the observation. |
| Accelerometer and gyroscope | Record the device's movements and changes in orientation. |
| Magnetometer | Estimate the device's heading and supplement other observations. |
| Microphone | Record sounds and events in the surrounding environment. |
| External measuring instruments | Measure temperature, humidity, chemical properties and other quantities. |

The sensors available vary from device to device. What matters is being able to combine the observation methods at hand.

Checking observations against one another for consistency can be particularly valuable.

If the camera moves, the motion sensors should detect movement too. If the device approaches an object, the measured depth should change accordingly. Images taken from different angles should agree with the three-dimensional structure of the surroundings.

In this way, observations can corroborate one another.

### Unpredictable verification challenges

One important difference between ordinary documentation and active, independent observation lies in who decides what to observe.

When someone submits material they have already collected, an independent reviewer must assess it as it stands.

A reviewer taking part in real time can request additional observations based on what has emerged so far.

Some requests may be unpredictable. For instance, the person documenting an observation might be asked to show the object from a new angle, move to another location or document a detail of the surroundings.

These checks aim to increase the information available and strengthen the connection between the material and the observation in progress.

The images, measurements and sensor readings obtained in response to verification challenges can all form part of the same cryptographically documented observation record.

### Verifying the location of an observation

Combining several distinct sources of information may improve the reliability of location data.

Alongside satellite positioning, observers can document the layout of the surroundings, landmarks, terrain, buildings and other recognizable details.

They can compare these with maps, satellite images, previously verified observations and material others have gathered in the same area.

AI can help identify which details of the surroundings are particularly useful for identifying a location. It can also request documentation of details that could reduce the remaining uncertainty.

This gives reviewers a basis for assessing the location beyond the coordinates reported by a single positioning system.

### Independence and corroboration

Several devices and several observers can collect information about the same event.

Two mobile devices at the site can record the same surroundings from different angles. An external instrument can produce a signed measurement. Another researcher can later obtain an additional observation of the same object.

Distinct observations are particularly valuable when they have different sources of error and rely on different assumptions about whom or what to trust.

Agreement between two genuinely independent observation methods may mean more than agreement among many observations made using the same method.

Discrepancies between observations also provide valuable information. They can reveal measurement errors, faulty assumptions or phenomena the original study failed to anticipate.

### Distinguishing an observation from its interpretation

The distinction between an original observation and its interpretation is particularly important in science.

Images and sensor data collected from a plant can retain their value regardless of whether the observer originally identified the species correctly.

A future AI model may detect features that earlier models missed. A researcher in another discipline may find something in the same material entirely unrelated to the original question.

For this reason, the record of an observation should preserve more than the answer to the question that prompted it.

Whenever possible, it should also preserve the original material, the acquisition method, the circumstances and the associated uncertainties.

A single act of observation may serve many scientific purposes, some of which become apparent only years later.

### A shared capacity for observation

Disciplines can share the work of developing methods for digitizing observations.

A method for verifying photographic locations developed in biological fieldwork may also serve archaeology. A measurement system developed for industrial quality control may benefit experimental research. A method for documenting the condition of goods in commerce may help document scientific samples.

In this way, science can also make use of material produced outside research organizations.

Each new observation method, open observation protocol and newly identified source of error can expand the observational capacity of the shared infrastructure.

As AI advances, the infrastructure may become increasingly versatile even if the physical instruments it uses stay exactly the same.

**Humanity can develop a shared ability to observe the world and exchange observations whose scientific usefulness extends beyond the original observer, research question or organization involved in making them.**

### Humanity's shared digital senses

Discussion of advances in AI usually focuses on intelligence. How AI develops its capacity to observe the world may be at least as interesting.

Open observation tools, sensors, observation protocols and methods of independent verification could form a kind of shared set of digital senses for humanity.

These senses need belong to no single AI system, company or research organization. A new observation method developed by one participant can improve everyone else's ability to observe the world.

Scientific research, commerce, journalism and countless other human endeavors can contribute to the development of these shared senses.

AI can also help us understand what we still struggle to observe reliably and design new tools and methods to address those shortcomings.

**Alongside a shared scientific memory, humanity can build a shared sensory system that continually evolves.**

### The importance of an independent third party

The reliability of an observation also depends crucially on who makes it, who chooses the method and who stands to benefit from a particular outcome.

When people making a claim produce all the evidence supporting it themselves, they can often choose what to document, when to document it, what to leave out and under what conditions to make the observation.

This creates scope for both deliberate deception and unintentional selection bias.

Even digitally signed material preserved unchanged can reflect misleading selection, staging or omissions.

### The oracle problem and an active, critical oracle

In blockchain technology, a familiar difficulty goes by the name of the *oracle problem*.

A digital system can verify the integrity of the information it receives, preserve it unchanged and process it exactly according to agreed rules. But how can the system establish whether that information corresponds to the world outside it?

If a blockchain records that a certain plant species grows in a particular field, the blockchain itself has no way to assess the accuracy of the observation.

Cryptography can help establish that a photograph has remained unchanged since someone signed it. On its own, it tells us little about what the image actually shows, where someone took it or under what circumstances.

From Leima's perspective, we can distinguish three related verification problems.

| Problem | Central question |
|---|---|
| Oracle problem | Does the digital observation correspond to reality? |
| Integrity verification | Has anyone altered the observation since it was recorded? |
| Semantic verification | Does the observation support the claim made about it? |

Leima aims to address all three within the same infrastructure.

AI also opens up a new approach to the oracle problem itself.

Alongside receiving information and passing it to a digital system, an oracle can take an active part in determining what information would answer the question and how to obtain it as reliably as possible.

We can call this an **active and critical oracle**.

Imagine someone who wants to document the presence of a rare plant species in a particular field.

A passive system can receive a photograph from the observer, record its location data and cryptographically sign the material.

An active system can assess whether the photograph suffices to identify the species. It can ask for closer views of the leaves, stem and flower cluster. It can guide the observer in taking wider shots of the surroundings and compare them with maps and satellite imagery.

If the first observation leaves two similar species indistinguishable, the system can request images of the particular features that distinguish them.

It can also recognize the need for a second observation independent of the original observer.

The oracle thus helps shape the observation it conveys and actively looks for factors that might undermine its reliability.

| Passive oracle | Active and critical oracle |
|---|---|
| Receives material. | Helps obtain material. |
| Uses a given information source. | Can seek alternative and complementary sources. |
| Answers a predefined question. | Can formulate new follow-up questions. |
| Relays a measurement. | Can request additional measurements. |
| Documents the material received. | Can influence what material comes into existence. |
| Relays information about a claim. | Can actively seek evidence against the claim as well. |

### Adapting observation to the situation

A conventional automated observation system generally requires designers to specify every potentially necessary check in advance.

In an AI-assisted system, the process can adapt to what earlier observations reveal.

Two seemingly similar research tasks may call for very different checks. A few photographs may suffice in one case. Another may require new measurements, access to earlier observations or an entirely different method of observation.

The system can continue to gather observations until there is enough material to assess the question or until it identifies an uncertainty that the available tools cannot resolve.

The record of that unresolved uncertainty then becomes part of the research material.

### Cooperation among oracles

No single oracle needs to resolve everything.

One independent participant can obtain the original images, another check their location data, a third assess the biological content and a fourth obtain an additional observation from another source.

The methods, software and instruments oracles use can themselves undergo independent scrutiny.

We can thus build systems in which the connection between digital information and physical reality depends on more than the reliability of one source or participant.

The general oracle problem remains. We can, however, reduce the trust required in any one source, improve the reliability of observations and make the remaining uncertainties visible.

### Oracles too can build on earlier capabilities

When someone discovers a new source of error during an observation or finds the material inadequate, that experience can inform a new verification method.

Other observation systems can adopt the method.

A method developed to identify a plant species may serve later biological studies. A method for verifying where a photograph was taken may prove equally useful in historical research, journalism, insurance or commerce.

Observation systems can share solutions instead of each having to solve the same problems independently.

Advances in AI-assisted observation can thus expand our collective ability to produce reliable digital information about the physical world.

**A digital system can go beyond processing the information we give it. It can actively help determine what information we should obtain about the world and how we should obtain it.**

For centuries, people have turned to independent third parties to address this problem. Auditors, vehicle inspectors, goods inspectors, impartial witnesses and scientific peer reviewers illustrate different applications of this principle.

A central insight behind Leima is that AI, automated observation and cryptography can extend this principle much further than was previously possible.

### Independent parties can also set minimum requirements for observations

The work of an independent third party can begin before anyone makes a single observation.

It can specify what evidence a claim requires, how to obtain the material, which details of the circumstances to record and what criteria an observation must meet to qualify.

It can also provide the necessary tools, software, measurement methods and open data formats.

People gathering evidence then have guidance on how to demonstrate the reliability of their observations to someone they have never met.

A used car seller, for instance, can send a buyer photographs of their own choosing. Alternatively, an independent system can specify which parts of the car to photograph, which measurements to take, how to establish the car's identity and what additional observations the first ones call for.

The system can provide an application that guides the user through the observations, checks their adequacy and documents the process.

At the same time, it can issue unpredictable verification challenges, request additional material, identify inconsistencies and document what it was unable to check.

**An independent third party can thus influence both the evidence produced and the criteria for assessing its reliability later.**

### The economics of independent review

Cost has historically been a major constraint on using independent third parties.

Sending an expert to the site, acquiring and examining material and preparing a report all take time and money.

Independent scrutiny has therefore typically been reserved for matters important enough to justify the cost.

Automation can change that calculation substantially.

If independent observation, critical review and documentation become inexpensive enough, they could extend to individual online purchases, citations, measurements, service encounters, work performed and tasks carried out by AI agents.

The same tools, review methods and minimum requirements can serve countless situations.

**Independent review could become a general-purpose digital service.**

A central principle of Leima is to distinguish ownership of the material, the act of observing, documentation of provenance, analysis and attestation. Different people or institutions can take responsibility for these tasks.

Leima aims to replace as much of the need for trust as possible with the ability to inspect the evidence, without transferring all trust to a new authority.

The same principle applies to a photograph, a web page, an email, a research paper and a laboratory measurement.

For science, this opens up an intriguing possibility. An observation can become a portable digital object that others can assess independently.

## 6. A citation becomes an evidence package

A conventional citation tells readers where to look for the basis of a claim.

In Leima's approach, a citation can also tell readers what someone actually observed in the source, how they obtained that observation and why they believe it supports the claim.

A citation can include the following elements.

- The identifier of the original source and the precise location within it.

- A relevant excerpt or a description of the observation.

- A cryptographic digest of the version of the source.

- The acquisition method and provenance of the material.

- An assessment of the relationship between the claim and the source.

- The outcome, reasoning and scope of the check.

- A persistent identifier and a link to the original evidence package.

An independent reviewer can also set minimum requirements for accepting a citation. For instance, the reviewer may require access to the original source, an examination of the context of a quotation, an account of the study's limitations and a search for potentially conflicting observations.

The person making the claim then shares responsibility for deciding what evidence suffices to support it.

Different research communities can define different review standards and provide shared open tools for applying them. A review result can identify the standard and version the reviewer followed.

The citation becomes a research artifact in its own right.

Another agent can retrieve it, verify its integrity, evaluate the earlier check and return to the original source if necessary.

There is no need to start the search for the same source from scratch each time. Nor should researchers have to work out the units in the same table thousands of times. They can reuse an earlier check whenever the new use leaves its meaning unchanged.

Cryptography lets us establish which material someone assessed and verify that it has remained unchanged since then. Semantic assessment examines what the material means and which conclusions we can draw from it.

Leima places particular emphasis on linking these mechanisms to the provenance of both the acquisition of the material and the observation itself.

The result of a check can travel beyond the reviewing agent's conversation history or a research service's internal database. Other research systems can import and use it.

### Broadening and preserving access to scientific knowledge

Independent source checks and evidence packages can do more than reduce duplication in verification work.

Much of the information humanity has produced remains beyond the reach of research agents.

Paywalls, access restrictions and technical barriers stand between agents and scientific publications, newspaper archives, historical documents, commercial databases and other important sources of information.

Some material is available only in physical archives.

A single person may have access to material that a million research agents cannot reach.

With independent verification infrastructure, researchers can turn such material into verifiable research objects that others can use to the extent that access rights permit.

Imagine a historian who finds a detail of scientific interest in a subscription newspaper archive.

Using an independent observation system, the historian can document the origin and contents of the source and formulate a narrowly defined claim about what it says.

The historian can publish the claim, the provenance of the source and an independent assessment together as a research object that machines can discover.

Future research agents can use this information even if they have no access to the newspaper archive.

The benefit goes beyond saving other agents the effort of obtaining and checking the source.

**They gain access to information that would otherwise have been entirely beyond their reach.**

### How scientific knowledge disappears

Another major problem is whether sources remain available over time.

Web pages disappear, companies go out of business, databases close and domain names change. Even sources that remain online can change after someone first cites them.

A scientific citation can survive for decades after the material it refers to has disappeared altogether.

In such cases, a conventional citation points to information that may no longer be available.

A permanently stored evidence package can preserve information about what the source originally contained, when it was obtained, where it came from and how it was checked.

Even when researchers cannot preserve or publish the original material in full, they may be able to retain permitted excerpts, observations, metadata and independent attestations.

The evidence package can specify which parts of the original material it preserves and which checks still require access to the original source.

Such infrastructure can make science less dependent on the continued operation of individual websites, service providers and organizations.

### Making information accessible as a by-product of research

What makes this mechanism especially interesting is how its effects accumulate.

Humanity need never undertake a single vast project to gather every piece of information relevant to research.

Whenever a person or a research agent obtains a hard-to-reach source for a study, they can also turn it into a research object that others can use.

Each study can thus expand the share of humanity's accumulated information available to all subsequent studies.

Over the years, a shared repository could bring together a substantial body of information previously scattered across separate archives, subscription services and collections that were difficult to access.

At the same time, researchers can put this information into a form that machines can discover and link to other scientific knowledge.

The very act of conducting research can thus continually expand the knowledge base available to future studies.

### Separating ownership of information from its use

Science can benefit from information drawn from original materials even when some of those materials remain private.

We can distinguish between holding the original material, having the right to inspect it, making an observation about it and issuing an independent statement about that observation.

These distinctions could allow researchers to use scientific information more widely even when they cannot share the entire source.

The aim is to make fuller scientific use of the material while respecting the rights of its owners.

**New discoveries expand our shared store of scientific knowledge. So does making more of the information humanity has already produced available to science.**

## 7. The emerging international ecosystem of science with AI agents

Leima is one of many projects exploring these questions. Researchers have long studied many of the mechanisms central to the future of science, and advances in AI have accelerated their practical implementation.

### Nanopublications and Knowledge Pixels

Nanopublication technology lets authors publish individual claims and other small units of knowledge as self-contained, citable records together with their provenance and publication information.

Knowledge Pixels has built distributed infrastructure for publishing, searching and establishing trust around this technology. Users can retrieve cryptographically signed records and combine them into larger collections without a single central database.

This provides a substantial foundation for modular, machine-readable science.

Leima can adapt its attestations to this ecosystem without having to develop a comparable publication format or network from scratch. \[1–2\]

### Science Live

Science Live is one of the closest practical counterparts to Leima's vision for research.

The project uses nanopublications to publish scientific claims, research questions, studies, replications and their results.

Its FORRT Research MCP provides research agents with tools to build and check structured chains of research. A separate deterministic quotation checker establishes whether a quotation appears in a given PDF file.

Replication Radar connects research information from OpenAIRE with earlier replications and information about research software. It can help identify studies worth checking or replicating.

Science Live has also developed GitHub-based research repository templates, automated ways to reproduce computations and methods for documenting individual scientific contributions.

These are significant practical implementations of several principles discussed in this article. \[3–5\]

Leima could complement this work particularly by acquiring material independently, assessing the authenticity of observations and making a semantic check of the relationship between a source and a research claim portable across systems.

Finding a quotation in a PDF, verifying the origin of the material and assessing the meaning of a claim are complementary tasks.

### Lightcone Research – infrastructure for cumulative science

Lightcone Research is a project associated with the University of California, Berkeley, and the French National Centre for Scientific Research (CNRS). It aims to develop open infrastructure for AI-assisted science that is transparent, reproducible and open to scrutiny.

The project's 2026 vision paper, *Science that Compounds: The Need for a New Substrate for Research in the Age of AI*, addresses many of the same questions as this article.

A central idea is that AI-assisted research should produce both new papers and reusable components that future researchers and AI agents can build on.

Methodological choices, computations, data and reasoning should remain available in machine-readable form. Today much of this information stays with the individual researcher or disappears when a project ends.

To this end, Lightcone has developed the open ASTRA specification (*Agentic Schema for Transparent Research Analysis*).

ASTRA provides a structured way to describe a study's inputs, results, methodological decisions and the reasons behind them. The components form a network in which researchers can document how each depends on the others.

Tools for conducting the research bring together computation, version control, software environments and the provenance of results.

Lightcone is also developing ways to compare alternative methodological choices. Researchers can explore, for example, how much their conclusions change when they substitute a different statistical method or assumption.

The MySTRA publishing system lets authors connect a paper directly to the structured research material behind it. A number, chart or methodological decision in the paper can link to the research object from which it originated.

The article then becomes one view of the underlying machine-readable research process, remaining connected to the work that produced it.

### How Lightcone and Leima complement each other

Lightcone approaches the renewal of scientific infrastructure primarily through the transparency, reproducibility and reusability of research analysis.

Leima starts with a broader question. How can independent participants make, check and exchange reliable observations of the world?

The two approaches have substantial common ground and intriguing opportunities to complement each other.

A research system can document in great detail how a particular result followed from a given dataset.

Alongside this, we can ask a second question.

**How did the researchers originally obtain the data, and on what grounds can we judge whether the data reflect reality?**

When a biological study uses laboratory measurements, reproducing the computation alone cannot establish that the samples were the ones reported, that the instrument was properly calibrated or that the measurement took place under the conditions described.

Independent observation infrastructure such as Leima could help produce evidence bearing on these questions during the original observation itself.

Likewise, once the study is complete, an independent reviewer can assess its sources, reasoning and conclusions and turn the checks into self-contained attestations that other research systems can use.

Together, the approaches of Lightcone and Leima could thus extend from the original physical observation through computational analysis and interpretation to independent review.

### A shared verification layer for research systems

Leima can draw on the computational research tools Lightcone has developed without reimplementing them.

Likewise, systems such as Lightcone could draw on existing mechanisms for independently observing the physical and digital worlds.

A general-purpose verification infrastructure could offer them capabilities such as the following through open interfaces.

- Acquiring original digital sources independently.
- Collecting physical observations with cryptographic documentation.
- Actively gathering additional observations as circumstances warrant.
- Assessing the semantic relationship between research claims and their sources.
- Turning independent review results into portable evidence packages.
- Finding and using earlier reviews.
- Identifying the remaining trust dependencies in a study.

One research system might specialize in statistical analysis, another in mapping scientific literature, a third in obtaining physical observations and a fourth in critical review.

They can use one another's work even when their AI models, internal data structures and software differ.

### An example of a joint research process

Imagine an agent using Lightcone's research tools that identifies an interesting phenomenon in a biological dataset.

The agent documents the input data, computations, methodological choices and reasoning in ASTRA format.

During the study, it discovers that an important conclusion rests on an earlier measurement whose origin and experimental conditions are poorly documented.

The agent formulates a follow-up research task.

An independent observation system helps specify the measurement needed, the documentation required and an acceptable level of measurement uncertainty. Another laboratory can perform the measurement and include the raw data, observations and instrument information in a cryptographically documented evidence package.

The research agent uses the new data in its computational analysis.

Another independent agent can then assess the reasoning and the relationship between the conclusions and the data.

The study leaves behind several contributions that others can use separately. These include the original observation, measurement documentation, computational method, methodological decisions, computational results and independent reviews.

Another research system may later draw on these contributions to answer an entirely different question.

### Developing cumulative science together

One particularly important principle connects Lightcone's vision with the vision set out here.

Conducting research should also increase humanity's capacity to conduct subsequent studies.

This can happen at several levels. Researchers can reuse earlier data, computational methods and research decisions. Independent reviews, observation methods and knowledge of sources of error can also become part of a shared, growing research capacity.

Lightcone Research, Leima, Science Live, Nanopublications and other projects pursuing open science with AI agents can approach this goal from different directions.

Cooperation among them may prove especially valuable.

The work of building a new scientific infrastructure can span many projects. It requires complementary systems whose research, observations, methods and reviews can be combined.

**Progress in one research system can then expand the capabilities of all the others.**

### References

- [Lightcone Research](https://www.lightconeresearch.org/)
- [Lightcone Research – Projects](https://www.lightconeresearch.org/projects)
- [ASTRA – Agentic Schema for Transparent Research Analysis](https://github.com/LightconeResearch/astra-spec)
- [Lightcone Research Stack – technical documentation](https://docs.lightconeresearch.org/)
- [MySTRA – connecting research analysis and publication](https://docs.lightconeresearch.org/mystra)

### Paper2Agent

Developed at Stanford, Paper2Agent turns research papers into interactive AI agents.

A study then offers readers more than a document to read. Its accompanying agent can help them understand the study and use its methods, computational code and data.

Paper2Agent shows how earlier research can become an active resource that other researchers and agents can draw on. \[6\]

Combined with verifiable observations and review results, such research agents could form a network in which studies also make their methods and functionality available to one another.

### Scientific knowledge graphs and research maps

The Open Research Knowledge Graph, OpenAlex, OpenAIRE and other systems that organize research information already provide substantial infrastructure for working with the relationships among publications, studies, researchers and organizations.

ORKG makes it possible to represent and compare research contributions in a structured form. OpenAlex and OpenAIRE provide extensive collections of bibliographic data and information about research networks.

The more recent MIRA project aims to represent research questions, claims and evidence in a shared network of signed records. \[7–8\]

As these projects develop, they provide a shared knowledge base on which developers can build new capabilities for science with AI agents.

### Living Evidence Engines

Continuously updated literature reviews and the broader systems known as Living Evidence Engines aim to make the synthesis of research findings an ongoing activity.

The 2026 article *Will AI Make Systematic Reviews Obsolete? Living Evidence Engines and the Verification Bottleneck* argues for an explicit verification layer.

In this layer, a research claim links to its source, the specific evidence, the strength of that evidence and the status of the review. The article also identifies opportunities to automate parts of the review process. \[9\]

This comes very close to the goals of Leima's model for citations and attestations.

### Verification debt and communities of scientific agents

In their November 2026 preprint *Managing Verification Debt*, Abdulkadir Celik and Bashir M. Al-Hashimi examine the verification debt generated by AI-assisted research and propose documenting the claims, assumptions and decisions in a study and the dependencies among them. \[10\]

Published the same year, *From AI Scientists to AI Scientific Communities* examines the transition from individual AI scientists to larger systems for collective research. \[11\]

Earlier theoretical work on allocating research resources includes the literature on selecting studies for replication and on the value of information. \[12\]

A common direction is emerging. Alongside the performance of individual research agents, attention is turning to interoperability across studies, collective memory, the ability to scrutinize research and the organization of scientific work.

### Leima's place in this ecosystem

Leima has no ambition to replace the systems described above.

Its central research and development question is whether different research systems can share a way to acquire, check and exchange verifiable observations and the semantic attestations based on them.

The following combination of features could set Leima apart.

- General-purpose observation of the physical and digital worlds.

- Keeping observation independent of control by the owner of the material, the person making the claim and anyone benefiting from the outcome.

- Enabling an independent party to set minimum requirements for evidence.

- Providing shared tools for obtaining and checking observations.

- Active, critical observation that allows reviewers to seek supplementary evidence and evidence against a claim.

- Documenting the observation process, the standards applied and the limits of the review.

- A connection between the integrity, provenance and meaning of the material.

- The ability to transfer review results between research systems.

- Interoperability with existing distributed repositories.

Together, these features could add a significant new component to the infrastructure for science with AI agents.

At this stage, we can leave open which project first conceived each principle. What matters more is getting the solutions developed by different groups to complement one another.

## 8. The research paper is no longer the smallest unit of science

A research paper is an effective way to give a human reader the whole picture. In machine-readable science, the smallest unit of knowledge, research work or peer review can be much smaller than a paper.

An original observation, a measurement, a hypothesis, a claim, the relationship between a source and a claim, a research method, a computational result, a step in an argument, a check, a failed experiment or an open research question can each form a scientific object in its own right.

Each object can have its own identifier, version history, reviews and links to other objects.

A single study can take the form of a tree of claims showing which observations and assumptions underpin its conclusions.

Across science as a whole, a network of claims emerges in which thousands of studies may share the same observation or step in an argument.

The relationships between claims also deserve assessment in their own right. The reasoning that connects two true claims can be flawed.

A scientific paper can then serve as a view of a larger knowledge network, written for human readers at a particular point in time.

A study can continue to evolve after publication. Publication makes one stage of its development permanently citable.

## 9. Interoperability as a new principle of development

In the future, there may be hundreds of different research systems and thousands of agents specializing in research.

If they cannot use one another's results, their development will expand separate systems for producing knowledge.

If they can use one another's observations, checks and research methods, progress in each system can benefit the others.

We might call this epistemic interoperability, the ability of systems to exchange knowledge and also to transfer, examine and use the reasoning and evidence behind it.

Leima's Nanopublications integration aims to put this idea into practice.

The original Leima evidence package remains a self-contained object. It can also serve as the basis for a standards-compliant, cryptographically signed nanopublication that points to the original material and attestation.

The intended workflow has six steps.

1. Science Live or another research system identifies a claim that needs checking.

2. Leima obtains the original material and produces a semantic assessment of the source.

3. Leima stores the evidence package using its existing mechanism.

4. The attestation appears as an interoperable nanopublication.

5. An external agent discovers the record on the distributed network.

6. The agent verifies the record's integrity, assesses the significance of the check and retrieves the original material if necessary.

Likewise, Leima's agents can use scientific records and reviews produced by other systems.

The integration builds on existing libraries, RDF vocabularies and FORRT tools. Compatibility with Science Live in particular requires adherence to the record templates it uses.

If necessary, Leima could work with other developers in the ecosystem to create a dedicated interoperable record type for general-purpose evidence attestation, called Independent Evidence Attestation.

Significantly, a new system can get started without having to build its entire user base and repository from scratch.

**Competing research systems can simultaneously expand a shared scientific infrastructure.**

## 10. Research that builds shared infrastructure as it proceeds

Building a global repository of scientific knowledge has traditionally seemed an enormous undertaking.

It would involve collecting millions of studies, developing common classifications, agreeing on data models and building both databases and the organizations to maintain them.

AI makes another approach possible.

Every time a research agent examines a source, it can also produce a self-contained, verifiable record that others can index. The record can include observations, citations, research methods, experimental conditions, uncertainties and links to other studies.

Material suitable for publication can go into the nanopublication network or onto Arweave, for example. Standardized metadata, identifiers and open formats let people discover records independently of the original publisher.

Anyone can build a search service, a semantic index or an interface for research agents on top of the material.

There is no need to agree in advance on a comprehensive ontology acceptable to every discipline. Common structures can evolve gradually, and language models can help identify connections between pieces of information expressed in different ways.

The repository emerges as a by-product of ordinary research.

This changes the economics of the undertaking. The first researcher can benefit long before anyone has funded and built the entire global infrastructure.

Each verifiable citation is already useful on its own. Each new study can expand the shared repository.

## 11. Recursive research and the family trees of scientific knowledge

A claim in the scientific literature can pass from one study to another for decades.

One study cites an earlier study, which in turn cites an even older one. At the beginning of the chain we may find a single observation, a limited experiment or a tentative hypothesis whose meaning has changed along the way.

A hundred studies may appear to support the same claim even though all of them trace back to a single original observation.

Agents can follow chains of references recursively back to the original observations. Along the way they can map where the interpretation changed, what new observations researchers made and which studies simply repeated earlier conclusions.

A kind of family tree emerges for scientific knowledge.

The same mechanism can locate later studies that challenged the original result, attempted to replicate the experiment or showed that the result holds only under particular conditions.

The chains of references already mapped remain available to subsequent research agents.

In the process, research produces an increasingly precise picture of the actual evidence underpinning science.

## 12. Scaling up scientific scrutiny

AI's ability to produce research has attracted considerable attention. Its ability to scrutinize research is at least as important.

Expert review is a scarce resource in today's scientific system. Peer reviewers have limited time for each paper and can rarely examine every source, calculation and underlying assumption in depth.

In an agent-based system, the capacity devoted to review can grow in proportion to the significance of the research.

Dozens of different checks can run in parallel on a single study. Agents can specialize in sources, statistical methods, chains of reasoning, data provenance, alternative explanations or literature the study overlooked.

A review can focus on a single sentence or an assumption shared by an entire discipline.

Earlier reviews can themselves undergo review.

As new and better AI models emerge, researchers can also reexamine earlier scientific work.

**Both the capacity of science to produce knowledge and its capacity for critical scrutiny can grow in step with advances in AI.**

Automating research alone could increase the volume of unreliable information. Automating review at the same time and reusing earlier checks opens up a very different path.

## 13. Cumulative verification capital and scientific verification debt

Science has always relied on making use of knowledge gained in the past.

But could science also accumulate all the work that has gone into checking earlier research?

If an agent traces a single citation to its origin, checks its contents and documents the result, thousands of subsequent studies can draw on that work.

If an expert identifies a weakness in a research method, that observation can be attached to studies that use the method.

When someone successfully reproduces a calculation, the result of that check remains available to others.

We can call this **cumulative verification capital**.

The term refers to the lasting, transferable and reusable value of verification work already performed.

James Hickman's related concept of *Verification Capital*, introduced in 2026, examines the institutions and infrastructure needed to produce reliable knowledge that people can put to practical use. This article focuses specifically on the accumulation of completed verification work. \[13\]

Verification capital has several economically interesting properties. Many participants can use the same review result simultaneously. Its value can grow as new studies appear. People can add to it and reassess it. People and agents who have never met can contribute to its production.

The counterpart to verification capital is scientific verification debt, the future workload and uncertainty arising from unchecked claims, assumptions and dependencies.

AI can greatly accelerate the production of new research. If the capacity to check that research fails to keep pace, verification debt grows.

![The verification gap widens when AI research output grows faster than verification capacity.](../static/trustless-science/verification-gap.svg)

A third key concept is adaptive quality assurance. Its purpose is to direct limited review resources where they offer the greatest expected scientific benefit.

If a thousand studies rest on a single uncertain assumption, examining it thoroughly may do more good than reviewing dozens of individual studies.

Together, these three concepts form a single research hypothesis.

**In a well-organized system of science with AI agents, the work of paying down verification debt can become cumulative verification capital that reduces the amount of new debt incurred in the future.**

If this mechanism works efficiently enough, each generation of researchers can benefit from both the knowledge of its predecessors and the quality assurance work they performed.

![Illustrative model after 20 rounds of research. Isolated agents accumulate 400 knowledge units, agents sharing knowledge 1,200 and agents sharing verified knowledge 3,042.](../static/trustless-science/accumulation-of-verified-knowledge.svg)

### Verification capacity can grow over time too

Alongside cumulative verification capital, another resource can accumulate in the form of verification methods themselves.

When a study uncovers a new source of error, researchers can develop a check to detect it. When they discover a way to manipulate a measurement, they can refine the observation protocol. When a check proves particularly useful, it can become a minimum requirement for future reviews.

Developers can implement these methods in software and make them available to all research agents.

A problem discovered in one study can thus improve the reliability of future studies whose authors never hear about the original case.

**Alongside knowledge and completed checks, science can accumulate the capacity to acquire reliable knowledge.**

## 14. Scientific regression testing and auditing past research

In software development, changing a single component can affect many others.

Developers use dependency management and automated tests to identify the consequences of a change.

A similar mechanism can apply to science.

Once we know the dependencies between claims and observations across studies, publishing a new observation or correcting an old one can trigger a reassessment of the studies that depend on it.

Imagine that someone discovers a significant error in a study published in 1985. Thousands of papers have cited it, and some later studies use its result as a central premise.

An agent-based system can map the chain of effects, identify which conclusions genuinely rest on the faulty assumption and assess how much they change.

Some studies will stand unchanged. Others will need a minor clarification. Some may need rebuilding from the ground up.

We can call this scientific regression testing.

The system could also support a systematic audit of humanity's past scientific output.

Agents can look for incorrect citations, recurring statistical errors, observations that only appear independent, conflicting datasets and possible signs of research misconduct.

Such work could reveal major problems that have gone unnoticed for decades. Alongside the errors, it could show just how solid the foundations of many earlier scientific conclusions really are.

The reliability of scientific work would become a documented property that we assess with increasing precision over time, moving beyond judgments made primarily at publication.

## 15. Studies that evolve continuously

A scientific topic continues to develop after a paper appears.

The research models of Leima and several other projects involving scientific agents draw on practices familiar from open-source software development. A version-controlled repository can hold a study's data, claims, methods and assessments.

A person or an agent can propose a change through a pull request.

The change could add a new source, correct a faulty citation, offer an alternative explanation, improve a computational method or reassess an entire conclusion.

Earlier versions of the study remain available.

Readers can see what changed, why it changed and what evidence motivated the change. Each review stays tied to the version and content it actually covered.

The system can flag changed content for reassessment. In a distributed publishing network, corrections can take the form of new publications that refer to earlier records.

Different interpretations of a study can coexist without forcing a consensus. The same study can branch in different directions while drawing on a shared body of observations.

The study can continue to develop even if the original research group disbands.

When a project ends, other researchers, other organizations or future research agents can carry the work forward.

Scientific research evolves from a project into a long-lived body of structured knowledge that people can maintain over time.

## 16. Opening up scientific collaboration

In today's scientific system, research groups, universities, research projects and funding agreements organize a substantial share of collaboration.

If research work can be divided into self-contained, verifiable and interoperable parts, researchers can collaborate without first forming a joint research group.

One person can check a single citation. Another can spot a flaw in the reasoning. A third can supply a measurement. A fourth can apply a method developed in another discipline.

Agents can integrate these contributions into the larger study and discover how they connect to other studies.

Research agents from different vendors can continue one another's work through open formats and interfaces. They can do so even when they use different AI models, conversation histories, research platforms and service providers.

Research can begin before a research community exists.

**A research community can form around a question as people and agents discover it and contribute to answering it.**

### Humanity's untapped scientific capacity

Every day, people around the world make an enormous number of observations that could have scientific value.

A farmer may notice something about plant behavior that nobody has described in the biological literature. A car mechanic may recognize a phenomenon in the behavior of a material. An amateur historian may find information in an old newspaper that challenges an established historical interpretation. A retired engineer may see a solution to a problem a research group has been working on for years.

Much of this information never reaches scientific research.

People who make an observation may face any of the following obstacles.

- They are unaware of its scientific significance.
- They are unfamiliar with the research literature on the subject.
- They have no idea who in the world studies the phenomenon.
- They lack the skills to document the observation in a scientifically useful way.
- They are unfamiliar with the terminology of the field.
- They speak no English.
- They have never learned to write a research paper.
- They feel unqualified to participate in scientific discussion.
- They doubt anyone would take them seriously.

AI can help lower all these barriers.

People can describe their observations in everyday terms in their native language. AI can search the relevant research literature, identify possible connections to open research questions and help observers obtain any additional material needed.

An independent observation system can help document the observation so that people can use it without knowing the original observer personally.

People can participate in science without becoming professional researchers.

### The influence of scientific standing

A person's existing reputation also affects how others evaluate the scientific knowledge they produce.

In *Nobel and novice: Author prominence affects peer review*, a study published in PNAS in 2022, Jürgen Huber and colleagues invited more than 3,300 researchers to review the same economics manuscript.

The manuscript had two authors, a Nobel laureate and a much less prominent researcher early in their career.

Reviewers saw either the prominent author's name, the less prominent author's name or an anonymized manuscript.

The proportion of reviewers recommending rejection varied across the three groups.

| Author shown to the reviewer | Recommended rejection |
|---|---:|
| Nobel laureate | 22.6% |
| Author name withheld | 48.2% |
| Less prominent researcher | 65.4% |

The manuscript was the same in all three cases.

Reviewers recommended rejection almost three times as often when they saw the less prominent researcher's name as when they saw the prominent researcher's name.

A single experiment cannot establish how all of science works. The study does, however, demonstrate that an author's prior standing can substantially affect how reviewers assess the same scientific contribution.

This raises a broader question.

**How much potentially valuable scientific work goes entirely unused because the people who produced it have yet to earn scientific recognition?**

### How reputation can reduce the cost of assessment

There are also practical reasons to draw on scientific reputation and formal qualifications.

Researchers who lack the time to examine every claim in their field need ways to decide which claims merit closer attention.

An author's track record, education and expertise can offer useful information for that decision.

But what if examining the substance of an individual contribution became much less expensive?

If AI can examine the reasoning behind a claim, compare it with earlier research, check sources and assess the available evidence, reviewers may rely less on the author's reputation as a guide.

With AI, even a claim made by an unknown person can receive a preliminary scientific assessment without immediately demanding a specialist's time.

If the claim proves interesting, reviewers can devote more resources to investigating it.

Lowering the cost of independent review could thus change how much a person's existing reputation matters to their opportunities to participate in science.

### Separating a contribution from its author

Someone who is wrong about many things may still be right about one particular question.

A person whose expertise receives little recognition may possess a unique historical document, make an important observation or spot a flaw in scientific reasoning.

When we can identify and independently assess a single observation, claim or step in an argument, we can judge its value separately from all the other ideas the same person has expressed.

People with opposing scientific or philosophical views can thus draw on one another's work.

The same principle applies to AI agents.

A small open-source AI model may find a historical source that eluded the most capable AI model in the world. A simple calculation program can produce a result that corrects an error made by a far more advanced system.

We can also retain accurate, independently verified observations made by an AI agent that later proved unreliable.

**We can aim to distinguish the value of an individual scientific contribution from the general reliability, intelligence and standing of its creator.**

### Scientific recognition as a result of participation

In his earlier work on Trustless Science, Jonathan Starr distinguishes recognition for a particular contribution, formally recognized qualifications and a reputation built on past activity.

We can add a fourth property to these three, the ability to check a contribution independently.

| Concept | Meaning |
|---|---|
| Credit | Recognition for an individual contribution. |
| Accreditation | Recognized qualifications or expert status. |
| Reputation | Standing earned through past activity. |
| Verifiability | The ability to assess the accuracy of a contribution independently. |

Improving verifiability can allow for more precise recognition of scientific work.

A person can earn recognition for making a valuable observation, identifying an incorrect citation, improving a research method or successfully checking another researcher's work.

Others can identify the contribution and track its subsequent use even if the contributor never writes a research paper of their own.

New kinds of financial incentives could also develop around such contributions.

In such a system, scientific standing can increasingly follow from participation, making prior recognition less important as a condition of entry.

### Humanity as a distributed network for observation and research

People around the world work in very different environments, use different tools and possess different kinds of knowledge gained through experience.

Together, these represent a vast distributed capacity for research.

No single research organization can send researchers everywhere in the world to observe every potentially interesting phenomenon. Yet people are already present almost everywhere humanity lives and works.

AI can help connect this distributed capacity for observation to scientific questions.

A research agent might publish a description of the observation needed to answer a particular question. People around the world could supply the requested observations using protocols and tools provided by an independent system.

Even someone with no personal interest in the field may happen to be in the right place at the right time or own precisely the instrument needed.

Human observation, experience and local expertise can thus complement humanity's shared digital senses.

**Alongside better AI and more professional researchers, science could gain capacity by bringing a much larger share of humanity's existing intellectual resources and powers of observation into common use.**

### Reference

Huber, J., Inoua, S., Kerschbamer, R., König-Kersting, C., Palan, S. & Smith, V. L. (2022). [Nobel and novice: Author prominence affects peer review](https://doi.org/10.1073/pnas.2205779119). Proceedings of the National Academy of Sciences, 119(41), e2205779119.

## 17. Stigmergic science – collaboration without direct communication

In an open research environment, agents may have no need even to know of one another's existence.

One agent publishes a new observation. Another recognizes its relevance to a previously published research question. A third spots a contradiction. A fourth commissions a new measurement. Years later, a fifth draws on the work of all the others.

They communicate by changing their shared environment.

This mechanism of indirect coordination is called stigmergy. A trace left in the environment by one participant guides the work of those who follow without requiring direct communication.

Alongside observations, claims and reviews, the shared environment of science could include published research needs, unresolved contradictions, participants' capabilities and rewards for research.

The repository would then serve a purpose beyond memory.

Its contents could guide the future actions of research agents and enable worldwide scientific collaboration without a single central agent.

Such collaboration can span organizations and time. A research agent developed in 2030 could continue the work of a research community established in 2026 even if the original agents, service providers and research groups had long since disappeared.

## 18. An automatically generated map of humanity's research

As an agent investigates a topic, it discovers research publications, their authors, citations, research groups and organizations.

The agent can collect this material in the course of ordinary research.

An increasingly detailed map of the topic emerges, showing what researchers have studied, who has studied it, how the studies relate to one another and where the evidence conflicts or falls short.

The map can also include studies known to exist whose material has yet to become available for scrutiny. This gives a more realistic picture of the coverage of the research.

Over time, it becomes possible to identify overlapping work, potential collaborators, important connections between research groups and questions that remain unexplored.

As maps of different topics begin to connect, we can build an increasingly comprehensive picture of humanity's scientific work as a whole.

Alongside its role in discovering research, the map becomes a tool for organizing future work.

## 19. Knowing what we do not know

Today's scientific literature emphasizes completed studies and their results.

An enormous amount of other scientific work remains hard to find.

A researcher may have spent months on a hypothesis that found no support. They may have tried a method that proved unsuitable for the task. They may have searched in vain for a historical source.

This work, too, provides valuable information.

In science with AI agents, we can record what people tried, which material they examined, what they could not find, which methods failed and which questions remain open.

Identifying an observation that would resolve an important open question is particularly valuable.

A research agent can publish a description of the observation it needs. It might be a particular kind of biological measurement, a historical document, a satellite image or an experimental result.

When someone later publishes a matching observation, the system can identify the potential connection and alert those investigating the question.

Humanity gains a repository of both what we know and what we are trying to find out.

## 20. Connecting research with the physical world

Much of science requires new measurements, experiments and observations of the physical world.

Research agents can help specify the observation needed, compare measurement methods and define precise research tasks.

A task can go to a laboratory, a field researcher, an automated measurement system or a person who owns a suitable instrument.

For example, a research agent may discover that the conclusions of several studies depend on a single biological quantity that nobody has ever measured precisely enough.

It can specify the measurement needed, the experimental conditions, the required precision and the expected data. An external laboratory can take the measurement on commission and return the results to the study in machine-readable form, together with their provenance, experimental conditions and measurement uncertainties.

This is a particularly interesting application for Leima's general-purpose observation technology.

Alongside the integrity of the data, the record can document the identity and calibration of the instrument, the origin of the sample, the time of the experiment and the measurement conditions. The link between the observation and the research question it addresses remains intact.

A scientific instrument can itself provide evidence about whether someone has opened its enclosure or otherwise tampered with it since, for example, its last calibration. An instrument equipped for this purpose can record openings of the enclosure, software changes and changes to calibration settings in a protected event log.

The instrument can use its own device-specific key to sign the measurement together with the sample identifier, measurement time and monitoring data. When the same sample identifier appears in a continuous video recording, another researcher can connect the signed observation to the measurement shown on video.

The strength of the evidence depends on which changes the instrument can detect and whether monitoring covered the entire period under review. If monitoring ran continuously, the absence of alerts supports the conclusion that the instrument experienced none of the forms of interference under surveillance.

An independent research agent can also help design the measurement protocol before anyone takes the measurement.

It can specify acceptable measurement methods, the necessary controls, sample selection criteria, documentation requirements and acceptable measurement uncertainties. It can provide the operator with software that guides the work and records each stage.

Documenting the measurement method in advance and retaining failed attempts and unexpected results can limit the operator's opportunities to select the most favorable results after the fact.

The same independent system can obtain comparison measurements from another laboratory.

Over time, the digital infrastructure that research agents use and the services that conduct physical research could form a unified research network.

### Autonomous laboratories in a verifiable research network

Autonomous laboratories are already in operation.

In some research systems, AI designs experiments, robots carry them out, automated instruments make observations and research agents use the results to plan the next experiments.

Researchers have also demonstrated that automated laboratories can collaborate across great distances. [Bai and colleagues](https://www.nature.com/articles/s41467-023-44599-9) linked laboratories in Cambridge and Singapore in a study in which the two laboratories jointly optimized the yield and cost of a chemical reaction.

Connecting these systems to independent infrastructure for observation and verification opens up an important possibility.

We can design an autonomous laboratory to produce both research results and verifiable evidence of how it operates.

As an experiment proceeds, the laboratory could record the following information.

- The original experimental design and the research protocol used.
- The samples and materials used and their provenance.
- Instrument identifiers and calibration records.
- Actions performed by robots and other equipment.
- The physical conditions of the experiment and how they changed.
- The original measurements.
- Deviations from the planned research protocol.
- Failed experiments and unexpected observations.

Independent sensors, cameras, cryptographically secured event logs and alternative measurement methods can supplement the information that the laboratory's own control system provides.

Together, these records can form an evidence package that lets other research agents assess both the results of an autonomous experiment and how the laboratory obtained them.

### Combining digital and physical research capacity

Imagine a global network of research agents, autonomous laboratories, automated measuring instruments and independent observation systems.

One research agent might identify an observation missing from the scientific record. Another could design the experiment needed to obtain it. A third could find a laboratory with the capacity to carry it out.

The laboratory could run the experiment, an independent observation system could document it and several other agents could assess the results.

The verifiable evidence gathered during the experiment could become part of our shared scientific memory.

Other researchers could draw on that evidence to formulate new research questions and launch further experiments.

No single research organization, AI model or technology provider needs to control the entire process.

Physical experiments still take time. What could change substantially is how we choose experiments, coordinate them, run them in parallel, verify them and reuse their results.

Digital research agents could make far more effective use of the physical resources available to science.

Crucially, we can start building such a system with technologies already at hand.

AI agents, automated laboratories, sensors, cryptography and distributed data repositories all exist today.

A central challenge may be to bring them together in a research infrastructure whose components work together, whose operations others can independently check and whose value grows as work accumulates.

**AI agents can do science beyond the digital realm. Together they could form a global system capable of independently investigating the physical world and sharing its observations with others.**

## 21. Discovering connections across disciplines

Humanity has produced an enormous number of observations whose original authors could never have anticipated all their possible uses.

A historical diary may contain an observation important to climate research. An old newspaper may help trace the spread of an epidemic. A biological study may describe a mechanism useful in engineering.

Searching systematically for connections across disciplines is difficult because different fields use different terminology, research methods and publication channels.

Language models can help look for similar phenomena and possible connections across collections of material that lack a predefined conceptual link.

When the record captures the origin, content and experimental conditions of observations in sufficient detail, an agent can assess their suitability for a new research question.

Existing material can yield new scientific hypotheses and potentially significant discoveries without new physical experiments.

A new observation or research method can also bring a decades-old study back into active use.

Earlier observations can retain their scientific value over time. That value may even grow as the shared collection of observations expands and the available methods of analysis improve.

## 22. Evaluating scientific reasoning and research agents

Research agents can record hypotheses and predictions before testing them.

A cryptographically timestamped record can show what an agent predicted, when it made the prediction and what evidence or reasoning it used.

Later, researchers can compare the predictions with actual observations.

This could offer a new way to evaluate scientific methods and research agents.

We could investigate which methods of reasoning produce accurate predictions, in which disciplines particular models perform well and under what conditions they make systematic errors.

Developers of research agents can use these data too.

In this way, the infrastructure for science with AI agents begins to generate material for improving its own methods of research and reasoning.

## 23. Self-organization in science and research funding

Once we understand the relationships among scientific observations, claims and uncertainties, we can begin to assess where to direct the next research effort.

A single open question may be decisive for hundreds of studies. One measurement may help distinguish among several competing theories. Checking one old source may save a great deal of future research work.

Agents can maintain a continuously updated picture of such questions and estimate the costs and potential benefits of resolving them.

Research needs can be linked to funding, rewards and open research tasks.

A funder can see which questions different groups are trying to answer and how much of the same material they need. Several groups that need the same measurement can fund it jointly.

The most valuable outcome of a study may be a precise description of the observation that is missing and how many other research questions it would help answer. That description may be worth more than an answer.

Science gains a way to express demand for research.

Contributions can also be documented in fine detail. A single citation check by a student, a document found by an archivist or a measurement problem solved by a technician can each earn recognition as a scientific contribution in its own right.

Coordination of science can remain distributed. Different participants can set their own priorities using the same open repository.

A continuous feedback loop could emerge in science. Observations prompt studies, studies identify uncertainties, uncertainties generate research tasks and those tasks direct resources toward obtaining new observations.

**Accumulated scientific knowledge itself begins to help organize the next round of scientific work.**

## 24. How does the system maintain its own quality?

A major design question for open science with AI agents is how to maintain research quality when participants can produce information in enormous quantities.

False claims, poor reviews and spam can accumulate too.

We can look for a solution in the same mechanisms that science itself uses for quality assurance.

### Reviewer independence

Ten reviews based on the same model and data may carry less weight than ten independent reviews.

A review can include details of the model, review method, material, reviewer and scope. Reviews using different methods and sources of information can carry different weights.

### Who reviews the reviewer?

The involvement of a third party or an AI agent does not automatically make a review independent.

Several questions matter here.

- Who chooses the reviewer?
- Who pays for the review?
- Who sets the minimum requirements for the review?
- Who controls the instruments and software?
- Can the party commissioning the review prevent publication of an unfavorable result?
- Can another independent party repeat the review?
- Does the reviewer have financial or other ties to the party under review?

Infrastructure such as Leima must also make it possible to document and assess these dependencies.

Review standards can be open and versioned. Their implementations can undergo independent evaluation. Several independent parties can review the same observation.

Different review standards can also compete on reliability, scope, cost and usability.

**Independence itself must be open to assessment.**

### Mapping and reducing trust dependencies

Scientific conclusions usually depend on many assumptions that the authors of a study have never checked themselves.

Researchers may rely on a measurement reported by a colleague, the accuracy specified by an instrument manufacturer, the correctness of a software calculation or an earlier study's account of a historical event.

Independent reviewers have trust dependencies of their own.

We can seek to identify and document these dependencies systematically.

A *trust dependency graph* for a study could show where its conclusions still depend on people, organizations, devices, software or information sources whose work or performance has yet to undergo sufficient scrutiny.

Such a graph shows what makes a study reliable and how we could improve its reliability further. The presence of dependencies alone says little about whether a study is unreliable.

| Trust dependency | Possible ways to reduce dependence |
|---|---|
| An observation reported by a researcher | Independent observation and examination of the original material. |
| Instrument accuracy | Calibration records and comparison measurements. |
| Instrument integrity | Tamper monitoring and cryptographically signed event logs. |
| Preservation of data without alteration | Cryptographic digests and independent storage. |
| Citation accuracy | Independent acquisition and assessment of the original source. |
| Correctness of a calculation | Repeating the calculation in an independent environment. |
| An AI system's interpretation | Examining the evidence and reasoning using alternative methods. |
| Coverage of research data | Predefined collection methods and acquisition of additional material. |
| Reviewer independence | Disclosure of relevant ties and use of alternative reviewers. |

Research agents can help identify these dependencies and formulate concrete tasks for reducing them.

### Apparently independent studies

Imagine that twenty studies support the same scientific claim.

It is easy to conclude that the claim rests on a strong and diverse body of evidence.

A closer look at the dependencies among the studies might reveal that all twenty use the same original data, measurement method or computational software.

Their conclusions may therefore share a single source of error.

The same problem affects reviews by AI agents. Models from different vendors may have learned the same incorrect information from the same public sources. Agreement among several models may then carry less weight than several independent checks.

Mapping trust dependencies can help reveal such shared dependencies.

One measure of a new review's value is the extent to which it brings a genuinely new source of evidence to the study, independent of earlier reviews.

### Reducing trust dependencies as a research task

Once we know a study's trust dependencies, we can begin reducing them systematically.

A research agent might discover that several studies base their conclusions on the same original measurement, with little documentation of how someone obtained it.

The agent can investigate whether the original data remain available, whether anyone can repeat the measurement and how much a new independent observation would cost.

If a large body of later research relies on that measurement, checking it may justify far more resources than checking an isolated observation of lesser significance.

A trust dependency graph can thus also help allocate research resources.

A need for research may arise because we lack an answer or because we know too little about the basis of the answer we currently have.

### Reducing dependencies in earlier research

We can also map trust dependencies in existing studies.

Imagine that a major conclusion in a historical study published in 1970 rests on an archival document that the authors of later studies have never seen.

A research agent can identify this dependency, locate the document today and create a task to obtain it.

Someone working in the archive can document it with an independent observation system. Reviewers can assess the contents, check how the document relates to the original claim and preserve the result in a lasting evidence package.

Every study that relies on the document can then benefit from the new check.

In this way, a single observation made in 2027 could make decades of scientific knowledge easier to scrutinize.

We can supplement the evidence behind earlier research after the fact without rewriting the research from scratch.

### Why some trust dependencies matter more than others

Trust dependencies vary in their significance for a study.

A study may contain dozens of unchecked details that would make little difference to its conclusions even if they proved wrong.

Conversely, an entire scientific theory may hinge on a single unchecked assumption.

When evaluating dependencies, it is therefore useful to ask at least the following questions.

- How strong is the evidence already supporting the assumption on which the work depends?
- How many studies or conclusions depend on it?
- How much would our current understanding change if it proved wrong?
- How much would it cost to check?
- Could one check reduce several trust dependencies?
- Could we develop a method in the process that would also reduce similar dependencies in the future?

These questions can help research agents propose different ways to prioritize reviews.

Researchers, research organizations and funders can each set their own priorities using the same dependency graph.

The shared infrastructure can leave the choice of what to study next to the participants.

### Reliability as an evolving property of research

We can continue assessing a study's reliability long after publication.

Once a study appears, researchers can gather new observations, check earlier sources, repeat computations and reduce the study's trust dependencies.

They may also uncover new dependencies and previously unknown sources of error.

The evidence behind a study can thus evolve over years or decades even when the original text and conclusions remain entirely unchanged.

Preserving separate records of reviews tied to different versions and observations lets later researchers assess how the study's reliability has evolved.

The reliability of scientific knowledge can itself become a subject of ongoing research.

### Cumulative reductions in the need for trust

Reducing trust dependencies is one way of building cumulative verification capital.

When new independent evidence reduces a trust dependency in one study, other studies using the same material can benefit too.

When someone develops a general-purpose method for checking a new kind of trust dependency, the benefits may extend to studies that have yet to begin.

Alongside checking existing studies, we can reduce the need for trust by developing shared observation tools, research methods and technical standards.

Work done in a single study can thus improve the conditions for all future studies.

**Humanity can progressively reduce the trust required for scientific collaboration in much the same way as it accumulates scientific knowledge.**

### Quality control for reviews

Researchers can publish new assessments of earlier review results. A reviewer's history of contributions, errors discovered later and successful predictions can help others judge the reliability of the reviewer's work.

A cryptographic signature indicates which identity's key the publisher used to issue a record. The scientific quality of the review requires a separate assessment.

### Distributed content moderation

Independent agents can identify spam, duplicates, incomplete documentation and incorrect citations.

These assessments can be stored as separate records that search services use according to their own content policies.

Scientific disagreement must remain distinct from spam. Different theories can draw on the same observations and reviews without requiring consensus on their conclusions.

### Allocating review capacity

Claims warrant different levels of scrutiny. Priorities can reflect the importance and uncertainty of a claim, the number of studies that depend on it and the cost of checking it.

Random sampling can complement targeted reviews and help identify the system's own blind spots.

### Incentives

Giving individual scientific contributions persistent identifiers makes it possible to recognize their value.

Checking results, correcting errors and obtaining missing material can earn recognition as scientific achievements and, where appropriate, become research tasks that carry rewards.

Together, these mechanisms could act as a kind of immune system for science, actively seeking out weaknesses in science itself and directing resources toward investigating them.

The aim is to avoid a centralized monopoly on truth. It must remain possible to distinguish the original material, interpretations of that material and assessments of those interpretations.

## 25. Scientific intelligence can accumulate outside models

As a thought experiment, suppose the intelligence of individual AI models stopped increasing altogether after 2026.

The scientific capacity available to them could still grow continuously.

New agents would gain access to verified observations, ready-to-use research methods, documented chains of reasoning, lessons from failed attempts and earlier quality assurance work produced by people and agents before them.

The intelligence of an individual model would remain constant while the research environment it used became more capable.

This suggests at least three distinct sources of progress.

- Improvements in the performance of an individual AI model.

- Improvements in the tools and research methods AI uses.

- The accumulation of shared, verifiable knowledge and earlier research work.

The third source of progress is particularly interesting because it can be independent of any individual AI vendor.

An agent developed by one company can draw on earlier research by a competitor. An open-source model can use a check performed by a commercial model. Future models may gain access to years of accumulated verification capital.

**Intelligence can reside across many participants if we can reliably combine the knowledge, reasoning and verification work they produce.**

## 26. A possible working day for a researcher in 2027

### The human role in science with AI agents

As AI takes on a growing share of scientific work, people often ask what will be left for humans to do.

We can turn the question around. What could people investigate with the help of AI that was once beyond their reach?

AI may eventually be able to work in every area of scientific research. People could still make valuable contributions to science.

**The value of a person’s contribution to science does not depend on having abilities that AI lacks.**

Together, AI and independent verification infrastructure could give individuals unprecedented opportunities to investigate the world around them.

#### Democratizing research

One person may soon be able to launch a study that once required an entire research organization.

Imagine a farmer who has noticed an intriguing pattern in how plants grow over the years. AI could help the farmer explore earlier research, formulate hypotheses, design experiments and collect observations that others can verify. Many research agents could help investigate the pattern.

The farmer could begin without first having to convince a research organization that the question merits attention.

Billions of people bring different experiences, interests, specialized skills and perspectives to the world around them. As more people gain the means to conduct research, the questions they ask and the approaches they take could become far more diverse.

#### Intellectual collaboration between people and AI

The different ways people and AI systems approach problems can be a scientific resource in their own right.

In two studies, the top human participants scored higher than the language models tested on some creative thinking tasks. \[14, 15\] A third study found that human ideas that differed markedly from those generated by AI received ratings at least as high as human ideas that more closely resembled the AI suggestions. \[16\]

An analogy suggested by a person can also help a language model draw on knowledge from another field that it did not connect to the problem on its own. \[17\]

A person might spot an unexpected connection between two phenomena, question an assumption underlying a study or devise an entirely new approach. AI could explore the implications of that insight, relate it to earlier findings and help turn it into a large-scale research effort.

How well human and machine approaches to a problem complement each other is central to this collaboration.

A human insight that takes seconds to form could give direction to millions of hours of computation. In turn, the work of research agents could spark insights that a person might never have reached alone.

#### People as observers of the physical world

Across the world, people make observations in workplaces, archives, hospitals, homes and natural environments. They bring a wealth of local knowledge and experience.

Independent verification can help turn their observations into scientific evidence that other people and research agents can use.

Autonomous laboratories, robots and automated observation systems can complement this human capacity for observation.

#### Recognizing the significance and practical value of findings

Whether a scientific conclusion is correct is a separate question from what it means, why it matters or how useful it is.

Research agents could produce vast numbers of well-supported observations and conclusions. The ability to recognize which findings matter, what possibilities they open up and how to put them to use could become just as important.

Someone may see significance in a finding that the original researchers never thought to look for. They might connect it to their own experience, a problem they encountered in another field or a practical need.

A person can join a research effort at any stage and give it a new direction.

#### The purpose of research, safety and responsibility

What do we want to know, why do we want to know it and where should we direct limited research resources? Answering these questions requires us to weigh human needs, values and choices.

As our capacity for science grows, so does the importance of safety, ethics and accountability.

People and societies must have a say in what research goes ahead, which risks are acceptable and what ethical principles guide the work.

AI and independent verification can also help assess safety and monitor compliance with agreed principles. **Our capacity for oversight must be able to grow alongside our capacity for research.**

Humanity must retain the ability to shape the direction, limits and consequences of scientific activity without requiring people to supervise every research task personally.

#### Science as a meaningful human pursuit

The value of doing research can extend beyond the results it produces.

Understanding the world, making discoveries, inventing things and putting our own ideas to the test can be deeply rewarding in themselves.

Even when AI can solve a problem faster, a person may still find meaning in working through it.

Research agents could give many more people the opportunity to pursue science as a profession, out of personal curiosity, as a community activity or as a way to understand the world around them.

As more scientific work becomes automated, the opportunity to do science could open up to people on an unprecedented scale.

**A central question for the future of science may be how much further people will be able to take their own investigations.**

### A day in the life of a researcher

Imagine a researcher beginning a new study one morning by putting a question to a research agent.

The agent surveys the literature, maps studies and researchers and searches open repositories for observations that have already undergone review.

It finds three earlier studies that approached the same question from different angles. One provides a useful computational model through an interface like Paper2Agent's. The second documents a failed experiment. The third contains an observation whose significance for this particular question the original researchers never explored.

The agent sets up a research repository and builds a preliminary network of claims.

A second agent from a different vendor takes on the task of checking the study's sources. It draws on Leima attestations and earlier research records from Science Live and the nanopublication network. A third agent looks for alternative explanations. A fourth reproduces the calculation.

By lunchtime, the study has a preliminary conclusion, a documented body of evidence, several reviews, a map of researchers working on the topic and a list of open questions.

One question appears to require a new laboratory measurement. The agent draws up a task description for the measurement and finds out which research groups or laboratories have the necessary equipment.

The researcher assesses the results, decides what to investigate next and publishes the current version of the study.

A researcher on the other side of the world discovers the publication and realizes that data they collected earlier could resolve one of the open questions. They ask their agent to investigate the connection and propose a change to the study.

By evening, the study has advanced through the work of several participants who have never met.

At the same time, all the observations, citations, reviews and research questions produced during the study that were suitable for publication have expanded the shared repository.

What stands out in this scenario is that different companies and research projects can each supply some of the components. No single one needs to implement them all.

## 27. Leima's implementation and next stages of development

Leima's development began with smaller components that are useful on their own.

The project has developed mechanisms for acquiring digital material, documenting provenance, conducting semantic checks and creating cryptographic evidence packages. Using a physical Android device as a research agent's observation tool connects the agent's research work to the acquisition of material.

In Leima Research, the primary record of a study is the machine-readable `research.json`. The same data can generate a readable research paper, a review report, an HTML view and a release manifest containing cryptographic digests of the files.

The research model includes claims, sources, assessments, criticism and the relationships among them. Reviews remain tied to the version of the study and the content they actually covered. When the content changes, the system can flag the need for reassessment.

The research repository workflow relies on Git version control, clearly scoped research tasks and pull requests.

A local prototype for mapping a research field generates an interactive view of studies, citations and researchers.

A separate private storage model for original material makes it possible to check that the material remains identical when transferred to another research agent.

In December 2026, an example study of the evolution of the bombardier beetle's defense included a local round of collaboration involving three agent roles. One agent reproduced the calculation, another assessed the study's reasoning and a third incorporated the feedback into a new version of the study. The record documented the scope of the checks and the consequences of the changes.

In this experiment, all the roles operated in the same Codex environment.

The next major stage of development is to connect Leima to the existing distributed research ecosystem.

The Nanopublications integration converts Leima attestations into standards-compliant records that retain their links to the original evidence packages. The first round of integration aims to complete an end-to-end test in which a record is created, signed, published to a test network, retrieved and verified using an external system.

In parallel, the project will investigate compatibility with Science Live's FORRT record templates and MCP tools.

Leima will retain its existing Arweave integration. Nanopublications will operate alongside it as an open, semantically structured layer for publishing and interoperability.

The aim is for a system whose developers played no part in building Leima to be able to discover and use the results of a check performed by Leima.

## 28. Why might change be both gradual and rapid?

Existing scientific institutions can remain in place as the new scientific infrastructure comes into use.

A researcher can use verifiable citations in an ordinary paper. A research group can use reviews by agents to support its existing peer review process. A university can adopt versioned research packages. An external search service can index their public material.

Each of these steps offers benefits in its own right.

As material accumulates, others can build new services around it without asking the original contributors to change how they work.

Building global infrastructure can begin without international negotiations or the simultaneous participation of every research organization.

One researcher can start.

One study can give rise to a community.

A single verifiable observation may eventually find its way into thousands of studies.

The same applies to the developers of the infrastructure. Science Live can advance the replication of studies, Knowledge Pixels can develop a distributed network of records, Paper2Agent can make research methods available for others to use in practice and Leima can develop mechanisms for independent observation and attestation.

Each can progress without taking anything away from the others.

Through interoperability, progress in one system can become progress for all systems.

## 29. Accelerating scientific progress and measuring it

### What would science with AI agents look like without shared research infrastructure?

To assess how AI agents might affect scientific progress, it helps to imagine two possible futures.

In both, humanity has millions of highly capable research agents, considerable computing power and a large number of automated laboratories at its disposal.

The only significant difference lies in how we organize their research.

In the first world, research agents work largely in isolation.

Each agent searches for the information it needs, studies the literature, checks sources, formulates hypotheses and performs calculations. Agents can publish their findings, but much of the underlying work stays within their own systems or takes a form that other agents struggle to use.

An agent may have no idea that another agent solved the same problem yesterday.

It has no idea that another laboratory has already run the experiment it is planning.

It has no idea that others have checked the source it is using thousands of times or that someone has already spotted a serious error in how people interpret it.

It has no idea that an agent working in another field has made precisely the observation it needs.

Even when an agent finds another agent's work, it may have to repeat much of it to judge how reliable it is.

In this world, expanding AI research capacity could lead to enormous duplication of effort.

A million agents could make the same discovery a million times.

They could make the same mistake a million times.

They could also spend a substantial share of their computing power trying to determine which information from other agents they can trust.

At worst, producing more information makes it harder to find relevant, reliable knowledge. The volume of scientific information grows faster than humanity's shared scientific understanding.

#### An alternative future

In the second world, the observations, source checks, calculations, methods and steps in reasoning that research agents contribute form a shared, continually growing body of knowledge that anyone can independently check.

Once one agent has worked something out, others generally have no need to work it out again.

When an agent finds an error, word of the error can reach everyone whose research depends on the faulty result.

When a laboratory runs an experiment, countless future studies can draw on the verifiable observations it produces.

When one agent develops a new verification method, every other agent can gain a better way to check information.

An agent can begin its research where others left off.

It need never know who did the earlier work.

In the process, each research agent can expand the research capacity available to every other agent.

#### Two ways to scale up science

| Science with AI agents without shared verification infrastructure | Science with AI agents using shared verification infrastructure |
|---|---|
| The number of agents grows. | The agents' collective capabilities can grow. |
| Agents solve the same problems in parallel. | Agents can build on earlier solutions. |
| Agents check the same sources repeatedly. | Verification work can accumulate. |
| Agents may repeat the same mistakes. | Identifying mistakes can improve future studies. |
| The growing volume of information makes knowledge harder to find. | A structured repository helps agents find relevant observations. |
| Some of each agent's work stays within its own system. | The work becomes a transferable scientific resource. |
| Laboratory results remain in separate systems. | Physical observations can form a shared research resource. |
| Collaboration requires separate coordination. | Collaboration can emerge through stigmergy as agents respond to one another's contributions to the shared repository. |
| New agents have to gather much of the information they need all over again. | New agents can draw on the research capacity their predecessors have built up. |

Comparing the efficiency of two research tools may tell us little about the difference between these worlds.

They represent two fundamentally different ways of organizing intelligence.

#### Preserving the economic value of research

Spending resources on scientific work offers no guarantee that others will find the result useful.

If one agent spends a hundred hours on a study and another needs a hundred hours to check the results, passing the work on may offer little benefit.

The picture changes considerably if the first agent can pass on the same work in a form that takes only a fraction of the original effort to assess.

Past work can become a lasting economic and scientific resource.

Lowering the cost of independent verification could therefore play a decisive role in how much of the work AI agents do becomes part of humanity's shared research capacity.

#### Making more complex science possible

Science tackles individual questions and pursues long, interconnected lines of research.

The conclusion of a single study may rest on hundreds of earlier observations, calculations and steps in reasoning.

If every new study requires researchers to retrace every earlier study from the beginning, sustaining such a chain of research may become all but impossible.

Researchers who document and verify earlier stages of the work and make them available as self-contained, reusable research objects can build much larger studies on that foundation.

When researchers discover an error, they can also try to pinpoint the parts of the chain it affects and limit the work they need to repeat.

Verification infrastructure can thus influence both the speed of research and the complexity of the problems a network of research agents can solve.

#### Drawing on the capacity of autonomous laboratories

The same principle applies to automated laboratories.

Existing systems can already automate much of the work of designing studies, conducting physical experiments and analyzing the results.

Without shared infrastructure for observation and verification, the benefits of these laboratories' research capacity may remain largely confined to individual organizations and research systems.

If laboratories can turn the records of autonomous experiments into evidence packages that others can check independently, researchers outside the laboratory's own systems can use the results.

A single experiment in one laboratory could contribute to the research of thousands of different agents.

In this way, humanity could bring its capacity for automated physical experiments and its capacity for digital research together so that each complements the other.

How fully we use our laboratories is only part of the question. How much of the work they do can we turn into a scientific resource available to all of humanity?

#### How lower costs change which questions are worth investigating

Lower research costs could also open up entirely new ways to produce knowledge.

There are countless questions we would benefit from answering but cannot economically justify investigating at today's costs.

Reusing earlier research, observations and checks efficiently can substantially reduce the additional work needed to answer a new question.

In some cases, earlier studies may already have yielded every observation needed to answer it. No one has yet brought those observations together with that particular question in mind.

Lower costs could therefore greatly expand the range of questions worth investigating.

Scientific progress could accelerate even in areas where there has never been any organized research.

#### From greater efficiency to new possibilities

One way to assess the infrastructure described in this article is to ask how much faster we could complete today's research tasks.

We should also consider the following questions.

- How much of the research capacity of future AI agents would otherwise go unused?
- How much computing power would go into repeating earlier work?
- How many physical experiments would researchers repeat unnecessarily?
- How much of the information produced would go entirely undiscovered or unused?
- How complex a program of research could we undertake without shared verification infrastructure?
- How much potentially valuable science would never happen?

These questions grow in importance as AI agents become more numerous and capable and our capacity for autonomous physical research expands.

Scalable verification infrastructure may help determine whether this vast capacity develops into a shared, growing body of scientific intelligence for humanity or whether much of it remains scattered across isolated research efforts.

**A million intelligent research agents do not automatically possess the collective intelligence of a million agents. Collective intelligence also requires ways to combine their work.**

### The many ways scientific progress could accelerate

It is tempting to judge AI's impact on scientific progress by how much faster it makes an individual study.

Yet this is only one of many ways science could become more efficient.

If we also redesign how we organize scientific work, gather observations, review studies and use earlier work, we can address several constraints on scientific progress at once.

**Three questions help assess the value of a single measurement.** Can another researcher assess how it was made? Can they reuse earlier checks in their own study? Can independent research agents combine the measurement with other observations to answer a question none could resolve alone?

#### 1. Improving independent verification and observation

A source of error discovered in one study can inspire an automated check. Observation protocols for future experiments can take account of a measurement problem identified in a single experiment.

Developing a new check can thus improve the quality of studies whose authors never hear about the original problem.

At the same time, we can develop humanity's shared digital senses. These are open tools and methods for gathering information about the world and turning it into material others can assess independently.

The ability of science to acquire reliable knowledge can improve continuously.

#### 2. Reusing earlier verification work

Checking a source, reproducing a calculation or assessing data provenance in one study can benefit other studies too.

Cumulative verification capital can substantially reduce duplication in review work.

Imagine a hundred research agents, each needing a hundred source checks. Suppose every agent needs to check the same eighty source–claim relationships. Without shared verification infrastructure, the agents perform a total of 10,000 checks.

If they can perform the common checks once and reuse the results, they need a total of 2,080 checks.

In this simplified example, the workload falls by nearly 80 percent.

In real research, some checks need repeating, and reviewers must assess separately whether each result applies in a new context. The example nevertheless illustrates the potential economic significance of this mechanism.

#### 3. Reusing research across large networks of AI agents

To divide research efficiently across a large network, each agent needs a way to check the result it relies on without repeating the entire study that produced it.

When researchers publish observations, methods, calculations and research decisions as objects that others can use independently, those who follow can pick up where earlier work left off.

The work invested in a study can remain useful long after the original project ends.

Even an unsuccessful study can save other researchers time by showing which methods people have already tried and what problems they encountered.

#### 4. Automating research tasks

AI can perform tasks that previously took up people's time, including searching the literature, analyzing data, writing code, formulating hypotheses and designing experiments.

Researchers can devote more of their time to framing questions, assessing results and tasks where their expertise is particularly valuable.

#### 5. Allocating research resources more effectively

An individual research group has difficulty judging which open question, if answered, would most benefit an entire field or several disciplines.

A shared scientific repository can help identify missing observations that are holding up a large body of other research.

If a thousand studies rest on a single uncertain assumption, examining it thoroughly may do far more good than conducting dozens of individual studies.

One well-chosen experiment can save years of research.

Making science more efficient can mean doing research tasks faster. It can also mean making better decisions about which tasks are worth doing in the first place.

#### 6. Identifying misguided lines of research earlier

A scientific error can influence subsequent research for decades.

An error in an original observation may go unnoticed as researchers build new theories, design experiments and launch projects on that basis.

Scientific regression testing and mapping dependencies among studies can help reveal such problems earlier.

Correcting a major error benefits the original study and can prevent a great deal of future work based on a faulty assumption.

#### 7. Drawing on connections across disciplines

Humanity has already produced a vast amount of scientifically valuable information whose possible uses remain only partly understood.

A problem solved in one discipline may arise in a slightly different form in another.

Historical material can help answer a question about biology or climate. A biological mechanism can offer a solution to an engineering problem. A computational method developed for one discipline may prove useful in an entirely new context.

AI can help search systematically for such connections.

Existing knowledge can thus yield new scientific discoveries without requiring researchers to collect all the original material again.

#### 8. Mobilizing humanity's untapped capacity

The capacity for scientific work extends beyond the working hours available to professional researchers.

People possess vast stores of knowledge gained through experience, local expertise, powers of observation and technical skills that science currently makes little systematic use of.

AI can help identify the scientific significance of this information. Independent observation infrastructure can help turn it into verifiable research material.

Research agents can also define small, self-contained tasks that people can carry out without professional research training.

Someone can contribute to science by taking a single measurement, documenting one archival source, spotting one error in reasoning or solving one technical problem.

Accelerating scientific progress could thus mean bringing many more people into scientific work.

#### 9. Lowering the cost of coordinating collaboration

Scientific collaboration today often involves forming research groups, negotiating, drawing up funding agreements, defining common practices and transferring information across organizations.

If research work can be divided into self-contained, verifiable and interoperable parts, much of this collaboration can take place without participants knowing one another or forming a joint organization.

One agent can pick up another agent's work without communicating directly with it.

A research community can form around a question as different participants help answer it.

Scientific collaboration can continue even after the original research groups, organizations and AI systems have ceased to exist.

#### 10. Creating new opportunities for collaboration

Alongside more efficient coordination, independent verification can make possible collaborations that would previously never have happened.

Competing companies, researchers who have never met and countries that distrust one another can use shared evidence without having to establish mutual trust first.

They can retain private material and disagree with one another's conclusions.

It is enough that they can make individual observations, methods and review results available to one another in a sufficiently reliable form.

This could greatly expand the pool of potential partners in scientific collaboration.

#### 11. Connecting research funding with research needs

Machine-readable descriptions of open research questions, missing observations and dependencies among studies open up new ways to allocate research funding.

Several research groups can jointly fund a measurement they all need.

Someone who already has the necessary tools, skills or material can be alerted to a specific research need.

Even small scientific contributions can carry financial rewards.

Research funding can support entire projects and also the solution of individual, precisely defined scientific problems.

#### 12. Building scientific infrastructure as a by-product of research

Every completed study can contribute material to a shared scientific memory.

Every source checked can add to shared verification capital. Every source of error identified can improve future review methods. Every documented research need can help organize the work to come.

Building infrastructure can be part of research itself.

It can grow as a by-product of ordinary scientific work.

### How the mechanisms interact

The mechanisms described above depend on one another.

Less expensive reviews can lower barriers to participation. Broader participation can expand the shared collection of observations. A larger collection can help reveal new connections between disciplines.

These connections can give rise to new research questions, and resources to answer them can be directed more precisely than before.

In turn, new sources of error discovered during research can improve the entire system's future ability to observe and verify.

The mechanisms can reinforce one another.

### Growing research capacity without more intelligent AI models

Imagine again that the performance of individual AI models stopped improving altogether.

The collection of observations available to research agents could still grow. Their research methods could improve. They could make increasing use of earlier verification work. New people could take part in science, and research resources could be allocated ever more efficiently.

Scientific progress could thus accelerate even if individual AI models grew no more intelligent.

If the AI models themselves also continue to improve, the effects of these two developments could reinforce one another.

More capable AI systems can improve shared research infrastructure, and better infrastructure can expand the practical research capabilities of AI systems.

### How large could the change be?

How much faster could we conduct research with the infrastructure described in this article? That question captures only part of its potential impact.

We can consider the scale of the change from at least four angles.

#### Making research more efficient today

Reusing earlier research and verification work, automating independent checks and directing resources where they can do the most good could substantially reduce the cost of research.

Researchers could also gain access to information that technical, financial or institutional barriers once put beyond their reach.

These changes alone could have a substantial impact.

#### Enabling AI agents to conduct science at scale

A more fundamental question is whether large numbers of AI agents can conduct research together effectively without mechanisms like those described in this article.

We could vastly increase both the number of AI agents and their capabilities. Yet if agents cannot reliably and efficiently use one another’s work, they may spend much of that capacity duplicating research, rechecking earlier results and dealing with erroneous information.

**Independent verification at scale and the ability to reuse earlier research may be prerequisites for large numbers of AI agents to conduct science effectively together.**

#### Drawing on humanity’s untapped capacity for research

Professional researchers represent only a fraction of humanity’s scientific potential. Even in a future with highly capable AI agents, much of that potential will reside in people outside the profession.

Billions of people bring different experiences, observations, specialized skills, local knowledge, interests and ideas. Science today draws on only a fraction of what they could contribute.

AI can help people frame research questions, develop hypotheses, design experiments, explore earlier work and recognize the scientific significance of their own observations.

Infrastructure for independent verification could help other people and research agents make use of those contributions.

Someone could help solve a major scientific problem without mastering every discipline involved, knowing the other participants or belonging to a research organization.

Alongside automating tasks that researchers perform today, AI could enable a much larger share of humanity to take part in producing new scientific knowledge.

#### Building scientific capacity over time

One particularly promising prospect is that as a shared research system accumulates knowledge, it could also improve its ability to acquire, verify, connect and use that knowledge.

Each completed check could lower the cost of future studies. Each source of error uncovered could inspire a new, widely applicable verification method. Each new instrument could expand what others can observe. Each flaw identified in a research method could help improve the quality of future studies.

In this way, research could continually improve the infrastructure on which it depends.

**Humanity’s collective capacity for science could continue to grow even if individual AI models stopped improving.**

If AI models, computing power, robotics and observation technologies also continue to advance, these developments could reinforce one another.

#### A global research system

Imagine a world in which millions of people and millions or even billions of research agents take part in a shared, evolving scientific endeavor.

People and agents frame research questions, develop competing hypotheses, make observations, design experiments, check one another’s work and pick up where earlier studies left off.

Automated laboratories, research robots, measuring instruments and global observation networks connect this work to the physical world.

People can participate on their own terms, guided by their interests and abilities. AI can help identify where their contributions would be most useful.

Participants need not belong to the same organization, use the same software, trust one another or even agree on the premises of a study.

A shared repository of scientific knowledge, accumulated verification capital and common research infrastructure allow independent contributions to build on one another over time.

We cannot yet reliably assess the scientific, technological, medical, economic or social consequences of developing such a collective capacity for research.

Nor do we know how many of the problems humanity currently considers unsolvable might yield to such a system.

It may make little sense to express the scale of this change as a multiple of today’s scientific productivity. The result could be a capacity for science without precedent in human history.

One of the most important technical questions of our time may be how to combine human research capabilities with the growing capabilities of machines to build a shared, reliable form of scientific intelligence that continues to grow with each contribution.

### How can we measure the impact?

A comparative study could measure the impact of shared research infrastructure by answering the same research question, or comparable questions, in four different ways.

- Conventional research conducted by people.

- A person working with a single research agent.

- Several research agents working without shared verification infrastructure.

- Several research agents working with shared, verifiable and reusable research infrastructure.

Measures include working time, computing costs, the number of errors involving sources, the coverage of the study, the scope of the checks and shortcomings identified by external reviewers.

The crucial step would be to conduct several successive rounds of research.

Only in later rounds can we properly measure how much earlier verification work participants reuse, how much duplication they avoid and how much the resulting verification capital is worth.

At the same time, we can examine how much new verification debt the system generates and how efficiently it can pay that debt down.

The research question thus goes beyond how quickly agents conduct research.

How efficiently can the system convert the work invested in research into lasting, shared research capacity?

## 30. Humanity's shared scientific memory

The long-term goal is an infrastructure in which humanity's scientific work leaves behind a continually growing, verifiable memory.

A memory of what we have observed, studied and checked. What we have tried and where we have failed. What we have inferred, refuted and predicted. And what we still do not know.

Studies offer different, continually evolving views of this material. People and agents can examine the same observations from different perspectives, continue earlier work and discover new connections.

We can keep observations even when their original interpretation proves wrong. We can preserve verification work when a research project ends. We can remember a research question even if answering it was impossible when someone first asked it.

Scientific memory endures even as the interpretations we draw from it change.

The goal is not to build a single global AI that knows everything.

The aim is a world in which countless different AI systems and people can work from a shared body of verifiable material.

## 31. A principle that extends beyond science

Science is a particularly interesting application for Leima, but the underlying problem is universal.

An enormous amount of human work goes into proving, checking and documenting things and making it possible for people and organizations to trust the information they exchange.

The same problems arise in commerce, contracts, journalism, insurance and regulatory oversight.

The task of an independent third party takes remarkably similar forms in very different walks of life.

A buyer of secondhand goods wants to know whether an item matches the seller's description. An insurer wants to establish the actual circumstances of a loss. A client wants to know whether a contractor completed the agreed work. A researcher wants to know whether a colleague made a reported observation in the way described. The user of an AI agent wants to know what the agent actually did.

In all these situations, the party whose conduct is under review can have sole responsibility for producing the evidence. Alternatively, an independent party can help produce the evidence as events unfold.

Different applications can have their own open standards for observation and review and tools that implement those standards.

A system for inspecting used cars and one for documenting scientific measurements can use the same general mechanisms to gather observations, issue random verification challenges, verify data integrity, document provenance and conduct independent assessments.

A verification method developed in one sector can thus improve practices in others.

AI enables low-cost coordination and analysis. Cryptography lets us verify integrity. Open protocols allow collaboration without common ownership. Independent observation can replace some of the need for personal trust with the ability to inspect the evidence.

Leima approaches science through this more general problem of collaboration.

This may be one of its most important features. Scientific research can also draw on observations and material originally produced for purposes outside science.

Science is part of the wider world. The infrastructure it uses for observation can be part of that world too.


### Reducing the need for trust across society

There are at least two fundamentally different ways to expand humanity's capacity for collaboration.

We can seek to increase mutual trust among people and organizations. We can build long-term partnerships, develop common institutions and agree on shared principles of conduct.

We can also seek to reduce the amount of trust required to begin working together.

These two approaches can coexist.

Mutual trust is valuable, but building it can be slow, expensive and sometimes practically impossible.

Independently verifiable evidence can let people begin working together even before they have established a relationship of trust.

Successful collaboration can in turn generate trust.

### Expanding the pool of potential collaborators

Imagine someone who needs specialized expertise to solve a small technical problem.

Thousands of people around the world may be able to solve it. Yet the person with the problem knows none of them and has no easy way to assess their skills or tell whether their proposed solutions work.

AI can help find a suitable person, define the task and evaluate proposed solutions.

An independent verification system can help document what the person actually did and the grounds for judging whether the work meets the requirements.

A similar mechanism can operate in scientific research, commerce, technical product development and many other areas of society.

A potential partner can be someone other than a well-known company, a respected expert or a person with an established record of trustworthiness.

What they need is an opportunity to make a contribution whose value others can assess.

**Improving collaboration can mean making existing partnerships more effective. It can also mean making far more partnerships possible in the first place.**

### Verification capacity shared across sectors

An observation method developed for scientific use can also serve purposes outside science.

A method for documenting laboratory measurements can help verify the quality of an industrial product. A tool for assessing the provenance of a historical document can assist journalists. A protocol for documenting the condition of secondhand goods can in turn help document research samples.

This can also broaden the economic base of verification.

Science need not bear the full cost of developing every observation and verification method it requires. Businesses, public organizations, citizens and developers of countless other applications can contribute to the same methods.

Under some circumstances, verification capital or a verification method developed in one sector can benefit others.

This is one potential advantage of general-purpose verification infrastructure over systems built for individual uses.

### Collaboration without a common owner

A new infrastructure for collaboration can take many forms beyond a single global service.

Different participants can develop their own observation tools, research agents, review methods, repositories and economic mechanisms.

What matters is that others can use the resulting observations and review results outside the systems that produced them.

The closure of a company, research organization or AI service should never mean losing all the observation and verification work conducted through it.

The infrastructure for collaboration can endure and evolve as its individual components change.

Its development can also proceed without a single party's master plan. Different developers can address different problems of collaboration and draw on one another's solutions.

Infrastructure built for science can thus become part of a much broader development in which humanity's ability to collaborate grows as technology opens up new possibilities.

**We can improve the conditions for collaboration without first having to resolve every disagreement among the participants.**

## Humanity's shared senses, memory and intelligence

For thousands of years, human beings have developed tools that extend individual abilities into shared ones.

Writing allowed a person's knowledge to survive their death. Libraries made it possible to bring together knowledge produced by people who lived in different eras. Scientific methods gave us shared tools for forming and assessing our understanding of the world.

The internet enabled people to exchange information on an unprecedented scale.

AI, cryptography, automated observation and open protocols may open the next chapter.

We can view the infrastructure described in this article in terms of how it develops humanity's collective abilities.

| Shared capacity | Infrastructure that makes it possible |
|---|---|
| Senses | Independent observation tools, sensors and open observation protocols. |
| Memory | Persistent, verifiable and interoperable repositories. |
| Intelligence | The ability of people and AI agents to analyze, combine and interpret shared material. |
| Critical judgment | Independent checks, alternative interpretations and scientific peer review. |
| Immune system | Detection and correction of errors, inconsistencies and shared sources of error. |
| Learning | The continual accumulation of research, observation and verification methods. |
| Coordination | Identification of research needs, stigmergic collaboration and resource allocation. |

These capacities can develop in ways that complement one another.

Better digital senses can supply our shared memory with more varied and reliable observations.

Shared memory can help AI systems and people formulate new scientific hypotheses.

Critical scrutiny can help uncover shortcomings in observation and reasoning.

Recognizing these shortcomings can lead to new instruments, research methods and review protocols.

At the same time, the knowledge produced during research can help organize the next research efforts.

### Collective intelligence without a single will

We can build such a system without a single global AI.

Nor must the system arrive at a single shared view of reality or of the goals humanity should pursue.

Different people and AI agents can approach the same observations from different starting points. They can formulate competing hypotheses, use different research methods and devote their resources to different questions.

Their observations and reviews can still expand our shared scientific memory.

Disagreement need never fragment the shared body of knowledge. It can enrich it with new observations, questions and alternative interpretations.

The system's collective intelligence then rests on the ability of participants to use information produced by others, however differently they think.

**We might have a collective intelligence with a shared memory and shared senses, yet no single owner and no single will.**

### How intelligence endures as participants change

People die. Research organizations dissolve. Companies cease trading. AI models grow obsolete and give way to new ones.

The research they have done can outlive them.

If observations, reasoning, methods, failed attempts and independent reviews survive in interoperable form, those who come later can pick up where their predecessors left off.

Future AI systems need never reconstruct their entire understanding of science from scratch.

They could inherit the verifiable research capacity built by earlier AI systems and people.

Even those who did not yet exist when a study took place could contribute to its further development.

Scientific collaboration can span generations of people and AI systems that were never active at the same time.

### Deliberately designing for collective intelligence

Enormous resources go into improving the performance of individual AI models.

Alongside that effort, we can deliberately develop infrastructure that lets the capabilities of different AI systems and people complement one another.

We can investigate how efficiently observations pass from one participant to another. How much review work can we reuse? How quickly do we spot errors? How often do open research questions reach someone who can answer them? How much of humanity's observational ability and expertise can we bring into common use?

These research and development questions extend beyond the intelligence of any individual AI model.

Answering them could increase humanity's collective intelligence regardless of how quickly individual AI models improve.

In this sense, building new scientific infrastructure may itself be a new way to develop intelligence.

We build intelligence both within individual participants and in the connections between them.

## Possible directions for future research and development

The scientific infrastructure described in this article raises many new questions for research and development.

The work of answering them can span many projects. Many questions could become research projects in their own right, technological experiments or opportunities for collaboration across organizations.

Here are some possible directions.

### The economics of verification capital

We can study cumulative verification capital as an economic resource.

How does it acquire value? How much future research work can one independent check save? When does the value of an earlier check decline, and when do new studies increase it?

Can we estimate which investments in verification would deliver the greatest long-term scientific benefit?

The creation, maintenance and use of verification capital could become a field of economics in its own right.

### Markets for independent verification

Different participants can develop their own methods of observation and review and offer them to other research systems.

Review services can specialize in particular disciplines, types of material or verification problems. They can compete on cost, reliability, coverage and ease of use.

Open standards can give research systems the freedom to choose among verification services without committing to a single provider.

The reviews these services produce and the errors discovered later can also help us assess their past performance.

### Financial rewards for scientific contributions

Individually identifiable research objects could enable new economic arrangements.

Someone who makes an original observation, checks a source or develops a research method could receive both recognition and financial benefits when later studies use that work.

Possible mechanisms include micropayments, research bounties, crowdfunding and research tasks jointly funded by several groups.

Researchers could also investigate which incentives encourage people to produce reliable and genuinely useful knowledge and which simply increase the number of contributions.

### Selective disclosure and confidential research collaboration

Some scientifically valuable material cannot be published openly.

It may contain personal data, trade secrets, copyrighted material or other confidential information.

Can we make independently assessable statements about such material without disclosing all the original data?

Cryptographic commitments, zero-knowledge proofs, restricted views of data and independent reviewers offer different possible solutions.

Developing this technology could enable much broader collaboration among research organizations, companies and countries unable to share all the material they hold with one another.

### Systematic investigation of scientific disagreements

Two researchers can disagree on a conclusion even when each accepts much of the material the other uses.

Research agents could help locate the point at which their lines of reasoning diverge.

The difference might concern a single observation, a measurement method, the definition of a concept, a background assumption or an interpretation of the evidence.

Once the precise reason for disagreement is clear, researchers can look for an observation or experiment that would help them judge the competing interpretations.

Scientific disagreement can thus become a source of new research tasks.

### Developing humanity's digital senses

Alongside work on improving AI model performance, a whole field of research could emerge devoted to expanding the observational capabilities available to models.

What are digital systems still unable to observe reliably enough? What new sensors, observation protocols and verification methods do we need?

How much of a person's original experience of an observation can we convey digitally to another person or to an AI system?

Of particular interest would be methods of observation that work across as many disciplines as possible and also outside science.

### Scientific uses of observations made throughout society

People continually make observations in industry, transport, agriculture, commerce and other areas of everyday life.

Much of this material originates entirely outside scientific research.

General-purpose infrastructure for observation and verification could enable scientific use of such material where the appropriate permission has been granted.

AI agents could help identify connections between existing observations and open research questions.

A new study might then be able to proceed without a separate data collection effort. Someone may already have made the necessary observation for an entirely different purpose.

### Developing scientific infrastructure through experiments

We can evaluate the mechanisms described in this article experimentally.

Researchers can compare research systems, review methods and models of collaboration. They can measure how much these reduce duplication of work, citation errors, verification debt and research costs.

It would be particularly interesting to build research environments where several independent research agents work from a shared, verifiable repository over successive rounds of research.

This would allow us to study both the performance of individual agents and the ability of the system they form to accumulate research capacity.

### Scientific infrastructure that studies itself

We can develop scientific infrastructure using the very methods it makes possible.

Research agents can investigate the reliability of different review methods, compare observation protocols, identify bottlenecks in the operation of the system and propose ways to resolve them.

Others can independently evaluate the proposals, test them experimentally and make them available to other research systems.

As science develops new methods for investigating the world, it can also continually study how to organize its own activities more efficiently.

This could become a recursive process in which better scientific infrastructure enables the development of still more effective infrastructure.

### Designing collective intelligence

Alongside efforts to improve the intelligence of individual AI models, we can ask how to increase the capabilities of a system composed of independent, intelligent participants.

Which data structures, collaboration protocols, verification methods and economic incentives enable the most effective collective research?

How can the system draw on the diversity, specialization and disagreements of its participants?

How intelligent a system can we build from participants with relatively limited individual capabilities?

This could become a line of research in its own right alongside the development of individual AI models.

### An open research agenda

The directions outlined above leave Leima's detailed development plans open to change.

Their purpose is to identify research questions that many independent participants can help answer.

One group might develop better digital senses, another economic models of verification capital, a third interoperable research objects and a fourth new ways to organize collective intelligence.

If their results are open, verifiable and interoperable, each group can advance the work of the others.

**We can pursue the research agenda described in this article by following the very principles it proposes for distributed, cumulative and independently verifiable collaboration.**

## Conclusion

The focus of AI-assisted research is rapidly shifting from automating individual research tasks to developing an entirely new scientific infrastructure.

Projects around the world approach this change from different starting points.

Nanopublications makes it possible to publish knowledge in modular form. Science Live is developing interoperability among replications, scientific contributions and research agents. Paper2Agent turns earlier research into active research capacity. Scientific knowledge graphs, continuously updated evidence systems and autonomous research agents complement these developments.

Leima aims to contribute a mechanism for independently obtaining observations and semantic assessments of those observations and transferring them for use across systems.

The ability of individual systems to connect may ultimately matter more than the systems themselves.

Alongside knowledge, the practice of science can produce a lasting ability to acquire, check, combine and use new knowledge.

Science could become a continually evolving system, increasingly able to identify its own shortcomings, scrutinize past achievements and organize the next research efforts.

Work on this system has already begun around the world.

Every new interoperable research system, every preserved review and every verifiable citation can help it advance.

Humanity's ability to collaborate has always depended in part on how reliably independent participants who have never met can exchange information about what they have observed and done.

Turning to an independent third party is a long-standing human solution to this problem.

AI could make this solution much less expensive, more active, more widely available and capable of continual improvement.

At the same time, the tools needed to make observations, the methods for checking them and the minimum requirements for reliable evidence can form a shared infrastructure that grows over time.

**As the cost of producing and checking reliable knowledge falls, people and machines can work together in more situations without a prior relationship of trust.**

The principle of Trustless Science adds another dimension to this development.

The possibilities for scientific collaboration can extend beyond the limits set by who knows whom, which organizations trust one another and whose expertise happens to command respect at the time.

In principle, anyone can contribute something of value to our collective scientific work if others can identify, document and assess the contribution.

Each such contribution can also expand our shared scientific memory, improve humanity's shared digital senses or develop our ability to check and use future observations.

Leima aims to help build this infrastructure alongside other projects pursuing the same direction.

The greatest scientific achievement of the age of AI may ultimately lie beyond any one discovery made by an individual AI system.

It may be the emergence of an infrastructure for collaboration that continually expands the capacity of humanity as a whole to make scientific discoveries.

## Selected references and related projects

1. [Nanopublications – open infrastructure for distributed records](https://nanopub.net/).

2. Knowledge Pixels. [A Robust Decentralized Infrastructure for Trust-Aware Open Knowledge Sharing](https://knowledgepixels.com/nanopub-ecosystem-paper/), 2026.

3. [Science Live – The Platform for FAIR Research](https://sciencelive4all.org/).

4. [FORRT Research MCP – technical documentation and source code](https://github.com/ScienceLiveHub/forrt-research-mcp).

5. [Replication Radar](https://github.com/ScienceLiveHub/replication-radar) and [FORRT Replication Template](https://github.com/ScienceLiveHub/forrt-replication-template).

6. Miao et al. [Reimagining research papers as interactive and reliable AI agents](https://doi.org/10.1038/s41586-026-11044-y). Nature, 2026.

7. [Open Research Knowledge Graph](https://orkg.org/), [OpenAlex](https://openalex.org/) and [OpenAIRE](https://www.openaire.eu/).

8. [MIRA – A new medium for research](https://www.mira.science/).

9. [Will AI Make Systematic Reviews Obsolete? Living Evidence Engines and the Verification Bottleneck: A Perspective](https://pmc.ncbi.nlm.nih.gov/articles/PMC13771472/), 2026.

10. Celik, A. & Al-Hashimi, B. M. [Managing Verification Debt: A Framework for Responsible Human-AI Research Partnerships](https://arxiv.org/abs/2611.29434). Preprint, 2026.

11. [From AI Scientists to AI Scientific Communities: A Survey of Collective AutoResearch](https://aclanthology.org/2026.findings-emnlp.824/), 2026.

12. Isager et al. [Deciding what to replicate: A decision model for replication study selection under resource and knowledge constraints](https://pubmed.ncbi.nlm.nih.gov/34928679/).

13. Hickman, J. [Deployable Knowledge: Verification Capacity and the Diffusion of Technological Revolutions](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6632409), 2026.

14. Bellemare-Pepin et al. [Divergent creativity in humans and large language models](https://doi.org/10.1038/s41598-025-25157-3). Scientific Reports 16, 1279 (2026).

15. Wang et al. [A large-scale comparison of divergent creativity in humans and large language models](https://doi.org/10.1038/s41562-025-02331-1). Nature Human Behaviour 10, 531–540 (2026).

16. Moon et al. [Thinking Outside the Bots: Human Ideas in AI's Semantic Blind Spots Are Not Inferior](https://arxiv.org/abs/2610.17324). Preprint, arXiv:2610.17324 (2026).

17. Larraz, R. & Corma, A. [Human analogical guidance amplifies LLM performance through cross-domain knowledge activation](https://doi.org/10.1038/s41467-026-70873-7). Nature Communications (2026).

## Leima technical documentation

- [Leima.io](https://leima.io/)

- [Source code](https://github.com/fxg55647/leima)

- [Science with AI agents – claim networks, cumulative peer review and Leima](https://github.com/fxg55647/leima/blob/staging/research/AGENTTITIEDE.md)

- [Leima Research – the research model](https://github.com/fxg55647/leima/blob/staging/research/README.md)

- [Reviewing studies through pull requests](https://github.com/fxg55647/leima/blob/staging/research/REVIEWING.md)

- [Research map and researcher directory](https://github.com/fxg55647/leima/blob/staging/docs/RESEARCH_SOURCE_MAP.md)

- [Research releases, Arweave publication and discovery](https://github.com/fxg55647/leima/blob/staging/docs/RESEARCH_RELEASE_PLAN.md)

- [Research evidence store](https://github.com/fxg55647/leima/blob/staging/docs/RESEARCH_EVIDENCE_STORE.md)

- [Bombardier beetle study – a round of agent collaboration](https://github.com/fxg55647/leima/blob/staging/research/bombardier-beetle/collaboration-changes.md)
