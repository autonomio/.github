<h1><a href="https://autonom.io"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/opening-night.svg"><img src="figures/opening-paper.svg" width="834" alt="Research infra every researcher can run"></picture></a></h1>

<a href="https://autonom.io/solutions/"><img src="figures/pipeline.svg" width="834" alt="One investigation in seven steps, drawn in pixels. A question goes to Canary for a systematic review. The evidence still needed is recorded in the Resolvent world-model. Poise builds and tests an instrument, the findings are linked in the world-model, and Galley writes the manuscript that is submitted."></a>

Autonomio is an independent, non-profit AI research laboratory in Finland. With its open-source tools, a single researcher in any field can direct an investigation from an ordinary laptop. Canary reviews the literature and identifies the evidence still needed. Poise builds and tests the instrument to obtain it. Galley develops the findings into a manuscript. Resolvent links them to their methods and evidence for the next researcher.

[Solutions](https://autonom.io/solutions/) &nbsp;·&nbsp; [Milfoil](https://autonom.io/milfoil/) &nbsp;·&nbsp; [Matroska](https://autonom.io/matroska/) &nbsp;·&nbsp; [Articles](https://autonom.io/blog/) &nbsp;·&nbsp; [About](https://autonom.io/about/)

## From question to thesis

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/autonomio/canary"><img src="figures/canary.svg" width="390" alt="Three source passages support, qualify and contradict one finding. Three questions stay open."></a>
<h3><a href="https://github.com/autonomio/canary">Canary</a></h3>
<p>Reads the selected papers in full and links each finding to the passages that support, qualify or contradict it. What stays open is recorded too.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/autonomio/poise"><img src="figures/poise.svg" width="390" alt="Three agents build in parallel, their work is weighed in review, and three tests pass."></a>
<h3><a href="https://github.com/autonomio/poise">Poise</a></h3>
<p>Builds and maintains the software instrument a study requires. Agents implement it in parallel, separate agents review it, and the tests decide.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/autonomio/galley"><img src="figures/galley.svg" width="390" alt="Notes become a thesis. Two of its citations match their source passages and one does not, so it is rejected."></a>
<h3><a href="https://github.com/autonomio/galley">Galley</a></h3>
<p>Develops a thesis into a typeset manuscript from notes, a transcribed discussion or results, and checks each citation against its source passage.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/autonomio/resolvent"><img src="figures/resolvent.svg" width="390" alt="A network of claims. Four are established, two disagree, and two questions stay open."></a>
<h3><a href="https://github.com/autonomio/resolvent">Resolvent</a></h3>
<p>Maintains one shared world-model across investigations, in which every claim retains its scope, its uncertainty and its evidence.</p>
</td>
</tr>
</table>

## A programmable laboratory for discovery

<a href="https://github.com/autonomio/Milfoil"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/milfoil-night.svg"><img src="figures/milfoil-paper.svg" width="834" alt="Resonance in a driven spring: forty sections of amplitude against stiffness, each for a heavier mass, so the narrow peak moves across the surface."></picture></a>

[Milfoil](https://github.com/autonomio/Milfoil) compiles declarative manifests into reproducible experiments across 56 families of phenomena. The plate shows one of them, a driven spring whose narrow peak moves as its mass grows. A coarse grid can miss that peak entirely. The exact sweep covers 1,000,002,000,001 settings and finds the 34,982,535 that move the spring by half a metre or more.

It also takes a claim and looks for the case that breaks it. A tank starts at 12 L, drains at 2 L/s and fills at 3 to 4 L/s. After four seconds, does it hold 19 L or less?

```console
$ milfoil tank.json | jq -c '.. | .counterexample? // empty'
{"assignments":{"inflow":"4"},"value":"20"}
```

Not always. At 4 L/s it holds 20 L. [Reproduce the result](https://github.com/autonomio/Milfoil/blob/main/docs/quickstart.md)

## Frontier AI on the computers researchers already use

<a href="https://autonom.io/matroska/"><img src="figures/matroska.svg" width="834" alt="Five Matroska dolls in a row, each three quarters the size of the one before and holding all that follow. They stand for the stages of the programme: 2026, data, training, inference and 2030."></a>

[Project Matroska](https://autonom.io/matroska/) is Autonomio’s direct challenge to a system in which only a few frontier AI labs can afford to train models with the capabilities of human researchers. It began in 2026 with a measurement rig on an ordinary laptop. The rig’s measurements guide reductions in the computation that data preparation, training and inference require. The programme concludes by 2030 with self-assembling binary logic circuitry that runs on conventional hardware.

## What each tool leaves behind

| Tool | What you keep | What checked it |
| --- | --- | --- |
| [Canary](https://github.com/autonomio/canary) | The review, its source passages and its open questions | A separate agent, against the passages |
| [Poise](https://github.com/autonomio/poise) | The instrument and its tests | Separate agents in review, then the tests |
| [Galley](https://github.com/autonomio/galley) | The manuscript and its verified citations | A model from a different family, then model referees |
| [Resolvent](https://github.com/autonomio/resolvent) | The claims, with their uncertainty and evidence | Independent review, then continuous integration |
| [Milfoil](https://github.com/autonomio/Milfoil) | A receipt from which the experiment can be replayed | Independent solvers |

## Libraries

- [Talos](https://github.com/autonomio/talos) turns the model you already have into a repeatable parameter experiment, with Keras, TensorFlow or PyTorch. Researchers have used it since 2018.
- [Wrangle](https://github.com/autonomio/wrangle) turns research files into checked analysis tables, and keeps the evidence of how they were prepared.
- [Terasweep](https://github.com/autonomio/Terasweep) fits established models and sweeps their settings in Rust, and matches their reference outputs.

## We started by playing with computers. We never really stopped.

<a href="https://autonom.io/contact/"><img src="figures/call.svg" width="834" alt="Bring a question"></a>
