(hedtsk_eriksen_flanker)=
# Eriksen Flanker Task

**Family:** [Conflict and interference tasks](families/conflict_and_interference.md)

**Also known as:** Flanker, Flanker Task

The Eriksen Flanker Task measures selective attention and the ability to inhibit responses to irrelevant flanking stimuli. Participants view a brief display of five items arranged horizontally, with a central target flanked by two non-target items on each side. The central target requires a specific response, while flanking items may be congruent (same response), incongruent (opposite response), or neutral. Participants respond via speeded button press while ignoring flankers. The flanker compatibility effect (slowed RT and increased errors on incongruent trials) indexes the degree of response competition and the efficiency of attentional filtering.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants identify a central target (arrow or letter) flanked by congruent, incongruent, or neutral distractors.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring items</a>
- Response demand: Depends on the variation
- Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Stream: <a href="vocabulary.html#rule-respond-to-rule-stream-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-proportion-congruent">proportion congruent</a>, <a href="vocabulary.html#setting-spatial-separation">spatial separation</a>
- Material: A row of five items, a central arrow or letter between flankers that call for the same response, the opposite response or neither.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Flanker congruency
  - Flanker-target distance
  - Proportion congruent
  - Response deadline
  - Stimulus type (arrows, letters, color patches, digits, emotional faces or pictures)
  - Added no-go signal on a minority of trials
- Measures:
  - RT and accuracy
  - Congruency effect (incongruent - congruent RT)
  - Delta plots (interference across RT distribution)
  - Conflict adaptation (Gratton effect)

## Cognitive processes

Every variation of the task is designed to engage:

