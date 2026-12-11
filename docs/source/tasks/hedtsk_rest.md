(hedtsk_rest)=
# Rest Task

**HED task ID:** `hedtsk_rest`

**Family:** [Spontaneous thought tasks](families/spontaneous_thought.md)

**Also known as:** Resting State, Resting-State Recording, Rest Block, Baseline Rest

Participant stays awake, still and unoccupied for a block of several minutes while spontaneous activity is recorded; the block is a baseline for task blocks or a resting-state recording in its own right.

## Description

The participant is asked to remain awake and relaxed, to keep still, and to do nothing in particular while the recording runs, typically for three to ten minutes. No stimulus is presented for processing and no response is required. Rest blocks appear at the start or end of a session as a baseline, between task blocks as a recovery period, or as the whole recording in resting-state studies of spontaneous brain activity and functional connectivity. Eye state is the standard manipulation: eyes closed removes visual input and raises occipital alpha; eyes open is often paired with a fixation cross to limit eye movement. When a cross is merely provided and the instruction is to rest, the block is a Rest Task; when the instruction is to hold gaze on the target and gaze is monitored or required, it is a Fixate Task. With no task to direct it, thought wanders: participants report thinking about themselves, their own past and their plans, and recent experience is replayed in a way that supports later memory. What the participant was thinking can be sampled afterwards by asking.

## Game model

The standard form of the task, the one the inclusion test defines, as a game, in the terms
of the [game vocabulary](vocabulary.md). [The task model](../task_model.md) explains the
parts. A variant states only what it changes.

- **Game type:** <a href="vocabulary.html#game-hold-state">Hold a state</a> (`hold_state`)
- **Game rules:** none are defined for this game type
- **Game motivators:**
  - *Is there an incentive or motivating factor beyond being asked?* <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- **Game phases:** none beyond the game's own structure
- **Game facets:**
  - Trial structure: <a href="vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a>
  - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- **Settings:** <a href="vocabulary.html#setting-block-duration">block duration</a>

## Inclusion test

An experiment is an instance of this task when its procedure matches, it manipulates at
least one of the listed variables, and it records at least one of the listed measures.

```{list-table}
:widths: 15 85
:header-rows: 0

* - **Procedure**
  - Participant remains awake, still and relaxed with no stimulus to process and no response to make, for a block typically lasting 3 to 10 minutes.
* - **Manipulations**
  - - Eye state (open or closed)
    - Block duration
    - Position relative to task blocks (before, between, after)
    - Instruction to let the mind wander versus to stay alert
* - **Measurements**
  - - Spontaneous EEG or MEG spectra and microstates
    - Resting-state fMRI connectivity
    - Heart rate and respiration
    - Self-reported drowsiness or thought content after the block
```

## Studies compared with this task

