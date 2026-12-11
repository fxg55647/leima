# Leima and the Potential of Agent-Assisted Research in 2027

Working draft · 11 December 2026 · [Suomenkielinen versio](LEIMA-2027.fi.md)

In agent-assisted research, a researcher can give software a bounded task that takes several steps to complete. An agent might trace a numerical value through a series of papers to the original measurement, locate the table, check the units and report which uses the measurement supports. The outcome might be a citation, a substantiated correction or a precise account of where the search stopped. A researcher can assess the work, and another group can pick it up.

Leima Research has built a local prototype for parts of this process. Its primary research record is a file called `research.json`. It generates a readable article, an audit report, an HTML view and a release manifest containing file hashes, among other outputs. The same claim and source identifiers connect these views. The question for 2027 is how far this foundation could support literature discovery, scientific investigation, review and collaboration across institutions. The examples below distinguish work already performed from proposed publishing and laboratory workflows and their possible longer-term consequences. [Prototype overview](README.md) · [Working paper on agent-assisted science](AGENTTITIEDE.md)

## Research questions, hypotheses and maps of a field

The researcher brings a question and a reason why its answer would matter. An agent can look for names used for the same phenomenon in other disciplines, earlier attempts to measure it and competing explanations. A valuable intermediate result is a prediction on which two explanations differ. If both fit every available observation, the study can identify the missing observation and assess the value of obtaining it.

A field map represents publications, their authors and the direction of citations. Leima’s local map is built from a research record and a source catalogue. The proposed recursive search would work backwards through reference lists and forwards to later papers that cite each starting publication. Several routes can lead to the same paper. A persistent publication identifier allows the map to retain those routes under a single entry. Search dates, databases, language restrictions and unexplored branches tell readers what territory the map actually covers. An empty area may reflect a limit of the search.

Availability, reading history and evidential relevance answer different questions. An agent may verify a reference list while having only the abstract for the scientific content of a paper. A citation may express criticism or supply historical context. An author profile can record verified authorship of a particular publication. Broader claims about that person’s expertise require further evidence. [Source map and recursive search proposal](../docs/RESEARCH_SOURCE_MAP.md)

## From a source file to a scientific claim

One practical question often comes first. Which document did the previous researcher actually see? Leima’s evidence tool takes an acquired source file, stores it in a separate private Git clone and checks its content hash on retrieval. A preprint and the final article may have different pagination or different values in a corrected table. Identifying the copy that was inspected makes that difference traceable. A restricted set of citation metadata can be exported to the public study. Access to the full text, permission to publish metadata and permission to reproduce an excerpt are separate decisions. [Evidence repository](../docs/RESEARCH_EVIDENCE_STORE.md)

The map of an individual study has nodes such as claims, source passages and assumptions. A link records whether a passage supports a claim, counts against it or gives it context. An accompanying explanation says why. Suppose two documents describe the same observation. A field map shows two publications. The study’s claim map can also record that the second account quotes the first. There is one independent observation. The evidence may still admit two defensible interpretations. The inference from passage to conclusion can itself become an object of review.

A reader could open a reference beside the article text. The first view would give the exact page, figure or table and a short explanation. The full assessment would identify the wording and version of the claim, the reviewer, the date and the scope of the check. Readers could then see, for example, that a source establishes the occurrence of a phenomenon while leaving its prevalence open. [Research record and proposed reading interface](README.md)

## The research repository, division of work and contributor identity

A research repository makes unfinished work possible to resume. A researcher can open a task for one claim and specify the version, question and completion criterion. An agent can submit a proposed change through a pull request. The reviewer records what was inspected and which sources remained unread. The editor handling a criticism responds to it and gives reasons for the decision. Teams at different institutions could contribute at different stages. Checking a single page, supplying an alternative calculation or correcting a citation can constitute a complete contribution. [Review procedure](REVIEWING.md)

One possible identity model for 2027 uses public and private key pairs. A researcher, group or agent profile would contain an identifier, a public key and information about who vouches for the connection between key and contributor. An agent profile could name its operator. A group could sign a time-limited delegation authorising an agent to submit source assessments for a specified study. The agent would sign its own work and record the model and version where known. Personal review by a researcher or approval for release would have its own entry. After key rotation or withdrawal of authority, a reader should still be able to establish under which delegation an earlier contribution was submitted.

Checking a signature establishes which content was signed with a particular key. Assessing scientific independence requires information about how the work was produced. Agents with different keys can share an operator, a model and a set of sources. A researcher’s authorisation for an agent to review a source and the researcher’s personal assessment of that source are distinct contributions.

## Computation and the beetle study review