- [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control)
- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring)
- [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict)
- [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-color-flanker"></span>Color Flanker
  - The response is to the color of a central patch while flanking patches share the color or carry the other response's color.
  - - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
* - <span id="variation-combined-flanker-go-no-go"></span>Combined Flanker + Go/No-Go
  - On a minority of trials a display feature signals that no response should be made, so responding is withheld under flanker conflict.
  - - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a>
    - Also engages: [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition)
* - <span id="variation-emotional-flanker"></span>Emotional Flanker
  - The central item and flankers are expressive faces or pictures and the participant classifies the central emotion.
  - - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>, <a href="vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit emotion task</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Also engages: [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition)
* - <span id="variation-eriksen-flanker-task-original-form"></span>Eriksen Flanker Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
* - <span id="variation-letter-flanker"></span>Letter Flanker
  - Letters replace arrows with an arbitrary letter-to-key mapping; the original 1974 form.
  - - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
* - <span id="variation-numerical-flanker"></span>Numerical Flanker
  - Digits replace arrows and the participant classifies the central digit against a boundary (larger or smaller than 5) while flanking digits fall on the same or the other side.
  - - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>
```

## Studies compared with this task

- [Clayson et al. (2025)](../papers/clayson_2023_registered_replication_report.md), Flanker task: base form; 2 differences (draft model)
- [Clayson et al. (2024)](../papers/clayson_2024_registered_report_twosite.md), Flanker task A: base form; 2 differences (draft model)
- [Clayson et al. (2024)](../papers/clayson_2024_registered_report_twosite.md), Flanker task B: base form; 2 differences (draft model)
- [Clayson et al. (2024)](../papers/clayson_2024_registered_report_twosite.md), Flanker task C: base form; 2 differences (draft model)
- [Folivi et al. (2025)](../papers/folivi_2025_cognitive_instability_aspect.md), Visual flanker task: base form; 1 difference (draft model)
- [Hajcak et al. (2005)](../papers/hajcak_2005_ern_significance_errors.md), Arrowhead flanker task with 5- or 100-point cues: new variant; 8 differences (draft model)
- [Hajcak et al. (2005)](../papers/hajcak_2005_ern_significance_errors.md), Arrowhead flanker task under evaluation and control conditions: base form; 7 differences (draft model)
- [Hajcak and Foti (2008)](../papers/hajcak_2008_errors_aversive_defensive.md), Arrow flanker task with startle probes: new variant; 4 differences (draft model)
- [Hajcak and Foti (2008)](../papers/hajcak_2008_errors_aversive_defensive.md), Arrow flanker task without startle probes (comparison sample, footnote 1): base form; 2 differences (draft model)
- [Isbell et al. (2024)](../papers/isbell_2024_childhood_family_socioeconomic.md), Flanker: base form; 2 differences (draft model)
- [Isbell et al. (2025)](../papers/isbell_2025_cognitive_electrophysiology_socioeconomic.md), Flanker: base form; 2 differences (draft model)
- [Kappenman et al. (2021)](../papers/kappenman_2021_erp_core.md), flankers: base form; 2 differences (draft model)

## Cognitive processes

This task is designed to engage the following processes:

- [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control)
- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring)
- [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict)
- [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection)

## Key references

- Eriksen, B. A., & Eriksen, C. W. (1974). Effects of noise letters upon the identification of a target letter in a nonsearch task. *Perception & Psychophysics*, 16(2), 143-149. ([DOI](https://doi.org/10.3758/bf03203267))
- Botvinick, M. M., Braver, T. S., Barch, D. M., Carter, C. S., & Cohen, J. D. (2001). Conflict monitoring and cognitive control. *Psychological Review*, 108(3), 624-652. ([DOI](https://doi.org/10.1037/0033-295x.108.3.624), [PubMed](https://pubmed.ncbi.nlm.nih.gov/11488380/))
- Egner, T., & Hirsch, J. (2005). Cognitive control mechanisms resolve conflict through cortical amplification of task-relevant information. *Nature Neuroscience*, 8(12), 1784-1790. ([DOI](https://doi.org/10.1038/nn1594), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16286928/))

## Further references

- White, C. N., Servant, M., & Logan, G. D. (2018). Testing the validity of conflict drift-diffusion models for use in estimating cognitive processes: A parameter-recovery study. *Psychonomic Bulletin & Review*, 25(1), 323-330. ([DOI](https://doi.org/10.3758/s13423-017-1271-2))
- Ulrich, R., Schröter, H., Leuthold, H., & Birngruber, D. (2015). Automatic and controlled stimulus processing in conflict tasks: Superimposed diffusion processes and delta functions. *Cognitive Psychology*, 78, 148-174. ([DOI](https://doi.org/10.1016/j.cogpsych.2015.02.005), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25909766/))
- Servant, M., & Logan, G. D. (2019). Dynamics of attentional focusing in the Eriksen flanker task. *Attention, Perception, & Psychophysics*, 81, 2710-2721. ([DOI](https://doi.org/10.3758/s13414-019-01796-3), [PubMed](https://pubmed.ncbi.nlm.nih.gov/31250363/))
- Donner, T. H., Siegel, M., Fries, P., & Engel, A. K. (2009). Buildup of choice-predictive activity in human motor cortex during perceptual decision making. *Current Biology*, 19(18), 1581-1585. ([DOI](https://doi.org/10.1016/j.cub.2009.07.066), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19747828/))

## External links

- Cognitive Atlas: [Eriksen flanker task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949a4f)

- CogPO: [Flanker Task Paradigm](http://www.wiki.cogpo.org/index.php?title=Flanker_Task_Paradigm)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- ERP CORE: [10.82901/nemar.nm000132](https://doi.org/10.82901/nemar.nm000132)
- Registered Replication Report of ERN/Pe Psychometrics: [10.82901/nemar.on004602](https://doi.org/10.82901/nemar.on004602)
- Registered Report of ERN During Three Versions of a Flanker Task: [10.82901/nemar.on004883](https://doi.org/10.82901/nemar.on004883)
- Registered Report of ERN During Three Versions of a Flanker Task: [10.82901/nemar.on004883](https://doi.org/10.82901/nemar.on004883)
- Registered Report of ERN During Three Versions of a Flanker Task: [10.82901/nemar.on004883](https://doi.org/10.82901/nemar.on004883)
- Cognitive Electrophysiology in Socioeconomic Context in Adulthood: [10.82901/nemar.on005863](https://doi.org/10.82901/nemar.on005863)
- Cognitive Electrophysiology in Socioeconomic Context in Adulthood: An EEG dataset: [10.82901/nemar.on006018](https://doi.org/10.82901/nemar.on006018)
- PURSUE LRP/ERN Flanker: [10.82901/nemar.on007139](https://doi.org/10.82901/nemar.on007139)

