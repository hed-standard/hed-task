# Chen et al. (2023)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude, for Kay Robbins; not reviewed. Every answer may change when the model is checked against the paper.
:::

Chen, J., Wang, X., Huang, C., Hu, X., Shen, X., &amp; Zhang, D. (2023). A large finer-grained affective computing EEG dataset. Scientific Data, 10, 740.

**Paper:** DOI [10.1038/s41597-023-02650-w](https://doi.org/10.1038/s41597-023-02650-w); [full text read](https://doi.org/10.1038/s41597-023-02650-w)

**Datasets:** NEMAR [nm000112](https://nemar.org/dataexplorer/detail?dataset_id=nm000112); Synapse [syn50614194](https://doi.org/10.7303/syn50614194)

**Model file:** `data/paper_models/chen_2023_large_finer_grained.json` (template version 0.3)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published Data Descriptor; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary information: Table S1 (details of each video clip), Tables S2-S3 (electrodes), Table S4 and Figs. S1-S2 (ratings and EEG correlations). Not downloaded.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of NEMAR dataset nm000112 (BIDS conversion of FACED): overview of the experiment, video stimulus information and event markers.

**Tasks modeled:** Emotion elicitation by film clips with ratings, Inter-block arithmetic problems

## Session structure

**recording session.** One EEG session: an explanation of the 12 rating items and one practice trial, then seven blocks of four film clips (three positive, three negative, one neutral), with 20 arithmetic problems between each two blocks.

**Order of the parts:** mixed. Methods, Stimuli and experiment procedure: "Before the experiment, subjects performed one practice trial to become familiar with the procedure." Methods, Stimuli and experiment procedure: "Consequently, there were three positive blocks, three negative blocks, and one neutral block." Methods, Stimuli and experiment procedure: "Between two blocks, subjects completed 20 arithmetic problems to minimize the influence of previous emotional states on the subsequent block" Methods, Stimuli and experiment procedure: "The order of the video clips within each block and the seven blocks was randomized across subjects." Methods, Data acquisition: "The data in both cohorts was collected with the same experimental procedure." The practice comes first and the arithmetic always falls between blocks, while the order of the seven blocks and of the clips within each block is random for each participant, so the order is mixed.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | explanation of the rating items and one practice trial | not modeled here | Before the experiment; the practice trial has the form of a film-clip trial. |
| 2 | film-clip blocks | modeled below: **Emotion elicitation by film clips with ratings** | Seven blocks of four trials, 28 clips; block order and clip order within blocks random. |
| 3 | arithmetic problems | modeled below: **Inter-block arithmetic problems** | 20 problems between each two blocks (six sets inferred). |

## Emotion elicitation by film clips with ratings

The participant looks at a fixation cross for 5 s, then watches a film clip of about a minute, with sound, chosen to bring on one emotion. After the clip they rate how much they felt each of eight emotions, and valence, arousal, liking and familiarity, on a 0 to 7 scale, then rest for at least 30 s.

**In the study:** The only experiment: 28 film clips in seven blocks of four, with arithmetic problems between blocks. Two cohorts of subjects went through the same procedure.

### Relation to the catalog

**New variant of [Affective Picture Viewing Task](../tasks/hedtsk_affective_picture_viewing.md).** The same game as the catalog's affective picture viewing with ratings, but the stimuli are film clips with sound lasting about a minute, each followed by a 12-item rating of felt emotions, and the clips are chosen to bring on nine discrete emotion categories. Closest variant: hedvar_affective_picture_viewing__category_specific_selection, where pictures are chosen per discrete emotion and blocked by emotion; here the blocks group four clips of one valence, mixing emotions within a block. A film-clip emotion-induction variant does not exist in the catalog.

The model differs from the standard form on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | Experience passively | inferred | Methods, Stimuli and experiment procedure: "Each trial began with subjects focusing on a fixation cross for 5 seconds, followed by watching a video clip."<br>Methods, Stimuli and experiment procedure: "After each video clip, subjects were required to report their subjective experiences during the video-watching on 12 items, including anger, fear, disgust, sadness, amusement, inspiration, joy, and tenderness, as well as valence, arousal, liking and familiarity."<br>The participant only watches the clip; no judgment or choice is asked while it runs, and the report comes after it. Nothing is scored against a correct answer. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | attend | inferred | Methods, Stimuli and experiment procedure: "Each trial began with subjects focusing on a fixation cross for 5 seconds, followed by watching a video clip."<br>The paper describes the job as watching the clip and gives no other instruction for the viewing; nothing says the participant was told to change or suppress the emotion. |
| Rule: *Is anything asked afterwards?* | <a href="../tasks/vocabulary.html#rule-experience-passively-report-after-rating">rating</a> (default) | rating | stated | Methods, Stimuli and experiment procedure: "After each video clip, subjects were required to report their subjective experiences during the video-watching on 12 items, including anger, fear, disgust, sadness, amusement, inspiration, joy, and tenderness, as well as valence, arousal, liking and familiarity."<br>Table 1: "Self-reporting ratings (continuous scale of 0–7) 12 items" |
| Motivator: *Why does the player try?* | <a href="../tasks/vocabulary.html#motivator-drive-instructions-only">instructions only</a> | instructions only | assumed | The paper mentions no reward, payment or score; nothing is won or lost. |
| Phases | none | none | inferred | The trials are all of one kind; the practice trial is placed under sessions, not as a phase. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>** | visual (differs) | stated | Methods, Stimuli and experiment procedure: "subjects were seated approximately 60 cm away from a 22-inch LCD monitor (Dell, USA)."<br>Methods, Stimuli and experiment procedure: "The sound of video clips was played through stereo speakers (Dell, USA)." |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-film-clips">film clips</a>** | pictures (differs) | stated | Abstract: "During the experiment, subjects watched 28 emotion-elicitation video clips covering nine emotion categories"<br>Methods, Stimuli and experiment procedure: "On average, these video clips lasted about 66 seconds, with duration ranging from 34 to 129 seconds." |
| Facet: Emotional aspect | **<a href="../tasks/vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>, <a href="../tasks/vocabulary.html#facet-emotional-aspect-emotion-induction">emotion induction</a>, <a href="../tasks/vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit emotion task</a>** | explicit emotion task, emotional stimuli (differs) | inferred | Methods, Stimuli and experiment procedure: "Twenty-eight video clips were used to elicit nine categories of emo"<br>Methods, Stimuli and experiment procedure: "The emotion-evoking video clips were selected from various databases"<br>Methods, Stimuli and experiment procedure: "After each video clip, subjects were required to report their subjective experiences during the video-watching on 12 items, including anger, fear, disgust, sadness, amusement, inspiration, joy, and tenderness, as well as valence, arousal, liking and familiarity."<br>Two of the three values are stated and one is inferred. The paper says outright that the clips were chosen for their emotional content (emotional_stimuli) and used to bring on a target emotion (emotion_induction). The report after each clip is about the emotions the participant felt, so the job is about the emotion (explicit_emotion_task), as in the catalog's picture-viewing task with ratings. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>** | keyboard, computer screen (differs) | stated | Methods, Stimuli and experiment procedure: "subjects were seated approximately 60 cm away from a 22-inch LCD monitor (Dell, USA)."<br>Methods, Stimuli and experiment procedure: "The sound of video clips was played through stereo speakers (Dell, USA)."<br>The device used to give the ratings on the continuous scale is not stated, so no input device is listed. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | stated | Methods, Stimuli and experiment procedure: "To minimize the possible influence of alternating valence, video clips with the same valence (e.g., positive) were presented successively as a block of four trials."<br>Methods, Stimuli and experiment procedure: "Consequently, there were three positive blocks, three negative blocks, and one neutral block."<br>Clips of one valence are run in their own block. Whether trials run at a fixed pace is not clear: the rest is 'at least' 30 s and the rating time is not given, so neither fixed_time_trials nor self_paced_trials is given. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | young adults (not compared) | inferred | Methods, Subjects: "A total of 123 subjects (75 females, mean age = 23.2 years, ranging from 17 to 38 years; all native Chinese) were recruited for the experiment."<br>The facet says who was tested. The sample is 17 to 38 years, mean 23.2, so mostly college-age young adults; the range includes a few participants just below and above the young-adult band of about 18 to 30, but the paper does not say how many, so only young_adults is listed. |

### Settings and material

**Material:** 28 film clips with sound, 34 to 129 s long, taken from published emotional film databases: three each for anger, disgust, fear, sadness, amusement, inspiration, joy and tenderness, and four neutral.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-presentation-duration">presentation duration</a> | 34-129 (mean about 66) | s per clip | stated | Methods, Stimuli and experiment procedure: "On average, these video clips lasted about 66 seconds, with duration ranging from 34 to 129 seconds."<br>Overview of the experiment, Video stimulus information: "Inspiration (Videos 20-22): Durations 76-129 seconds, positive valence" (source: dataset readme)<br>The dataset README gives the range for each emotion category; the longest clips are the inspiration clips. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 28 clips in 7 blocks of 4 (3 clips for each of the 8 emotions, 4 neutral) | trials | stated | Methods, Stimuli and experiment procedure: "Each negative/positive emotion category had three video clips, while the neutral emotion category had four clips."<br>Methods, Stimuli and experiment procedure: "To minimize the possible influence of alternating valence, video clips with the same valence (e.g., positive) were presented successively as a block of four trials."<br>Methods, Stimuli and experiment procedure: "Consequently, there were three positive blocks, three negative blocks, and one neutral block." |
| <a href="../tasks/vocabulary.html#setting-interstimulus-interval">interstimulus interval</a> | between two clips: the 12 ratings (duration not stated), at least 30 s of rest, and a 5 s fixation cross | s | stated | Methods, Stimuli and experiment procedure: "for each item and then had at least 30 seconds of rest before starting the subsequent trial."<br>Methods, Stimuli and experiment procedure: "Each trial began with subjects focusing on a fixation cross for 5 seconds, followed by watching a video clip."<br>The vocabulary has no inter-trial-interval setting, so this is the nearest. The time between two clips is not blank: it holds the ratings, whose duration is not given, the rest, and the fixation cross, which is itself shown on the screen. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the experiment the meaning of the 12 rating items is explained, and the participant does one practice trial. | stated | Methods, Stimuli and experiment procedure: "The meaning of the 12 items was explained to the subjects before the experiment."<br>Methods, Stimuli and experiment procedure: "Before the experiment, subjects performed one practice trial to become familiar with the procedure." |
| 2 | A fixation cross is shown for 5 s. | stated | Methods, Stimuli and experiment procedure: "Each trial began with subjects focusing on a fixation cross for 5 seconds, followed by watching a video clip." |
| 3 | A film clip of 34 to 129 s plays on the monitor, with sound from speakers; the participant watches it. | stated | Methods, Stimuli and experiment procedure: "Each trial began with subjects focusing on a fixation cross for 5 seconds, followed by watching a video clip."<br>Methods, Stimuli and experiment procedure: "The sound of video clips was played through stereo speakers (Dell, USA)."<br>Methods, Stimuli and experiment procedure: "On average, these video clips lasted about 66 seconds, with duration ranging from 34 to 129 seconds." |
| 4 | The participant rates what they felt during the clip on 12 items - anger, fear, disgust, sadness, amusement, inspiration, joy, tenderness, valence, arousal, liking and familiarity - each on a continuous scale from 0 to 7 (valence from very negative to very positive; the others from not at all to very much). | stated | Methods, Stimuli and experiment procedure: "After each video clip, subjects were required to report their subjective experiences during the video-watching on 12 items, including anger, fear, disgust, sadness, amusement, inspiration, joy, and tenderness, as well as valence, arousal, liking and familiarity."<br>Table 1: "Self-reporting ratings (continuous scale of 0–7) 12 items"<br>Methods, Stimuli and experiment procedure: "For the other items, 0 indicated" |
| 5 | The participant rests for at least 30 s before the next trial. | stated | Methods, Stimuli and experiment procedure: "for each item and then had at least 30 seconds of rest before starting the subsequent trial." |
| 6 | Four clips of the same valence make a block (three positive, three negative, one neutral block); the order of the blocks and of the clips within each block is random for each participant, and 20 arithmetic problems come between blocks. | stated | Methods, Stimuli and experiment procedure: "To minimize the possible influence of alternating valence, video clips with the same valence (e.g., positive) were presented successively as a block of four trials."<br>Methods, Stimuli and experiment procedure: "Consequently, there were three positive blocks, three negative blocks, and one neutral block."<br>Methods, Stimuli and experiment procedure: "The order of the video clips within each block and the seven blocks was randomized across subjects."<br>Methods, Stimuli and experiment procedure: "Between two blocks, subjects completed 20 arithmetic problems to minimize the influence of previous emotional states on the subsequent block" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Target emotion of the clip: anger, disgust, fear, sadness, amusement, inspiration, joy, tenderness, neutral | stated | Methods, Stimuli and experiment procedure: "tion (four negative emotions: anger, disgust, fear, and sadness; four positive emotions: amusement, inspiration, joy, and tenderness; and the neutral emotion)."<br>Methods, Stimuli and experiment procedure: "Each negative/positive emotion category had three video clips, while the neutral emotion category had four clips." |
| Valence of the block: positive, negative, neutral | stated | Methods, Stimuli and experiment procedure: "Consequently, there were three positive blocks, three negative blocks, and one neutral block." |

| Measurement | Basis | Evidence |
|---|---|---|
| Ratings on 12 items (eight emotions, valence, arousal, liking, familiarity) for each clip, 0 to 7 | stated | Data Records: "For each subject, the behavioural data includes self-report ratings on 12 items for each video."<br>Technical Validation, Behavioural data validation: "the category of video clips that was expected to elicit one specific emotion indeed yielded the highest self-report ratings for the target emotion" |
| Relative EEG spectral power in five bands over the last 30 s of each clip, correlated with the ratings | stated | Methods, Data pre-processing: "Then, the last 30 seconds of each video clip were selected to capture the maximal emotional responses"<br>Technical Validation, EEG data validation: "correlations between the relative EEG spectral powers and self-reported emotional ratings were computed to identify the neural correlates of emotional experiences." |
| Classification of the emotion category (positive vs negative, and nine classes) from 1-s EEG features, within and across subjects | stated | Technical Validation, Classification analysis: "The classification of emotional states was conducted on a 1-second time scale." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition) | catalog | Linked to the catalog task. The paper's 'emotion recognition' means decoding emotion from EEG by machine, not a process of the participant. |
| [Emotion regulation](../processes/emotion_perception_and_regulation.md#hed-emotion-regulation) | catalog |  |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | catalog |  |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation) | catalog |  |
| [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation) | catalog |  |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder | Methods, Stimuli and experiment procedure: "The sound of video clips was played through stereo speakers (Dell, USA)."<br>The clips have a soundtrack. |

### Participants and recording

**Participants:** n = 123. 123 subjects (75 female), mean age 23.2 years, range 17 to 38, all native Chinese, with no reported neurological or psychiatric disorder; two non-overlapping cohorts (sub000-sub060 and sub061-sub122) run with the same procedure.

**Recorded:** EEG (32 channels, wireless NeuSen.W32, sampled at 250 or 1000 Hz)

### Notes

Not stated in the paper: the wording of the instructions for watching, how the ratings were given (mouse, keyboard or other device), how long the rating took, whether the participant started the next trial after the 30-s minimum rest, and any payment. The list of clips, their sources and durations is in Supplementary Table S1, which was not read; the dataset README gives per-category durations. The relation to the catalog is a judgment: film-clip emotion induction could also be argued as a new task, since the catalog task is defined on still pictures. Dataset files that differ from the paper: (1) README.md line 11 says each clip lasted 'typically 30-60 seconds'; the paper gives 34 to 129 s with a mean of about 66 s (and README.md lines 15-23 list per-category durations up to 129 s). (2) README.md lines 51, 61 and 73 and dataset_description.json line 7 give the authors as Yisi Liu, Olga Sourina and Minh Khoa Nguyen and the citation as Scientific Data 10(1), 809; the paper (same DOI) is by Chen, Wang, Huang, Hu, Shen and Zhang, Scientific Data 10:740. (3) README.md line 78 and .nemar/metadata.json line 6 say the EEG system was Biosemi; the paper says a wireless NeuSen.W32 system by Neuracle. (4) README.md line 77 (and participants.tsv) give a mean age of 22.94; the paper and README.md line 11 say 23.2. (5) README.md line 28 calls trigger 100 'Task/block start' and line 32 lists 201/202 block boundary markers; the paper's Table 2 has 100 as the start of the experiment and no 201 or 202.

## Inter-block arithmetic problems

Between blocks of film clips the participant solves 20 arithmetic problems, one after another; a problem not finished within 4 s is skipped and the next one appears.

**In the study:** Run between each two blocks of film clips, to clear the emotional state of the previous block.

### Relation to the catalog

**Standard form of [Mental Arithmetic Task](../tasks/hedtsk_mental_arithmetic.md).** Separate problems solved with a time limit per problem, which the catalog lists as a manipulation of the standard form. The one computed difference, stimulus_type, comes from the paper not describing the problems, not from a known change. Used here as a filler between emotion blocks, not studied in its own right; the paper reports no analysis of it. Not hedvar_mental_arithmetic__arithmetic_under_stress: no feedback or observer is described.

The model differs from the standard form on 1 answer; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-solve-problem">Solve a puzzle</a> | Solve a puzzle | inferred | Methods, Stimuli and experiment procedure: "Between two blocks, subjects completed 20 arithmetic problems to minimize the influence of previous emotional states on the subsequent block"<br>Methods, Stimuli and experiment procedure: "When answering the arithmetic problems, if subjects did not complete a problem in 4 seconds, it would be skipped, and the next problem would be presented."<br>The participant completes arithmetic problems and accuracy is recorded, so an answer is worked out and checked. What the problems were and how the answer was given are not stated. |
| Motivator: *Why does the player try?* | <a href="../tasks/vocabulary.html#motivator-drive-instructions-only">instructions only</a> | instructions only | assumed | No reward or score is mentioned. |
| Phases | none | none | inferred | Each set of 20 problems is of one kind; no phases are described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | assumed | Methods, Stimuli and experiment procedure: "The experimental procedure was programmed with Psychophysics Toolbox 3.0 extensions"<br>The procedure ran on a monitor under Psychophysics Toolbox, and the problems were presented by the program, so they were probably shown on the screen; the paper does not say. |
| Facet: Stimulus type | **no value fits** | digits (differs) | stated | Methods, Stimuli and experiment procedure: "Between two blocks, subjects completed 20 arithmetic problems to minimize the influence of previous emotional states on the subsequent block"<br>The stimuli are arithmetic problems whose form (operation, size of the numbers) is not described. digits means single digits 0 to 9, which does not say what was presented. See not_in_vocabulary. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a> (nearest value) | self paced trials | inferred | Methods, Stimuli and experiment procedure: "When answering the arithmetic problems, if subjects did not complete a problem in 4 seconds, it would be skipped, and the next problem would be presented."<br>The next problem appears when the current one is completed, or after 4 s at most, so the participant's answers set the pace within a deadline. The participant does not choose when to start a problem, so the trials are response-terminated rather than self-started; self_paced_trials is the nearest value, as in the catalog record of mental arithmetic. See not_in_vocabulary. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | young adults (not compared) | inferred | Methods, Subjects: "A total of 123 subjects (75 females, mean age = 23.2 years, ranging from 17 to 38 years; all native Chinese) were recruited for the experiment."<br>The facet says who was tested. The sample is 17 to 38 years, mean 23.2, so mostly college-age young adults; the range includes a few participants just below and above the young-adult band of about 18 to 30, but the paper does not say how many, so only young_adults is listed. |

### Settings and material

**Material:** Arithmetic problems of a form the paper does not describe, one at a time.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 20 per inter-block interval (6 intervals between 7 blocks, 120 in all) | problems | inferred | Methods, Stimuli and experiment procedure: "Between two blocks, subjects completed 20 arithmetic problems to minimize the influence of previous emotional states on the subsequent block"<br>Methods, Stimuli and experiment procedure: "Consequently, there were three positive blocks, three negative blocks, and one neutral block."<br>20 problems between two blocks is stated; seven blocks give six intervals, so 120 problems in all, if a set was given between every pair of blocks. |
| <a href="../tasks/vocabulary.html#setting-response-deadline">response deadline</a> | 4 | s | stated | Methods, Stimuli and experiment procedure: "When answering the arithmetic problems, if subjects did not complete a problem in 4 seconds, it would be skipped, and the next problem would be presented." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Between two blocks of four film clips, 20 arithmetic problems are given one at a time. | stated | Methods, Stimuli and experiment procedure: "Between two blocks, subjects completed 20 arithmetic problems to minimize the influence of previous emotional states on the subsequent block" |
| 2 | The participant solves each problem; if it is not completed within 4 s it is skipped and the next problem appears. | stated | Methods, Stimuli and experiment procedure: "When answering the arithmetic problems, if subjects did not complete a problem in 4 seconds, it would be skipped, and the next problem would be presented." |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy, averaged over the 20 problems of each inter-block interval | stated | Data Records: "Additionally, task performances, including accuracy and response time, for the arithmetic problem-solving task during each inter-block interval are also provided."<br>Table 4: "Averaged accuracy of the arithmetic task during each inter-block interval" |
| Response time for each problem, in seconds | stated | Data Records: "Additionally, task performances, including accuracy and response time, for the arithmetic problem-solving task during each inter-block interval are also provided."<br>Table 4: "Response times of the 20 arithmetic problems during each inter-block interval" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | catalog |  |
| [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory) | catalog |  |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | catalog |  |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | catalog |  |
| [Strategy use](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-strategy-use) | catalog |  |
| [Mathematical reasoning](../processes/reasoning_and_problem_solving.md#hed-mathematical-reasoning) | coder | Solving arithmetic problems is numerical manipulation. |
| [Emotion regulation](../processes/emotion_perception_and_regulation.md#hed-emotion-regulation) | coder | Methods, Stimuli and experiment procedure: "Between two blocks, subjects completed 20 arithmetic problems to minimize the influence of previous emotional states on the subsequent block"<br>The authors give the arithmetic the role of reducing the previous emotional state, citing a working-memory model of distraction from negative feelings. It is regulation by distraction imposed by the design, not an instruction to regulate. |

### Participants and recording

**Participants:** n = 123. The same 123 subjects as the film-clip task.

**Recorded:** EEG (32 channels, wireless NeuSen.W32, sampled at 250 or 1000 Hz)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet stimulus_type | `arithmetic_problems` | Arithmetic problems, the numbers and operation signs of a problem. Already a candidate value (cand_facet__stimulus_type__arithmetic_problems); digits covers only single digits 0 to 9. | Methods, Stimuli and experiment procedure: "Between two blocks, subjects completed 20 arithmetic problems to minimize the influence of previous emotional states on the subsequent block" |
| facet trial_structure | `response_terminated_trials` | Each trial ends when the participant responds, or at a deadline, and the next trial follows at once; the participant does not choose when to start it. | Methods, Stimuli and experiment procedure: "When answering the arithmetic problems, if subjects did not complete a problem in 4 seconds, it would be skipped, and the next problem would be presented."<br>self_paced_trials is defined as the participant starting each trial when ready, which does not describe a problem that follows the previous answer or a 4-s timeout. |

### Notes

Not stated in the paper: the kind of problems (operation, size of numbers), how they were shown, how the answer was given, whether there was feedback, and whether 'completed' means answered correctly or answered at all. Whether a set of 20 problems came between every pair of blocks (six sets) is inferred from 'between two blocks'. The paper describes the data but reports no results for this task. Dataset files that differ from the paper: (1) README.md line 11 says each clip lasted 'typically 30-60 seconds'; the paper gives 34 to 129 s with a mean of about 66 s (and README.md lines 15-23 list per-category durations up to 129 s). (2) README.md lines 51, 61 and 73 and dataset_description.json line 7 give the authors as Yisi Liu, Olga Sourina and Minh Khoa Nguyen and the citation as Scientific Data 10(1), 809; the paper (same DOI) is by Chen, Wang, Huang, Hu, Shen and Zhang, Scientific Data 10:740. (3) README.md line 78 and .nemar/metadata.json line 6 say the EEG system was Biosemi; the paper says a wireless NeuSen.W32 system by Neuracle. (4) README.md line 77 (and participants.tsv) give a mean age of 22.94; the paper and README.md line 11 say 23.2. (5) README.md line 28 calls trigger 100 'Task/block start' and line 32 lists 201/202 block boundary markers; the paper's Table 2 has 100 as the start of the experiment and no 201 or 202.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Emotion elicitation by film clips with ratings: 2 answers are still `assumed`
- Emotion elicitation by film clips with ratings: 5 differences from the standard form of hedtsk_affective_picture_viewing
- Emotion elicitation by film clips with ratings:   facet stimulus_modality: ['auditory', 'visual'], catalog ['visual']
- Emotion elicitation by film clips with ratings:   facet stimulus_type: ['film_clips'], catalog ['pictures']
- Emotion elicitation by film clips with ratings:   facet emotional_aspect: ['emotion_induction', 'emotional_stimuli', 'explicit_emotion_task'], catalog ['emotional_stimuli', 'explicit_emotion_task']
- Emotion elicitation by film clips with ratings:   facet task_io_device: ['computer_screen', 'loudspeaker'], catalog ['computer_screen', 'keyboard']
- Emotion elicitation by film clips with ratings:   facet trial_structure: ['blocked_trials'], catalog ['fixed_time_trials']
- Inter-block arithmetic problems: 4 answers are still `assumed`
- Inter-block arithmetic problems: 1 answers use the nearest value
- Inter-block arithmetic problems: 1 answers have no value that fits
- Inter-block arithmetic problems: 1 differences from the standard form of hedtsk_mental_arithmetic
- Inter-block arithmetic problems:   facet stimulus_type: [], catalog ['digits']
- Inter-block arithmetic problems: relation is 'standard_form' but the model differs; see the lines above
