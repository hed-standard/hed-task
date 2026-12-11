(hedtsk_motor_imagery)=
# Motor Imagery Task

**HED task ID:** `hedtsk_motor_imagery`

**Family:** [Motor performance and speeded response tasks](families/motor_performance.md)

**Also known as:** Kinesthetic Motor Imagery, Imagined Movement, Motor Imagery Paradigm

On a cue, the participant imagines making a movement of a part of the body - a hand, a foot, the tongue, the legs in walking - for a few seconds without moving; the measure is the brain activity recorded while the movement is imagined.

## Description

A cue, often an arrow or a word, tells the participant which movement to imagine, and the participant imagines making it for a few seconds while keeping still. The movement is most often grasping with a hand or opening and closing it; a foot, the tongue, or walking are also used. Periods of imagery alternate with rest. The instruction is usually to imagine the feeling of making the movement and not to picture it from outside, and muscle activity may be recorded to check that no movement is made. Nothing is produced, so the measure is the recording made during the imagery: the drop in mu and beta rhythm power over the sensorimotor cortex, the activity of motor areas in fMRI, or how well a classifier tells one imagined movement from another. The task is a common way of operating a brain-computer interface: a decoder turns the recording into the movement of a bar, a ball or a cursor that the participant watches. Imagining is not a motor action, so the task stays this one whatever the imagery moves on a screen. When the movement is really made, or attempted by someone who cannot make it, the task is no longer imagery.

## Game model

The base form of the task, the one the inclusion test defines, as a game, in the terms
of the [game vocabulary](vocabulary.md). [The task model](../task_model.md) explains the
parts. A variant states only what it changes.

- **Game type:** <a href="vocabulary.html#game-imagine-action">Imagine performing an action</a> (`imagine_action`)
- **Game rules:** every rule takes the default of the game type
- **Game motivators:**
  - *Is there an incentive or motivating factor beyond being asked?* <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- **Game phases:** none beyond the game's own structure
- **Game facets:**
  - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
  - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
  - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
  - Population: <a href="vocabulary.html#facet-population-adults">adults</a>
- **Settings:** <a href="vocabulary.html#setting-number-of-trials">number of trials</a>, <a href="vocabulary.html#setting-number-of-alternatives">number of alternatives</a>
- **Material:** A cue for each movement, such as an arrow pointing to the left or the right.

## Inclusion test

An experiment is an instance of this task when its procedure matches, it manipulates at
least one of the listed variables, and it records at least one of the listed measures.

```{list-table}
:widths: 15 85
:header-rows: 0

* - **Procedure**
  - 1. A cue tells the participant which movement to imagine, and the participant imagines making it for a few seconds without moving.
    2. No response is made; periods of imagery alternate with rest.
* - **Manipulations**
  - - Body part imagined (hand, foot, tongue, legs)
    - Number of different movements cued
    - Kind of imagery instructed (the feeling of the movement, or the sight of it)
    - Feedback from the recording (none, or a display that moves with it)
    - Comparison condition (rest, or the same movement really made)
* - **Measurements**
  - - EEG mu and beta rhythm power over sensorimotor cortex during imagery
    - fMRI activity of motor areas during imagery
    - Accuracy of classifying the imagined movement from the recording
    - Muscle activity (EMG), to check that no movement is made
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
* - With Neurofeedback

    `hedvar_motor_imagery__with_neurofeedback`
  - task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-brain-computer-interface">brain computer interface</a>; feedback: <a href="vocabulary.html#facet-feedback-continuous-feedback">continuous feedback</a>; phases: <a href="vocabulary.html#phase-calibration">calibration</a>, <a href="vocabulary.html#phase-closed-loop-use">closed loop use</a>
  - -
  - A bar, a ball or another display moves with the recording while the participant imagines, so the participant sees how well the imagery is being picked up.
* - Cursor Control

    `hedvar_motor_imagery__cursor_control`
  - stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>; task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-brain-computer-interface">brain computer interface</a>; feedback: <a href="vocabulary.html#facet-feedback-continuous-feedback">continuous feedback</a>; phases: <a href="vocabulary.html#phase-closed-loop-use">closed loop use</a>
  - -
  - A decoder turns the recording into the movement of a cursor, and on each trial the participant uses the imagery to bring the cursor to a target, on one axis or two.
* - Visual Imagery Instruction

    `hedvar_motor_imagery__visual_imagery_instruction`
  - named form
  - -
  - The participant is told to picture the movement as it would look, instead of imagining the feeling of making it.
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
* - Other Body Parts

    `hedvar_motor_imagery__other_body_parts`
  - named form
  - -
  - The imagined movement is of the feet, the tongue or another part of the body instead of a hand, or several body parts are cued in one run.
* - Blocked Imagery

    `hedvar_motor_imagery__blocked_imagery`
  - trial structure: <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
  - -
  - The same movement is imagined over and over through a block of 20 s or more that alternates with rest blocks, instead of one cued movement per trial.
* - Imagined Walking with an Exoskeleton

    `hedvar_motor_imagery__imagined_walking_with_exoskeleton`
  - stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-proprioceptive">proprioceptive</a>; stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-imposed-movement">imposed movement</a>; task I/O device: <a href="vocabulary.html#facet-task-io-device-body-moving-device">body moving device</a>
  - -
  - The participant imagines walking while an exoskeleton moves the legs through the steps, so the imagined movement is at the same time imposed on the limbs.
```

