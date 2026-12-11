(hedtsk_oddball)=
# Oddball Task

**HED task ID:** `hedtsk_oddball`

**Family:** [Oddball, vigilance and continuous performance tasks](families/oddball_and_vigilance.md)

**Also known as:** P300 Task, Auditory Oddball, Visual Oddball

Sequence of standards with rare deviants or targets; deviants elicit a large positive ERP around 300 ms (P3a/P3b), indexing attention and context updating.

## Description

Participants are presented with a stimulus stream containing frequent standard stimuli (80% of trials) and infrequent target (oddball) stimuli (20%) that differ in some dimension (pitch, color, shape). Participants respond (button press) to targets. Target detection elicits the P3b ERP component (300-600 ms, parietal maximum), reflecting stimulus evaluation and working memory updating. Novel or unexpected stimuli also elicit the P3a component (frontocentral), reflecting automatic attention capture. The paradigm is widely used as a biomarker of cognitive function and has clinical applications in ADHD, schizophrenia, and traumatic brain injury.

## Game model

The base form of the task, the one the inclusion test defines, as a game, in the terms
of the [game vocabulary](vocabulary.md). [The task model](../task_model.md) explains the
parts. A variant states only what it changes.

- **Game type:** <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a> (`respond_to_rule`)
- **Game rules:** the answers that differ from the defaults of the game type
  - *What does the rule ask about each stimulus?* <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
  - *Must the player ever hold back?* <a href="vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a>
  - *How often does the target stimulus, the stimulus that calls for the main response, occur?* <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a>
- **Game motivators:**
  - *Is there an incentive or motivating factor beyond being asked?* <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- **Game phases:** none beyond the game's own structure
- **Game facets:**
  - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
  - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- **Settings:** <a href="vocabulary.html#setting-target-probability">target probability</a>
- **Material:** A stream of frequent standard items and rare target items that differ in pitch, shape or another feature - usually tones through headphones, or shapes or letters on a screen - sometimes with novel non-target events.

## Inclusion test

An experiment is an instance of this task when its procedure matches, it manipulates at
least one of the listed variables, and it records at least one of the listed measures.

```{list-table}
:widths: 15 85
:header-rows: 0

* - **Procedure**
  - 1. A sequence of frequent standard stimuli is occasionally interrupted by rare target (and sometimes novel) stimuli.
    2. Participants count or respond to targets.
* - **Manipulations**
  - - Target probability (typically 10-20%)
    - Stimulus modality (auditory, visual)
    - Inclusion of novel non-target deviants
    - ISI
    - Response requirement (none vs. count or respond)
    - Standard tone (roving vs. fixed)
* - **Measurements**
  - - P3b amplitude and latency to targets
    - P3a to novels
    - Target detection accuracy and RT
    - N2 component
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
* - Active Counting vs. Button-Press Response

    `hedvar_oddball__active_counting_vs_button_press_response`
  - task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>; stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>; stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>; rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-count">count</a>; response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-covert-response">covert response</a>
  - -
  - The participant keeps a silent count of the rare events and reports the total at the end instead of pressing to each one; the standard procedure already allows either.
* - Roving Paradigm

    `hedvar_oddball__roving_paradigm`
  - stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>; stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>; task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>; rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a>; reference: <a href="vocabulary.html#rule-respond-to-rule-reference-held-in-mind">held in mind</a>
  - -
  - A tone repeats and is then replaced by a new tone that becomes the new standard, so any response is to a change from the preceding tone rather than to a fixed rare stimulus; the description does not say whether a response is required.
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
* - Three-Stimulus Novelty Oddball

    `hedvar_oddball__three_stimulus_novelty_oddball`
  - stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="vocabulary.html#facet-stimulus-type-nonvocal-sounds">nonvocal sounds</a>; stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>; task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
  - -
  - Rare, varied novel sounds are added as a third event type that the participant ignores while still responding to the rare target.
* - Visual Oddball

    `hedvar_oddball__visual_oddball`
  - stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>; stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>; task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
  - [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
  - The common and rare events are shapes or letters on a screen instead of tones.
* - Passive Oddball

    `hedvar_oddball__passive_oddball`
  - task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>; stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>; stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
  - -
  - No response or count is required and the participant may do something else while the sounds play, so there is no job at all.
* - Duration Deviance Oddball

    `hedvar_oddball__duration_deviance_oddball`
  - stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>; stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>; task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
  - -
  - The rare tone differs from the common one in duration rather than pitch.
* - Cross-Modal Oddball

    `hedvar_oddball__cross_modal_oddball`
  - stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>; task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>; stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
  - [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
  - Common and rare events come in different senses, or the stream mixes senses and the participant responds to rare events in either.
* - Emotional Oddball

    `hedvar_oddball__emotional_oddball`
  - stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>; stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>; emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>; social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>; task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
  - [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
  - The rare events are emotional pictures or faces in a stream of neutral ones, shown on a screen.
```

## Studies compared with this task