- [Accou et al. (2024)](../papers/accou_2024_sparrkulee_speech_evoked.md), Resting state at the start and end of the EEG part (dataset label restingState): standard form; 0 differences (draft model)
- [Alonso-Valerdi et al. (2025)](../papers/alonso_valerdi_2025_eeg_data_museum.md), Baseline recording: standard form; 0 differences (draft model)
- [Amodio et al. (2008)](../papers/amodio_2008_neurocognitive_components_behavioral.md), Baseline EEG assessment (resting EEG, eyes open and closed): new variant; 4 differences (draft model)
- [Babayan (2019)](../papers/babayan_2019_mind_brain_body.md), Resting-state EEG with alternating eyes-closed and eyes-open blocks (dataset label resting): new variant; 1 difference (draft model)
- [Braboszcz et al. (2017)](../papers/braboszcz_2017_increased_gamma_brainwave.md), Instructed mind wandering block (IMW): new variant; 0 differences (draft model)
- [Cavanagh et al. (2019)](../papers/cavanagh_2019_erps_predict_symptomatic.md), Rest recording (dataset label ThreeStimAuditoryOddball): unclear, compared with the standard form; 0 differences (draft model)
- [Cavanagh et al. (2019)](../papers/cavanagh_2019_multiple_dissociations_comorbid.md), Rest with eyes open and closed in one-minute spans (dataset label Rest): standard form; 0 differences (draft model)
- [Chen et al. (2022)](../papers/chen_2022_resource_assessing_dynamic.md), Resting state with a timed fixation cross (dataset label resting): new variant; 4 differences (draft model)
- [Chenot et al. (2024)](../papers/chenot_2024_investigating_relationship_resting.md), Resting-state EEG alternating eyes open and eyes closed (dataset label restingstate): new variant; 3 differences (draft model)
- [Chowdhury et al. (2025)](../papers/chowdhury_2025_predicting_individual_pain.md), Five-minute eyes-closed resting-state EEG on days 0, 2 and 5 of NGF-induced jaw pain: standard form; 0 differences (draft model)
- [Dreyer et al. (2023)](../papers/dreyer_2023_large_eeg_database.md), Eyes-open and eyes-closed resting baselines: standard form; 2 differences (draft model)
- [Dzianok and Kublik (2024)](../papers/dzianok_2024_pearl_neuro_database.md), Resting state, eyes open then closed (EEG) and eyes closed (fMRI) (dataset label rest): standard form; 0 differences (draft model)
- [Getzmann et al. (2024)](../papers/getzmann_2024_resting_state_eeg.md), Resting-state EEG with eyes closed and eyes open, before and after the cognitive test battery (dataset labels EyesClosed, EyesOpen): standard form; 0 differences (draft model)
- [Gifford et al. (2022)](../papers/gifford_2022_large_rich_eeg.md), Resting state with central fixation (dataset label rest): standard form; 3 differences (draft model)
- [Hatlestad-Hall et al. (2022)](../papers/hatlestad_hall_2022_bids_structured_resting.md), Resting-state EEG with eyes closed, four minutes near the end of the SRM session (dataset files task-resteyesc in the paper): standard form; 0 differences (draft model)
- [Huang et al. (2022)](../papers/huang_2022_m3cv_multi_subject.md), Resting state, eyes closed (dataset label restEC): standard form; 0 differences (draft model)
- [Huang et al. (2022)](../papers/huang_2022_m3cv_multi_subject.md), Resting state, eyes open (dataset label restEO): standard form; 0 differences (draft model)
- [Jamshidi et al. (2025)](../papers/jamshidi_2025_linear_predictive_coding.md), Resting-state EEG, eyes open, of patients with Parkinson's disease (dataset label rest): standard form; 0 differences (draft model)
- [Khan et al. (2022)](../papers/khan_2022_nmt_scalp_eeg.md), Routine clinical EEG, awake: unclear, compared with the standard form; 0 differences (draft model)
- [Langer et al. (2017)](../papers/langer_2017_hbn_eeg.md), Resting-state (dataset label RestingState): new variant; 4 differences (draft model)
- [Miltiadous et al. (2023)](../papers/miltiadous_2023_dataset_scalp_eeg.md), Resting-state EEG with eyes closed, routine clinical EEG (dataset files task-eyesclosed in the paper): standard form; 0 differences (draft model)
- [Nugent et al. (2022)](../papers/nugent_2022_nimh_intramural_healthy.md), Eyes-closed resting state (MEG): standard form; 0 differences (draft model)
- [Pavlov et al. (2022)](../papers/pavlov_2022_pupillometry_electroencephalography_digit.md), Resting state, eyes closed: standard form; 0 differences (draft model)
- [Phalen et al. (2020)](../papers/phalen_2020_non_negative_matrix.md), Eyes-open resting recording: standard form; 0 differences (draft model)
- [Redwan et al. (2024)](../papers/redwan_2024_power_spectral_density.md), Resting-state EEG recording: standard form; 0 differences (draft model)
- [Reinke et al. (2026)](../papers/reinke_2025_hemispheric_asymmetries_eeg.md), Resting state (dataset label rest): new variant; 4 differences (draft model)
- [Schalk et al. (2004)](../papers/schalk_2004_bci2000_general_purpose.md), Baseline runs, eyes open and eyes closed (dataset label motion): standard form; 0 differences (draft model)
- [Shirazi et al. (2024)](../papers/shirazi_2024_hbn_eeg_fair.md), Resting State (dataset label RestingState): new variant; 4 differences (draft model)
- [Singh et al. (2023)](../papers/singh_2023_evoked_midfrontal_activity.md), Eyes-open rest (dataset label Rest): standard form; 0 differences (draft model)
- [Vered et al. (2026)](../papers/vered_2026_electroencephalographybased_clustering_reveals.md), Seated resting state with eyes open (dataset label rest): standard form; 0 differences (draft model)
- [Vianney et al. (2025)](../papers/vianney_2025_eeg_data_quality.md), Resting state with eyes closed and eyes open (dataset labels ec, eo): standard form; 1 difference (draft model)
- [Yücel et al. (2025)](../papers/yucel_2025_quantifying_impact_hair.md), Resting state, runs 1 and 2 (dataset labels 001RestingLH, 002RestingRH, 003RestingLH, 004RestingRH): standard form; 0 differences (draft model)
- [Zyma et al. (2019)](../papers/zyma_2019_electroencephalograms_mental_arithmetic.md), Rest with eyes closed (dataset label rest): standard form; 0 differences (draft model)

