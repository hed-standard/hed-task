(hedtsk_meditation)=
# Meditation Task

**HED task ID:** `hedtsk_meditation`

**Family:** [Spontaneous thought tasks](families/spontaneous_thought.md) (also [Metacognition, agency and interoception tasks](families/metacognition_and_interoception.md))

**Also known as:** Focused Attention Meditation, Breath Awareness Meditation, Mindfulness Meditation, Meditation Block

Participant sits still, usually with eyes closed, and keeps attention on the breath for a block of several minutes, bringing it back whenever it wanders; nothing is presented and nothing is reported during the block.

## Description

The participant is asked to sit quietly, usually with eyes closed, and to keep attention on the sensations of breathing. When they notice that the mind has wandered they are to bring attention back to the breath without judging the lapse. The block lasts from a few minutes to half an hour, and no stimulus is presented and no response is required while it runs. The task is used to study the state itself, to compare people with long practice against novices, and to compare meditation against rest or instructed mind wandering in the same people. Other practices replace the breath with another object or with none: a silently repeated phrase, open awareness of whatever arises, or feelings of goodwill toward others. What happened during the block can be asked afterwards, for example how deep the meditation was or how often the mind wandered. When the participant must press a button on each breath, or whenever they catch the mind wandering, there is a response to score and the task is no longer only holding a state.

## Game model

The base form of the task, the one the inclusion test defines, as a game, in the terms
of the [game vocabulary](vocabulary.md). [The task model](../task_model.md) explains the
parts. A variant states only what it changes.

- **Game type:** <a href="vocabulary.html#game-hold-state">Hold a state</a> (`hold_state`)
- **Game rules:** none are defined for this game type
- **Game motivators:**
  - *Is there an incentive or motivating factor beyond being asked?* <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- **Game phases:** none beyond the game's own structure
- **Game facets:**
  - Trial structure: <a href="vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a>
  - Population: <a href="vocabulary.html#facet-population-adults">adults</a>
- **Settings:** <a href="vocabulary.html#setting-block-duration">block duration</a>

## Inclusion test

An experiment is an instance of this task when its procedure matches, it manipulates at
least one of the listed variables, and it records at least one of the listed measures.

```{list-table}
:widths: 15 85
:header-rows: 0

* - **Procedure**
  - 1. Participant sits still, usually with eyes closed, for a block of several minutes with no stimulus to process and no response to make.
    2. The instruction is to keep attention on a chosen object, usually the breath, and to return to it whenever attention wanders.
* - **Manipulations**
  - - Kind of practice (focused attention, open monitoring, mantra, loving-kindness)
    - Experience of the participant (long-term practitioner or novice)
    - Comparison state (rest, instructed mind wandering)
    - Block duration
    - Eye state (open or closed)
* - **Measurements**
  - - Spontaneous EEG or MEG spectra during the block
    - fMRI activity and connectivity during the block
    - Heart rate and respiration
    - Ratings after the block (depth of meditation, mind wandering, drowsiness)
```

## Variants

Attested forms of the task that change the participant's job: a rule, the phases, a
second game combined in, or a change the vocabulary cannot yet code (said in the note).
Each states only what differs from the base form above and inherits the rest. The
identifier is `hedvar_<task>__<variant>`.

```{list-table}
:widths: 22 33 15 30
:header-rows: 1

* - Name
  - What differs
  - Processes added
  - Note
* - Open Monitoring Meditation

    `hedvar_meditation__open_monitoring`
  - named form
  - -
  - There is no single object of attention; the participant stays aware of whatever thoughts, sounds or sensations arise, without following any of them.
* - Mantra Meditation

    `hedvar_meditation__mantra`
  - named form
  - -
  - The participant silently repeats a word or phrase and returns to it when attention wanders, instead of attending to the breath.
* - Practitioner's Own Practice

    `hedvar_meditation__own_practice`
  - named form
  - -
  - Long-term practitioners are asked to do the practice of their own tradition, so what is done in the block differs between groups.
```

## Versions

Named ways of running the base form with the same job: another sense, material or
device, or a named instrument. Each states only what differs from the base form and
inherits the rest; a named instrument may differ in name only. A paper's task is
compared with the base form or a variant, never with a version.

```{list-table}
:widths: 22 33 15 30
:header-rows: 1

* - Name
  - What differs
  - Processes added
  - Note
* - Loving-Kindness Meditation

    `hedvar_meditation__loving_kindness`
  - emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotion-induction">emotion induction</a>
  - -
  - The participant brings to mind feelings of goodwill and compassion toward themselves and other people, instead of attending to the breath.
* - Guided Meditation

    `hedvar_meditation__guided`
  - stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>; task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>
  - -
  - Recorded spoken instructions lead the participant through the block, instead of a single instruction given before it.
```

## Studies compared with this task

- [Braboszcz et al. (2017)](../papers/braboszcz_2017_increased_gamma_brainwave.md), Meditation block (MED): the variant "Practitioner's Own Practice"; 0 differences (draft model)
- [Brandmeyer and Delorme (2020)](../papers/brandmeyer_2020_closed_loop_frontal.md), Frontal midline theta neurofeedback with focused-attention meditation (real or sham feedback): new variant; 2 differences (draft model)

## Cognitive processes

This task is designed to engage the following processes:

- [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention)
- [Interoceptive awareness](../processes/awareness_agency_and_metacognition.md#hed-interoceptive-awareness)
- [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering)
- [Metacognitive control](../processes/awareness_agency_and_metacognition.md#hed-metacognitive-control)

## Further references

- Lutz, A., Slagter, H. A., Dunne, J. D., & Davidson, R. J. (2008). Attention regulation and monitoring in meditation. *Trends in Cognitive Sciences*, 12(4), 163-169. ([DOI](https://doi.org/10.1016/j.tics.2008.01.005))

## External links

- Cognitive Atlas: [meditation task](https://www.cognitiveatlas.org/task/id/trm_4fb4175126374)