- [Bathelt et al. (2026)](../papers/bathelt_2026_loneliness_brain_distinguishing.md), Roving oddball task with angry and happy faces (dataset labels RovingOddball, roddball): base form; 1 difference (draft model)
- [Cavanagh and Castellanos (2016)](../papers/cavanagh_2016_identification_canonical_neural.md), Oddball task (exemplar task): the variant "Active Counting vs. Button-Press Response"; 3 differences (draft model)
- [Cavanagh et al. (2019)](../papers/cavanagh_2019_erps_predict_symptomatic.md), Three-stimulus auditory oddball (dataset label ThreeStimAuditoryOddball): the variant "Active Counting vs. Button-Press Response"; 2 differences (draft model)
- [Clark and Hillyard (1996)](../papers/clark_1996_spatial_selective_attention.md), Sustained spatial attention to one of two checkerboard locations, rare-target detection (attend-left and attend-right runs): new variant; 3 differences (draft model)
- [Guttmann-Flury et al. (2025)](../papers/guttmann_flury_2025_dataset_combining_eeg.md), P300 speller with four-letter and five-letter words (P3004L, P3005L): new variant; 5 differences (draft model)
- [Hajcak et al. (2005)](../papers/hajcak_2005_brain_potentials_associated.md), Visual oddball counting task (Experiment 2 control, footnote 2): the variant "Active Counting vs. Button-Press Response"; 4 differences (draft model)
- [Huang et al. (2022)](../papers/huang_2022_m3cv_multi_subject.md), Visual oddball, counting red squares (dataset label p300): new variant; 3 differences (draft model)
- [Isbell et al. (2024)](../papers/isbell_2024_childhood_family_socioeconomic.md), Active visual oddball: new variant; 2 differences (draft model)
- [Isbell et al. (2025)](../papers/isbell_2025_cognitive_electrophysiology_socioeconomic.md), Active visual oddball: new variant; 2 differences (draft model)
- [Kappenman et al. (2021)](../papers/kappenman_2021_erp_core.md), P3: new variant; 2 differences (draft model)
- [Lee et al. (2019)](../papers/lee_2019_openbmi_bci.md), ERP speller paradigm: new variant; 4 differences (draft model)
- [Liebherr et al. (2021)](../papers/liebherr_2021_eeg_behavioral_correlates.md), Auditory oddball, Count task (deviants counted, in Lab, Field and Campus): new variant of the variant "Active Counting vs. Button-Press Response"; 3 differences (draft model)
- [Nugent et al. (2022)](../papers/nugent_2022_nimh_intramural_healthy.md), Three-stimulus oddball task (dataset label oddball): base form; 0 differences (draft model)
- [Reed et al. (2022)](../papers/reed_2022_selective_contributions_executive.md), visual oddball: new variant; 2 differences (draft model)
- [Reinke et al. (2026)](../papers/reinke_2025_hemispheric_asymmetries_eeg.md), Words task (dataset label words): base form; 1 difference (draft model)
- [Reinke et al. (2026)](../papers/reinke_2025_hemispheric_asymmetries_eeg.md), Faces task (dataset label faces): base form; 1 difference (draft model)
- [Reinke et al. (2026)](../papers/reinke_2025_hemispheric_asymmetries_eeg.md), Emotions task (dataset labels emotions and emotios): base form; 1 difference (draft model)
- [Reinke et al. (2026)](../papers/reinke_2025_hemispheric_asymmetries_eeg.md), Houses task (dataset label houses): base form; 1 difference (draft model)
- [Singh et al. (2023)](../papers/singh_2023_evoked_midfrontal_activity.md), Cross-modal oddball distractor task (dataset label Oddball): new variant; 5 differences (draft model)

## Cognitive processes

This task is designed to engage the following processes:

- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Temporal attention](../processes/selective_and_sustained_attention.md#hed-temporal-attention)
- [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture)
- [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention)
- [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating)

## Key references

- Sutton, S., Braren, M., Zubin, J., & John, E. R. (1965). Evoked-potential correlates of stimulus uncertainty. *Science*, 150(3700), 1187-1188. ([DOI](https://doi.org/10.1126/science.150.3700.1187), [PubMed](https://pubmed.ncbi.nlm.nih.gov/5852977/))
- Donchin, E., & Coles, M. G. H. (1988). Is the P300 component a manifestation of context updating? *Behavioral and Brain Sciences*, 11(3), 357-374. ([DOI](https://doi.org/10.1017/s0140525x00058027))
- Polich, J. (2007). Updating P300: An integrative theory of P3a and P3b. *Clinical Neurophysiology*, 118(10), 2128-2148. ([DOI](https://doi.org/10.1016/j.clinph.2007.04.019), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17573239/))

## Further references

- Linden, D. E. J. (2005). The P300: Where in the brain is it produced and what does it tell us? *Neuroscientist*, 11(6), 563-576. [Updated: Bledowski, C., et al. (2004). Localizing P300 generators in visual target and distractor processing: A combined event-related potential and functional magnetic resonance imaging study. *Journal of Neuroscience*, 24(42), 9353-9360.] ([DOI](https://doi.org/10.1177/1073858405280524), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16282597/))
- Twomey, D. M., Murphy, P. R., Kelly, S. P., & O'Connell, R. G. (2015). The classic P300 encodes a build-to-threshold decision variable. *European Journal of Neuroscience*, 42(1), 1636-1643. ([DOI](https://doi.org/10.1111/ejn.12936), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25925534/))
- Kelly, S. P., & O'Connell, R. G. (2013). Internal and external influences on the rate of sensory evidence accumulation in the human brain. *Journal of Neuroscience*, 33(50), 19434-19441. ([DOI](https://doi.org/10.1523/jneurosci.3355-13.2013), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24336710/))

## External links

- Cognitive Atlas: [oddball task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949bf6)

- CogPO: [Oddball Discrimination Paradigm](http://www.wiki.cogpo.org/index.php?title=Oddball_Discrimination_Paradigm)