## Cognitive processes

This task is designed to engage the following processes:

- [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering)
- [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing)
- [Autobiographical memory](../processes/long_term_memory.md#hed-autobiographical-memory)
- [Consolidation](../processes/long_term_memory.md#hed-consolidation)

## Key references

- Biswal, B., Yetkin, F. Z., Haughton, V. M., & Hyde, J. S. (1995). Functional connectivity in the motor cortex of resting human brain using echo-planar MRI. *Magnetic Resonance in Medicine*, 34(4), 537-541. ([DOI](https://doi.org/10.1002/mrm.1910340409))
- Raichle, M. E., MacLeod, A. M., Snyder, A. Z., Powers, W. J., Gusnard, D. A., & Shulman, G. L. (2001). A default mode of brain function. *Proceedings of the National Academy of Sciences*, 98(2), 676-682. ([DOI](https://doi.org/10.1073/pnas.98.2.676))

## Further references

- Barry, R. J., Clarke, A. R., Johnstone, S. J., Magee, C. A., & Rushby, J. A. (2007). EEG differences between eyes-closed and eyes-open resting conditions. *Clinical Neurophysiology*, 118(12), 2765-2773. ([DOI](https://doi.org/10.1016/j.clinph.2007.07.028))
- Gusnard, D. A., Akbudak, E., Shulman, G. L., & Raichle, M. E. (2001). Medial prefrontal cortex and self-referential mental activity: Relation to a default mode of brain function. *Proceedings of the National Academy of Sciences*, 98(7), 4259-4264. ([DOI](https://doi.org/10.1073/pnas.071043098), [PubMed](https://pubmed.ncbi.nlm.nih.gov/11259662/))
- Mason, M. F., Norton, M. I., Van Horn, J. D., Wegner, D. M., Grafton, S. T., & Macrae, C. N. (2007). Wandering minds: The default network and stimulus-independent thought. *Science*, 315(5810), 393-395. ([DOI](https://doi.org/10.1126/science.1131295), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17234951/))
- Andrews-Hanna, J. R., Reidler, J. S., Huang, C., & Buckner, R. L. (2010). Evidence for the default network's role in spontaneous cognition. *Journal of Neurophysiology*, 104(1), 322-335. ([DOI](https://doi.org/10.1152/jn.00830.2009), [PubMed](https://pubmed.ncbi.nlm.nih.gov/20463201/))
- Tambini, A., Ketz, N., & Davachi, L. (2010). Enhanced brain correlations during rest are related to memory for recent experiences. *Neuron*, 65(2), 280-290. ([DOI](https://doi.org/10.1016/j.neuron.2010.01.001), [PubMed](https://pubmed.ncbi.nlm.nih.gov/20152133/))

## External links

- Cognitive Atlas: [rest eyes open](https://www.cognitiveatlas.org/task/id/trm_4c8a834779883) (close match)

- CogPO: [Rest Paradigm](http://www.wiki.cogpo.org/index.php?title=Rest_Paradigm)

