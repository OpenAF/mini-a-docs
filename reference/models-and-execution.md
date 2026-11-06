---
layout: page
title: Models and execution
permalink: /reference/models-and-execution/
section: Reference
section_url: /reference/
description: Types, defaults, behavior, and applicable entry points.
parameter_group: models-and-execution
---

Options in this group use the same names as Mini-A help. **Unset** means the entry point leaves the value unspecified; the description explains conditional behavior. Explicit CLI arguments override agent-file settings and mode defaults.

Start with the [related guide]({{ '/advanced/models/' | relative_url }}) for a worked example.

{% include parameter-group.html group=page.parameter_group %}


## Configuration recipes

## 1. Model Configuration
{: #model-configuration }

Option definitions: [`model`]({{ '/reference/models-and-execution/#param-model' | relative_url }}), [`modellc`]({{ '/reference/models-and-execution/#param-modellc' | relative_url }}), [`modelval`]({{ '/reference/models-and-execution/#param-modelval' | relative_url }}), [`modeldec`]({{ '/reference/models-and-execution/#param-modeldec' | relative_url }}), [`modelvisual`]({{ '/reference/models-and-execution/#param-modelvisual' | relative_url }}), [`usedecide`]({{ '/reference/models-and-execution/#param-usedecide' | relative_url }}), [`modellock`]({{ '/reference/models-and-execution/#param-modellock' | relative_url }}), [`lccontextlimit`]({{ '/reference/models-and-execution/#param-lccontextlimit' | relative_url }}), [`lcescalatedefer`]({{ '/reference/models-and-execution/#param-lcescalatedefer' | relative_url }}), [`lcbudget`]({{ '/reference/models-and-execution/#param-lcbudget' | relative_url }}), [`lcjsonretries`]({{ '/reference/models-and-execution/#param-lcjsonretries' | relative_url }}), [`lcreplytool`]({{ '/reference/models-and-execution/#param-lcreplytool' | relative_url }}), [`orchestration`]({{ '/reference/models-and-execution/#param-orchestration' | relative_url }}), [`orchestrationcontext`]({{ '/reference/models-and-execution/#param-orchestrationcontext' | relative_url }}), [`runmaxtokens`]({{ '/reference/models-and-execution/#param-runmaxtokens' | relative_url }}), [`runmaxtimems`]({{ '/reference/models-and-execution/#param-runmaxtimems' | relative_url }}), [`acceptancereview`]({{ '/reference/memory-and-knowledge/#param-acceptancereview' | relative_url }}), [`acceptanceoptimization`]({{ '/reference/memory-and-knowledge/#param-acceptanceoptimization' | relative_url }}), [`proxyargrepair`]({{ '/reference/memory-and-knowledge/#param-proxyargrepair' | relative_url }}), [`llmcomplexity`]({{ '/reference/models-and-execution/#param-llmcomplexity' | relative_url }}), [`modelstrategy`]({{ '/reference/models-and-execution/#param-modelstrategy' | relative_url }}), [`contractfile`]({{ '/reference/models-and-execution/#param-contractfile' | relative_url }}), [`contractargs`]({{ '/reference/models-and-execution/#param-contractargs' | relative_url }}), [`savecontract`]({{ '/reference/models-and-execution/#param-savecontract' | relative_url }}), [`reusecontract`]({{ '/reference/models-and-execution/#param-reusecontract' | relative_url }}), [`advisorenable`]({{ '/reference/models-and-execution/#param-advisorenable' | relative_url }}), [`advisormaxuses`]({{ '/reference/models-and-execution/#param-advisormaxuses' | relative_url }}), [`advisoronrisk`]({{ '/reference/models-and-execution/#param-advisoronrisk' | relative_url }}), [`advisoronambiguity`]({{ '/reference/models-and-execution/#param-advisoronambiguity' | relative_url }}), [`advisoronharddecision`]({{ '/reference/models-and-execution/#param-advisoronharddecision' | relative_url }}), [`advisorcooldownsteps`]({{ '/reference/models-and-execution/#param-advisorcooldownsteps' | relative_url }}), [`advisorbudgetratio`]({{ '/reference/models-and-execution/#param-advisorbudgetratio' | relative_url }}), [`emergencyreserve`]({{ '/reference/models-and-execution/#param-emergencyreserve' | relative_url }}), [`harddecision`]({{ '/reference/models-and-execution/#param-harddecision' | relative_url }}), [`evidencegate`]({{ '/reference/models-and-execution/#param-evidencegate' | relative_url }}), [`evidencegatestrictness`]({{ '/reference/models-and-execution/#param-evidencegatestrictness' | relative_url }}), [`rpm`]({{ '/reference/models-and-execution/#param-rpm' | relative_url }}), [`tpm`]({{ '/reference/models-and-execution/#param-tpm' | relative_url }}).



---

## 6. Deep Research
{: #deep-research }

Option definitions: [`deepresearch`]({{ '/reference/models-and-execution/#param-deepresearch' | relative_url }}), [`validationgoal`]({{ '/reference/models-and-execution/#param-validationgoal' | relative_url }}), [`valgoal`]({{ '/reference/models-and-execution/#param-valgoal' | relative_url }}), [`modelval`]({{ '/reference/models-and-execution/#param-modelval' | relative_url }}), [`maxcycles`]({{ '/reference/models-and-execution/#param-maxcycles' | relative_url }}), [`validationthreshold`]({{ '/reference/models-and-execution/#param-validationthreshold' | relative_url }}), [`persistlearnings`]({{ '/reference/models-and-execution/#param-persistlearnings' | relative_url }}).



---

## 7. Planning
{: #planning }

Option definitions: [`useplanning`]({{ '/reference/models-and-execution/#param-useplanning' | relative_url }}), [`forceplanning`]({{ '/reference/models-and-execution/#param-forceplanning' | relative_url }}), [`planstyle`]({{ '/reference/models-and-execution/#param-planstyle' | relative_url }}), [`earlystopthreshold`]({{ '/reference/models-and-execution/#param-earlystopthreshold' | relative_url }}), [`planmode`]({{ '/reference/models-and-execution/#param-planmode' | relative_url }}), [`validateplan`]({{ '/reference/models-and-execution/#param-validateplan' | relative_url }}), [`convertplan`]({{ '/reference/models-and-execution/#param-convertplan' | relative_url }}), [`resumefailed`]({{ '/reference/models-and-execution/#param-resumefailed' | relative_url }}), [`planfile`]({{ '/reference/models-and-execution/#param-planfile' | relative_url }}), [`planformat`]({{ '/reference/models-and-execution/#param-planformat' | relative_url }}), [`plancontent`]({{ '/reference/models-and-execution/#param-plancontent' | relative_url }}), [`updatefreq`]({{ '/reference/models-and-execution/#param-updatefreq' | relative_url }}), [`updateinterval`]({{ '/reference/models-and-execution/#param-updateinterval' | relative_url }}), [`forceupdates`]({{ '/reference/models-and-execution/#param-forceupdates' | relative_url }}), [`planlog`]({{ '/reference/models-and-execution/#param-planlog' | relative_url }}), [`saveplannotes`]({{ '/reference/models-and-execution/#param-saveplannotes' | relative_url }}), [`showthinking`]({{ '/reference/output-and-diagnostics/#param-showthinking' | relative_url }}).



---

## 7a. Outer Loop Autonomous Coding
{: #a-outer-loop-autonomous-coding }

Option definitions: [`outerloop`]({{ '/reference/models-and-execution/#param-outerloop' | relative_url }}), [`outerloopinstructions`]({{ '/reference/models-and-execution/#param-outerloopinstructions' | relative_url }}), [`taskfile`]({{ '/reference/models-and-execution/#param-taskfile' | relative_url }}), [`specfile`]({{ '/reference/models-and-execution/#param-specfile' | relative_url }}), [`outerloopsessionid`]({{ '/reference/models-and-execution/#param-outerloopsessionid' | relative_url }}), [`outerloopmaxcycles`]({{ '/reference/models-and-execution/#param-outerloopmaxcycles' | relative_url }}), [`outerloopmaxtime`]({{ '/reference/models-and-execution/#param-outerloopmaxtime' | relative_url }}), [`outerloopstoponrepeat`]({{ '/reference/models-and-execution/#param-outerloopstoponrepeat' | relative_url }}), [`outerloopmaxnochange`]({{ '/reference/models-and-execution/#param-outerloopmaxnochange' | relative_url }}).



---

## 13. Rate Limiting
{: #rate-limiting }

Option definitions: [`rpm`]({{ '/reference/models-and-execution/#param-rpm' | relative_url }}), [`tpm`]({{ '/reference/models-and-execution/#param-tpm' | relative_url }}), [`rtm`]({{ '/reference/models-and-execution/#param-rtm' | relative_url }}).
