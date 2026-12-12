(hedtsk_simon)=
# Simon Task

**Family:** [Conflict and interference tasks](families/conflict_and_interference.md)

**Also known as:** Simon Effect Task, Spatial Compatibility

The Simon Task measures the effect of spatial stimulus-response correspondence on performance. Participants respond to a non-spatial stimulus attribute (e.g., color: press left for red, right for blue) while the stimulus appears on either the left or right side of the screen. When stimulus location corresponds with the assigned response side (congruent), responses are faster and more accurate than when they do not correspond (incongruent). The Simon effect reflects automatic activation of a spatially corresponding response that must be overridden when incongruent. The task is a foundational paradigm for studying stimulus-response compatibility and dimensional overlap.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Stimuli varying on a non-spatial attribute (color, shape) appear on the left or right. Participants respond with spatially mapped keys. On incongruent trials, stimulus location conflicts with response location.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Competitor: Depends on the variation
- Cue: Depends on the variation
- Response demand: Depends on the variation
- Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Stream: <a href="vocabulary.html#rule-respond-to-rule-stream-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-eccentricity">eccentricity</a>, <a href="vocabulary.html#setting-proportion-congruent">proportion congruent</a>
- Material: Stimuli that differ in color, shape or pitch and appear on the left or the right of the screen, or sound in the left or the right ear.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Spatial congruency (stimulus side matches or conflicts with response side)
  - Stimulus eccentricity
  - Proportion congruent
  - Stimulus and response axis (vertical vs. horizontal)
  - Accessory tone (same side, opposite side, center)
  - Prior stimulus-response mapping (reversed training or instruction)
  - Number of participants (joint vs. individual)
  - Added flankers around the lateral stimulus
  - Stimulus type (emotional faces or words)
- Measures:
  - Simon effect (RT difference: incongruent - congruent)
  - Accuracy
  - Delta-plot analysis of time-course of interference

## Cognitive processes

Every variation of the task is designed to engage:

- [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict)
- [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control)
- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring)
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
* - <span id="variation-auditory-simon-task"></span>Auditory Simon Task
  - A tone in the left or right ear is classified by pitch, so the irrelevant location is the ear of presentation.
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a>
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>
    - Also engages: [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception)