An agent can help describe data, write analysis code, rerun calculations and examine sensitivity. Each activity answers a different question. Recovering the same result from the same inputs checks the computation. Varying the inputs reveals which assumptions matter to the result. Empirical evidence determines which ranges are plausible for the phenomenon under study.

In October 2026, the project on the evolution of bombardier beetle defence distinguished three questions. Could an assumed cost of self-injury coexist with a selective advantage in the model? Do biological observations allow such an intermediate stage? Which evolutionary route actually occurred? A conditional calculation can answer the first question. The second requires evidence about costs and benefits in nature. The third requires evidence that discriminates between alternative histories. [October research roadmap](bombardier-beetle/research-roadmap-2026-10-05.md)

In the local December review, one agent reran the calculation and another examined the reasoning against a frozen study version. The latter worked from the research package and notes. The original papers were not reread in that round. For version 0.2.0, the compiling agent narrowed a claim to an assumed cost and distinguished tissue injury from its possible effect on reproduction. The method description gained an explicit assumption that encounters were alike. The historical hypothesis remained open. All three roles operated in the same Codex environment. The compiling agent made editorial decisions, and the changed targets remained available for fresh review. A productive next task is to determine which parameter values the published evidence actually constrains. [December revision record](bombardier-beetle/collaboration-changes.md)

## Commissioning experiments and tracing measurements

One possible workflow for 2027 would connect a research repository to a laboratory ordering service. A group studying deformation of a material surface might commission measurements before and after loading. The researcher would specify the question, acceptable samples, precision, budget and files to be returned. An agent could compare the service specification with these requirements and prepare an online order. Laboratory staff might carry out the measurements. In an automated facility, an approved series could instead be submitted through a laboratory interface. In either case, reviewers could compare the order with the actions the facility recorded.

A depth map from a Leima-like camera could let a reviewer examine the relative positions of surfaces after the experiment. In the proposed workflow, the device would sign the image, depth file, measurement identifier and calibration reference together. Readings from a scale or temperature sensor could be linked to the same experiment. Interpretation would depend on where in the measurement chain the signature was applied, how the sample was associated with its identifier and how much apparent deformation fell within measurement uncertainty. A mislabelled sample can produce an entirely authentic signed measurement file.

The group could use the result to decide whether to commission a follow-up. Failed runs and reasons for stopping would remain available alongside completed measurements. A calibration error discovered later could be traced to measurements made by the affected device during the relevant period and to the conclusions drawn from them. This is a proposed collaboration between a facility, an instrument provider and a research group.

## The unit of peer review and cumulative assessment

A reviewer can examine a figure caption, a claim, a statistical decision, an entire study or a method shared across several studies. Appropriate scope depends on the uncertainty. Resolving a unit error may take a single table and the analysis code. Selective data collection can affect a whole study even if every calculation is correct. A reviewer should also be able to explain when the assigned scope was too narrow to resolve the scientific question.

In the prototype, a human or agent can record the target, version, commit identifier, target hash, method, scope and limits of a review. A check that yielded no findings can be recorded. Readers need to know whether the reviewer inspected the original source, reran a calculation or read other people’s reports. When the basis for a claim changes, the earlier assessment remains in the history and the current view flags the need for reassessment. A second reviewer can also examine the reasoning in the first review. [Review procedure](REVIEWING.md) · [Research record](README.md)

In practice, cumulative review would give the next researcher access to earlier work together with its limits. If someone has located a measurement and verified its units, a later researcher can spend the time examining whether it applies under different conditions. Agents could suggest review priorities based on uncertainty, consequences, the number of dependent studies, checking costs and the needs of planned projects. The expert receiving a task should see why it was prioritised. Random sampling and time reserved for underexplored work would also have a place. A question at the edge of a citation network can matter long before it attracts citations.

## A living research record and reusable citations

Research work, a public journal and a formal release can move at different speeds. A journal entry might record a newly located paper today, a checked table next week and a revision to the conclusion later. In public HTML, readers could follow the latest version or open the exact version an earlier author cited. A comparison should explain what changed, why it changed and which checks need repeating. Continuity also includes a reasoned decision to retain an earlier interpretation.

The release plan proposes storing selected versions on Arweave. A release record would bind the version, Git commit, file manifest, preceding release and citations used in that version. Each public citation could be stored as a separate object identifying the claim, exact source passage, version and any assessment with its rationale. An external agent could search by publisher and identifiers, retrieve the record, verify its hash and confirm that it belongs to the intended release. Topic search would also require an index. Access to the underlying file in a private evidence repository would remain a separate matter. [Release and discovery plan](../docs/RESEARCH_RELEASE_PLAN.md)