## Studies compared with this task

- [Dreyer et al. (2023)](../papers/dreyer_2023_large_eeg_database.md), Left and right hand motor imagery BCI training, Graz protocol (dataset label imagery): the variant "With Neurofeedback"; 3 differences (draft model)
- [Guttmann-Flury et al. (2025)](../papers/guttmann_flury_2025_dataset_combining_eeg.md), Motor imagery of hand grasping (MI): base form; 2 differences (draft model)
- [Lee et al. (2019)](../papers/lee_2019_openbmi_bci.md), MI paradigm (dataset label imagery): the variant "With Neurofeedback"; 0 differences (draft model)
- [Lioi et al. (2020)](../papers/lioi_2020_simultaneous_eeg_fmri.md), Motor imagery neurofeedback, XP1 (dataset labels MIpre, eegNF, fmriNF, eegfmriNF, MIpost): new variant of the variant "With Neurofeedback"; 4 differences (draft model)
- [Lioi et al. (2020)](../papers/lioi_2020_simultaneous_eeg_fmri.md), Motor imagery neurofeedback, XP2 (dataset labels MIpre, 1dNF, 2dNF, MIpost): new variant of the variant "With Neurofeedback"; 4 differences (draft model)
- [Ortiz et al. (2023)](../papers/ortiz_2023_eeg_database_cognitive.md), Motor imagery of gait while walking in the exoskeleton (dataset event motor_imagery): new variant; 3 differences (draft model)
- [Schalk et al. (2004)](../papers/schalk_2004_bci2000_general_purpose.md), Imagined fist or feet movement, Tasks 2 and 4 (dataset label motion): base form; 2 differences (draft model)
- [Stieger et al. (2021)](../papers/stieger_2021_continuous_sensorimotor_rhythm.md), Left/right cursor control (LR): the variant "Cursor Control"; 1 difference (draft model)
- [Stieger et al. (2021)](../papers/stieger_2021_continuous_sensorimotor_rhythm.md), Up/down cursor control (UD): the variant "Cursor Control"; 1 difference (draft model)
- [Stieger et al. (2021)](../papers/stieger_2021_continuous_sensorimotor_rhythm.md), Two-dimensional cursor control (2D): the variant "Cursor Control"; 1 difference (draft model)

## Cognitive processes

This task is designed to engage the following processes:

- [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning)
- [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation)

## External links

- Cognitive Atlas: [imagined movement](https://www.cognitiveatlas.org/task/id/trm_4c899005b11d5)

- CogPO: [Imagined Movement Paradigm](http://www.wiki.cogpo.org/index.php?title=Imagined_Movement_Paradigm)