* - <span id="variation-emotional-simon-task"></span>Emotional Simon Task
  - Emotional faces or words appear left or right and the response is based on their emotion, or the keys carry positive and negative meanings so emotional content conflicts with the response.
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a>
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>, <a href="vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit emotion task</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Also engages: [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition)
* - <span id="variation-hybrid-simon-flanker-task"></span>Hybrid Simon-Flanker Task
  - The lateral stimulus is also surrounded by flankers, so its irrelevant location and the neighbouring items both compete with the response on the same trial.
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring items</a>
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
* - <span id="variation-joint-simon-task"></span>Joint Simon Task
  - Two people sit side by side, each owning one key and one color, so each performs a go/no-go task while the position conflict reappears.
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a>
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-interaction">social interaction</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Also engages: [Self-other distinction](../processes/social_cognition_and_strategic_social_choice.md#hed-self-other-distinction), [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition)
* - <span id="variation-mouse-tracking-simon"></span>Mouse-Tracking Simon
  - The response is a mouse movement to an upper-left or upper-right target and the cursor path is the measure; the trial design is unchanged.
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a>
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>
* - <span id="variation-simon-task-with-accessory-stimuli"></span>Simon Task with Accessory Stimuli
  - An irrelevant tone sounds together with the visual stimulus from the same side, the opposite side or the center, acting as an alerting event (simultaneous, not in advance).
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a>
    - Cue: <a href="vocabulary.html#rule-respond-to-rule-cue-alerting-cue">alerting cue</a>
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>
    - Also engages: [Alerting](../processes/selective_and_sustained_attention.md#hed-alerting), [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception)
* - <span id="variation-simon-task-original-form"></span>Simon Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a>
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
```

## Studies compared with this task

- [Boksem et al. (2006)](../papers/boksem_2006_mental_fatigue_motivation.md), Cued Simon task performed for 2 h 20 min, with a reward instruction for the last 20 min: new variant; 7 differences (draft model)
- [Cavanagh et al. (2014)](../papers/cavanagh_2014_conflict_acts_implicit.md), Cost of conflict task (dataset label SimonConflict): new variant; 7 differences (draft model)
- [Cavanagh et al. (2017)](../papers/cavanagh_2017_cognitive_states_influence.md), Cost of conflict task: new variant; 7 differences (draft model)
- [Dzianok and Kublik (2024)](../papers/dzianok_2024_pearl_neuro_database.md), Multi-source interference task (dataset label msit): new variant; 3 differences (draft model)
- [Singh et al. (2023)](../papers/singh_2023_evoked_midfrontal_activity.md), Simon task (dataset label Simon): base form; 1 difference (draft model)

## Cognitive processes

This task is designed to engage the following processes:

- [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict)
- [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control)
- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring)
- [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection)

## Key references

- Simon, J. R., & Rudell, A. P. (1967). Auditory S-R compatibility: The effect of an irrelevant cue on information processing. *Journal of Applied Psychology*, 51(3), 300-304. ([DOI](https://doi.org/10.1037/h0020586), [PubMed](https://pubmed.ncbi.nlm.nih.gov/6045637/))
- Kornblum, S., Hasbroucq, T., & Osman, A. (1990). Dimensional overlap: Cognitive basis for stimulus-response compatibility - A model and taxonomy. *Psychological Review*, 97(2), 253-270. ([DOI](https://doi.org/10.1037/0033-295x.97.2.253), [PubMed](https://pubmed.ncbi.nlm.nih.gov/2186425/))
- De Jong, R., Liang, C.-C., & Lauber, E. (1994). Conditional and unconditional automaticity: A dual-process model of effects of spatial stimulus-response correspondence. *Journal of Experimental Psychology: Human Perception and Performance*, 20(4), 731-750. ([DOI](https://doi.org/10.1037/0096-1523.20.4.731), [PubMed](https://pubmed.ncbi.nlm.nih.gov/8083631/))

## Further references

- Hommel, B. (2011). The Simon effect as tool and heuristic. *Acta Psychologica*, 136(2), 189-202. ([DOI](https://doi.org/10.1016/j.actpsy.2010.04.011), [PubMed](https://pubmed.ncbi.nlm.nih.gov/20507830/))
- Wiegand, K., & Wascher, E. (2005). Dynamic aspects of stimulus-response correspondence: Evidence for two mechanisms involved in the Simon effect. *Journal of Experimental Psychology: Human Perception and Performance*, 31(3), 453-464. ([DOI](https://doi.org/10.1037/0096-1523.31.3.453), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15982125/))
- Proctor, R. W., Miles, J. D., & Baroni, G. (2011). Reaction time distribution analysis of spatial correspondence effects. *Psychonomic Bulletin & Review*, 18(2), 242-266. ([DOI](https://doi.org/10.3758/s13423-011-0053-5), [PubMed](https://pubmed.ncbi.nlm.nih.gov/21327376/))
- Salzer, Y., de Hollander, G., & Forstmann, B. U. (2017). Sensory neural pathways revisited to unravel the temporal dynamics of the Simon effect: A model-based cognitive neuroscience approach. *Neuroscience & Biobehavioral Reviews*, 77, 48-57. ([DOI](https://doi.org/10.1016/j.neubiorev.2017.02.023), [PubMed](https://pubmed.ncbi.nlm.nih.gov/28238943/))

## External links

- Cognitive Atlas: [Simon task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949dbb)

- CogPO: [Simon Task Paradigm](http://www.wiki.cogpo.org/index.php?title=Simon_Task_Paradigm)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- EEG: Simon Conflict in Parkinson's: [10.82901/nemar.on003509](https://doi.org/10.82901/nemar.on003509)
- EEG: Simon Conflict w/ Reinforcement + Cabergoline Challenge: [10.82901/nemar.on003518](https://doi.org/10.82901/nemar.on003518)
- Simon-conflict Task.: [10.82901/nemar.on004580](https://doi.org/10.82901/nemar.on004580)
- A Polish Electroencephalography, Alzheimer's Risk-genes, Lifestyle and Neuroimaging (PEARL-Neuro) Database: [10.82901/nemar.on004796](https://doi.org/10.82901/nemar.on004796)