The scope of reuse depends on the meaning of the claim. A second group needing the same table can reuse the locator. If it claims that the result holds for a broader population, it must justify that generalisation. Under the proposal, several releases could reuse an identical citation record. A revised assessment would receive a record of its own pointing to its predecessor. Leima’s contribution would be to make the origin, substance and scope of a check portable. The authors drawing the scientific conclusion remain responsible for its applicability.

## How might scientific practice change?

### When an error turns up in an old study

Suppose a value printed in a table is one thousandth of the value in the original measurement log. An agent can identify the discrepancy, the versions and the units. Before issuing a correction, someone must establish whether the difference came from a printing error, a conversion or a subsequent calibration. An outside group can publish a substantiated correction proposal to which the original authors can respond. An independent recalculation, an amendment to the research repository and a journal’s formal correction are separate events. Their origin and status should remain visible even if the authors disagree or the original data have been lost.

Consequences depend on how the value was used. One later group may have copied it into a model, another measured the quantity independently and a third mentioned the paper in its introduction. A citation map helps locate all three. A claim graph and inspection of the papers help establish where recalculation is needed. A correction might change the magnitude of an effect, reverse a conclusion or affect only the printed table. If the original analysis used the correct value all along, documenting that fact saves future readers work. The impact can also be recorded for teaching materials or a decision report that relied on the old number.

### Scientific memory and disagreement

An old study may have drawn a reasonable conclusion from the evidence available at the time. A later measurement may establish that the conclusion holds only under particular conditions. Readers should be able to distinguish an original error, evidence acquired later and a new question asked retrospectively. A version history can then help reconstruct what a decision maker could reasonably have known on a particular date. A study also deserves credit for showing that the available evidence could not resolve a question.

Accumulated checks could reduce needless duplication while making deliberate replication easier. If ten assessments trace back to the same source copy and the same model, an eleventh similar assessment may add little. An observation made by a different method could be decisive. Groups should also be able to use the same observation in different theories and identify the precise point of disagreement. An open question is a useful research outcome when researchers can say which observation might settle it.

### Expert attention, credit and participation

As automated checks multiply, expert time to assess their significance may become scarce. A poorly scoped objection creates work for everyone who receives it. A well-scoped objection identifies the passage, reasoning, consequences and remaining uncertainty. Review priorities could be evaluated by tracking how many referrals led to a material change and how much expert time each decision required. Rejected proposals and the cost of handling them count too.

A student spotting a measurement error, an archivist preserving an old dataset or a technician tracing a calibration fault might resolve a question that an entire group would otherwise have left open. Recording such work as identifiable contributions could make it usable in evaluations and funding applications. It also creates a temptation to count recorded actions. One difficult, carefully judged source check can be worth more than a long list of easy entries. Responsibility for a publication and credit for an individual contribution need their own conventions.

### Research priorities and funding

An uncertain assumption shared by several projects can make a single new measurement unusually valuable. A field map could help groups fund it together. Yet the map reflects what was accessible. Digitised, open and heavily cited work is easy to see. A field report in a local language or a measurement series held in an archive may remain outside the search. Funders would need to understand how coverage arose before using a map to set priorities. Some resources are worth reserving for questions whose value the existing network cannot yet show.

### Access, permanence and editorial decisions

Portable checks can make participation easier for small groups. Access to subscription sources, data permissions, computing facilities, laboratories and specialists remains uneven. A reader needs to know whether they can inspect the original file, request access or examine only the published rationale. Choosing what to publish permanently requires particular care with personal data and material subject to sharing restrictions. A public citation and a controlled-access original serve different purposes.

The interface also makes editorial decisions. Which review does the reader see first? Does a search display a pending objection in the same way as an adopted correction? Who can respond after the original project has ended? Portable records become more valuable if an independent party can build its own view, verify the release history and present a reasoned dissenting interpretation of the same evidence.

### What would count as progress in 2027?

The first pilot in Leima’s release plan has a concrete goal. An external agent should be able to find a citation using public search instructions, establish that it belongs to the correct research version and open the source passage and assessment. A broader trial could give a revised study to another group and observe whether it identifies the conclusions that need reassessment, explains the limits of the correction and saves time by reusing earlier work. A laboratory trial could trace one result from an order to a published claim and back to the original measurement.

Longer-term outcomes would show up in whether material corrections reach dependent studies, whether careful replication earns credit and whether an unfinished project leaves a usable record for its successor. Bounded projects could already test these practices in 2027. Their scientific value would emerge from how well other people can inspect, use and correct the work they inherit. [First release pilot](../docs/RESEARCH_RELEASE_PLAN.md)
