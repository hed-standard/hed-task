# Peterson and Ferris (2018)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude, for Kay Robbins; not reviewed. Every answer may change when the model is checked against the paper.
:::

Peterson, S. M., &amp; Ferris, D. P. (2018). Differentiation in theta and beta electrocortical activity between visual and physical perturbations to walking and standing balance. eNeuro, 5(4), e0207-18.2018.

**Paper:** DOI [10.1523/ENEURO.0207-18.2018](https://doi.org/10.1523/ENEURO.0207-18.2018); [full text read](http://dx.doi.org/10.1523/ENEURO.0207-18.2018)

**Datasets:** NEMAR [on003739](https://nemar.org/dataset/on003739); OpenNeuro [ds003739](https://openneuro.org/datasets/ds003739)

**Model file:** `data/paper_models/peterson_2018_differentiation_theta_beta.json` (template version 0.3)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published paper; full text extracted from the PDF. It refers to no supplement for its methods.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of dataset on003739 (OpenNeuro ds003739): the recordings and the four sessions. The dataset has no task events sidecar at its top level.

## Session structure

**testing day.** A 5-minute virtual reality motion-sickness screening, then four 10-minute balance trials on the beam on the same day: standing and walking, each once with visual rotations and once with waist pulls. Half of the subjects, chosen at random, had the visual rotation trials first and half the pull trials first. 3 minutes of tandem walking on the beam with no perturbation and no headset were also recorded, to normalize the EMG; when is not stated.

**Order of the parts:** mixed. Materials and Methods, Subjects: "Before each experiment, we screened subjects for motion sickness in virtual reality." Materials and Methods, Experiment design: "We randomly selected half of the subjects to perform visual rotations first while the other half performed the pull perturbations first." Materials and Methods, Experiment design: "We had subjects exposed to each of these perturbations while standing and while walking (four trials total)." Materials and Methods, Behavioral and physiologic measures: "We used 3 min of 0.22 m/s baseline tandem walking to normalize the EMG activity for each muscle electrode. Baseline walking occurred without perturbations and without the virtual reality headset." README: "Participants performed four 10-minute, same-day sessions where they either stood or walked at 0.22 m/s on a treadmill-mounted balance beam that was 2.5 cm tall and 12.7 cm wide." (source: dataset readme) The screening comes first (fixed). The order of the two perturbation types is counterbalanced across subjects by random assignment. The order of standing and walking within a perturbation type, and the place of the baseline walk, are not stated. Hence mixed.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | virtual reality motion-sickness screening: 5 minutes standing in place while moving (walking, jumping) through a virtual environment by body gestures tracked by a Kinect, with real and virtual movement deliberately mismatched | not modeled here | First. A screening, not a modeled task; two potential subjects were excluded by it. No catalog task applies. |
| 2 | perturbed beam walking and tandem stance | modeled below: **Perturbed beam walking and tandem stance** | Four 10-minute trials (stand pull, walk pull, stand rotate, walk rotate); the two rotate trials first for a random half of the subjects, the two pull trials first for the other half. Order of standing and walking not stated. |
| 3 | baseline tandem walking on the beam at 0.22 m/s, no perturbations, no headset | not modeled here | 3 minutes; used only to normalize the leg EMG. Where it falls in the session is not stated. |

## Perturbed beam walking and tandem stance

The participant stands heel-to-toe, or walks heel-to-toe on a treadmill at a slow speed, on a narrow beam, arms crossed, looking straight ahead, and keeps balance by moving the hips side to side. In two trials a headset shows a live camera view of the room that every few seconds is tilted 20 degrees for half a second; in the other two a cable on the harness pulls the participant to the left or right for one second.

**In the study:** The only experiment: a 2 x 2 within-subject design, physical task (standing, walking) by perturbation type (visual rotation, waist pull), one 10-minute trial per cell.

### Relation to the catalog

**New task.** The catalog has no balance or posture task. The Make a movement tasks (hedtsk_finger_tapping, hedtsk_mirror_tracing, hedtsk_motor_sequence_learning) are hand movements to a pattern or a target; none is whole-body balance against perturbations. Proposed new task: perturbed balance (beam walking or standing with physical or sensory perturbations).

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-keep-control">Keep control</a> | inferred | Materials and Methods, Experiment design: "We instructed subjects to move only their hips side-to-side to balance when on the balance beam, avoiding rotations across the longitudinal axis of their body."<br>Abstract: "We studied the responses of 30 healthy young adults to sensorimotor perturbations that challenged their balance."<br>Discussion, Body sway and muscle response: "The visual perturbation does not physically alter each subject’s movement, instead relying on the disruption of visual input to require a balance response."<br>The participant keeps the body upright on a narrow beam, standing or walking, for ten minutes at a time while pulls at the waist or rotations of the view come at times they cannot predict. There are no trials apart from the perturbations and no set movement to carry out; what the body must do comes from how balance stands at that moment. That is Keep control, not Make a movement. |
| Rule: *What does the player keep under control?* | <a href="../tasks/vocabulary.html#rule-keep-control-controlled-thing-own-body">own body</a> | inferred | Materials and Methods, Experiment design: "We instructed subjects to move only their hips side-to-side to balance when on the balance beam, avoiding rotations across the longitudinal axis of their body."<br>What is controlled is the participant's own balance on the beam. |
| Rule: *What makes keeping control hard?* | <a href="../tasks/vocabulary.html#rule-keep-control-challenge-disturbances">disturbances</a> | inferred | Materials and Methods, Experiment design: "which pulled on a steel cable connected to the subject"<br>Materials and Methods, Experiment design: "Subjects saw the view of a webcam mounted to the headset. This view was digitally rotated 20° clockwise or counterclockwise for 0.5 s."<br>Discussion, Body sway and muscle response: "The visual perturbation does not physically alter each subject’s movement, instead relying on the disruption of visual input to require a balance response."<br>Balance is disturbed by a pull at the waist or by a rotation of the view, and the participant corrects. |
| Motivator: *Why does the player try?* | <a href="../tasks/vocabulary.html#motivator-drive-instructions-only">instructions only</a> | assumed | No payment, reward or score is mentioned. Staying on the beam is its own goal; nothing is won or lost. |
| Phases | none | inferred | Each 10-minute trial is one unbroken condition; nothing is learned and then tested. The paper checks for adaptation within a trial but does not set up phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-vestibular">vestibular</a> (nearest value) | inferred | Materials and Methods, Experiment design: "Subjects saw the view of a webcam mounted to the headset. This view was digitally rotated 20° clockwise or counterclockwise for 0.5 s."<br>Materials and Methods, Experiment design: "For the pull perturbation, subjects were physically pulled by one of two electromechanical motors (Chiaphua Industries Motor) placed on either side of the treadmill."<br>The rotation is visual. The pull moves the whole body sideways, which is felt as body motion (vestibular) and also through the harness on the waist and through muscles and joints. Vestibular is the nearest value for a whole-body push; no value names the proprioceptive and mechanical part. See not_in_vocabulary. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-scenes">scenes</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-pressure">pressure</a> (nearest value) | inferred | Materials and Methods, Experiment design: "Subjects saw the view of a webcam mounted to the headset. This view was digitally rotated 20° clockwise or counterclockwise for 0.5 s."<br>Materials and Methods, Experiment design: "which pulled on a steel cable connected to the subject"<br>The visual stimulus is a live video view of the participant's own surroundings, rotated: scenes is the nearest value, but it is not a picture of a place shown to the participant, it is their own view of the room. The pull is a force on the harness at the waist that moves the body: pressure (touch or pressure on the skin) is the nearest value, but the stimulus is the displacement of the body, not the touch. See not_in_vocabulary. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-head-mounted-display">head mounted display</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-motion-capture">motion capture</a> (nearest value) | stated | Materials and Methods, Experiment design: "The visual field rotation was presented with an Oculus Rift virtual reality headset."<br>Materials and Methods, Experiment design: "We also recorded motion capture from 16 reflective markers on the feet, sacrum, neck, and head (Vicon)."<br>Materials and Methods, Experiment design: "Subjects either walked at 0.22 m/s or stood on a balance beam that was 2.5 cm in height by 12.7 cm in width mounted to a treadmill."<br>The headset delivers the visual rotations and the motion capture records the movement that is measured. The equipment that defines the task - a treadmill with a balance beam on it, a safety harness, and motors that pull the harness - has no value. See not_in_vocabulary. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | inferred | Materials and Methods, Experiment design: "Both perturbation types were presented using predefined pseudorandom sequences. Subjects were exposed to each perturbation for 10 min conditions of 150 perturbations each (75 per side)."<br>Fig. 1 caption: "Subjects were exposed to pull and visual rotation perturbations during separate 10 min trials of standing and walking, leading to four total trials per subject."<br>Each combination of physical task and perturbation type has its own 10-minute block, as the paper states. That standing or walking runs without a break for those 10 minutes, with perturbations dropped into it and no trials the participant starts or ends, is not said in so many words; it follows from the description of 10-minute conditions of 150 perturbations each. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Materials and Methods, Subjects: "We tested 30 healthy, young adults"<br>Mean age 22.5 years with SD 4.8; the range is not given. |

### Settings and material

**Material:** A treadmill-mounted balance beam 12.7 cm wide (room for a single foot); a headset showing a live webcam view of the room that is briefly rotated; motors on either side of the treadmill that pull a cable attached to the safety harness.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-presentation-duration">presentation duration</a> | 0.5 (visual rotation); 1 (pull: the motor rotates back after 1 s) | s | stated | Materials and Methods, Experiment design: "This view was digitally rotated 20° clockwise or counterclockwise for 0.5 s."<br>Materials and Methods, Experiment design: "The motor rotated back 1 s after the initial rotation." |
| <a href="../tasks/vocabulary.html#setting-viewpoint-angle">viewpoint angle</a> | 20, clockwise or counterclockwise | degrees of visual field rotation | stated | Materials and Methods, Experiment design: "This view was digitally rotated 20° clockwise or counterclockwise for 0.5 s." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | one magnitude per perturbation type: 20 degree rotation; pull from a 90 degree motor rotation, measured at about 14-17 N mean peak force | - | stated | Materials and Methods, Experiment design: "one motor rotated an attached bar 90° away from the subject"<br>Materials and Methods, Behavioral and physiologic measures: "We converted peak detrended load cell voltages to pull forces (in newtons) based on prior calibration of the load cells with known weights."<br>Discussion, Perturbation magnitude: "A limitation of the study is the use of only one perturbation magnitude for the visual rotation and physical pull perturbations."<br>The pull force was set by the motor rotation and measured afterwards (left 16.73 and 15.76 N, right 15.38 and 14.00 N, standing and walking); it was not set as a force. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 150 perturbations per 10-minute trial (75 to each side); four trials | perturbations | stated | Materials and Methods, Experiment design: "Subjects were exposed to each perturbation for 10 min conditions of 150 perturbations each (75 per side)." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 10 | min | stated | Materials and Methods, Experiment design: "Subjects were exposed to each perturbation for 10 min conditions of 150 perturbations each (75 per side)." |
| `walking_speed` | 0.22 | m/s | stated | Materials and Methods, Experiment design: "Subjects walked at a speed of 0.22 m/s to enable subjects to maintain balance consistently on the balance beam." |
| `support_surface_size` | 12.7 wide, 2.5 high | cm | stated | Materials and Methods, Experiment design: "Subjects either walked at 0.22 m/s or stood on a balance beam that was 2.5 cm in height by 12.7 cm in width mounted to a treadmill." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant puts on a body-support safety harness whose straps leave side-to-side movement free, and, for the visual rotation trials, a virtual reality headset showing the view of a webcam mounted on it. | stated | Materials and Methods, Experiment design: "Subjects wore a body-support harness for safety, with extended support straps to allow for unrestricted mediolateral movement."<br>Materials and Methods, Experiment design: "The visual field rotation was presented with an Oculus Rift virtual reality headset. Subjects saw the view of a webcam mounted to the headset." |
| 2 | The participant stands on the beam in tandem stance, right foot in front of the left, or walks heel-to-toe along it on the treadmill at 0.22 m/s with arms crossed. | stated | Materials and Methods, Experiment design: "Subjects were asked to stand in tandem stance, with their right foot in front of the left."<br>Materials and Methods, Experiment design: "Subjects also crossed their arms and walked heelto-toe during the walking conditions."<br>The paper does not say explicitly whether the arms were crossed while standing; it states it for walking. |
| 3 | The participant looks straight ahead, not at the feet, and keeps balance by moving only the hips side to side. | stated | Materials and Methods, Experiment design: "We gave subjects specific instructions to look straight ahead and to avoid looking at their feet."<br>Materials and Methods, Experiment design: "We instructed subjects to move only their hips side-to-side to balance when on the balance beam, avoiding rotations across the longitudinal axis of their body." |
| 4 | Over 10 minutes, 150 perturbations of one type come at times set by a predefined pseudorandom sequence, 75 to each side: either the headset view tilts 20 degrees clockwise or counterclockwise for 0.5 s, or a motor pulls the harness to the left or right for 1 s. | stated | Materials and Methods, Experiment design: "Both perturbation types were presented using predefined pseudorandom sequences. Subjects were exposed to each perturbation for 10 min conditions of 150 perturbations each (75 per side)."<br>Materials and Methods, Experiment design: "This view was digitally rotated 20° clockwise or counterclockwise for 0.5 s."<br>Materials and Methods, Experiment design: "The motor rotated back 1 s after the initial rotation."<br>The interval between perturbations is not given; 150 in 10 minutes is one every 4 s on average. |
| 5 | This is done four times: standing and walking, each with visual rotations and with pulls. | stated | Materials and Methods, Experiment design: "We had subjects exposed to each of these perturbations while standing and while walking (four trials total)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Physical task: standing (tandem stance), walking (tandem gait at 0.22 m/s) | stated | Materials and Methods, Behavioral and physiologic measures: "We ran a 2 ϫ 2 repeated-measures ANOVA to test for the main effects of perturbation type (pull vs rotate) and physical task (standing vs walking)." |
| Perturbation type: visual field rotation, mediolateral waist pull | stated | Materials and Methods, Experiment design: "We used two types of perturbations during testing: a visual field rotation and a mediolateral pull to one side" |
| Perturbation direction: left, right (pull); clockwise, counterclockwise (rotation) | stated | Materials and Methods, Experiment design: "Subjects were exposed to each perturbation for 10 min conditions of 150 perturbations each (75 per side)."<br>Materials and Methods, Behavioral and physiologic measures: "Peak load cell voltages were used to determine whether pull forces differed due to the physical task (standing vs walking) or pull direction (left vs right)."<br>Direction is analysed only for the pull force and the leg EMG; the EEG pools both directions. |

| Measurement | Basis | Evidence |
|---|---|---|
| Body and head sway: mediolateral SD of the sacrum and head markers over each trial | stated | Materials and Methods, Behavioral and physiologic measures: "We estimated body and head sway during each trial with mediolateral SD of the sacrum and head markers." |
| Perturbation-evoked mediolateral displacement of the head and sacrum | stated | Materials and Methods, Behavioral and physiologic measures: "We also analyzed the perturbationevoked head and sacrum mediolateral displacement." |
| Peak pull force from load cells in the cable | stated | Materials and Methods, Behavioral and physiologic measures: "Peak load cell voltages were used to determine whether pull forces differed due to the physical task (standing vs walking) or pull direction (left vs right)." |
| Perturbation-evoked EMG of four lower leg muscles on each side, normalized to baseline tandem walking | stated | Materials and Methods, Behavioral and physiologic measures: "We also analyzed perturbation-evoked EMG activity in the lower leg." |
| Adaptation: pull force, peak EMG and marker sway in the first versus the last minute of each trial | stated | Materials and Methods, Behavioral and physiologic measures: "To test for the presence of adaptation effects during each trial, we calculated the pull force, peak EMG amplitude, and mediolateral marker position for the head and sacrum during the first and last minute of each trial." |
| EEG power spectra of clustered independent components per trial (theta, alpha, beta, gamma bands) | stated | Materials and Methods, EEG data processing: "To analyze electrocortical activity during each trial, we calculated average EEG log power spectra." |
| Perturbation-evoked event-related spectral perturbations (ERSPs) of the clusters, and the onset latency of theta synchronization and alpha-beta desynchronization | stated | Materials and Methods, EEG data processing: "known as event-related spectral perturbations (ERSPs)."<br>Materials and Methods, EEG data processing: "we were able to quantify the onset of each perturbation-evoked synchronization and desynchronization." |
| Neck muscle EMG power spectra and ERSPs from two external electrodes | stated | Materials and Methods, EEG data processing: "We also assessed neck muscle EMG recorded from two EEG external electrodes placed on the back of the neck" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Proprioception](../processes/motor_preparation_timing_and_execution.md#hed-proprioception) | authors | Discussion, Perturbation-evoked EEG: "During the visual rotations, beta desynchronization may indicate a change in the status quo due to conflict between visual and vestibular inputs and conflict between visual and proprioceptive inputs."<br>The authors frame the visual rotation as a conflict between vision and the vestibular and proprioceptive senses. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | authors | Introduction: "Understanding visual processing during balance control is important because over-reliance on vision is a cause of increased falls in older adults" |
| [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning) | authors | Introduction: "likely indicating planning of a motor response"<br>Offered by the authors for the central sensorimotor response to the pulls. |
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | coder | Abstract: "electrocortical pattern when humans respond to sensorimotor conflict, but with substantive differences in the brain areas involved for visual versus physical perturbations."<br>Discussion, Perturbation-evoked EEG: "suggest a common electrocortical signature due to sensorimotor conflict"<br>The authors speak of a common electrocortical response to sensorimotor conflict and compare it with visual conflict tasks and the anterior cingulate. That is conflict between senses or between expected and actual body state, not the response conflict the process usually names; linked by the coder with that caveat. |
| [Error detection](../processes/inhibitory_control_and_conflict_monitoring.md#hed-error-detection) | coder | Introduction: "indicating cortical detection of perturbed balance and decreased motor inhibition, respectively."<br>The hypothesized theta increase is read by the authors as the cortex detecting perturbed balance; linking this to error detection is the coder's inference. |

### Participants and recording

**Participants:** n = 30. 30 healthy young adults (15 female, 15 male), mean age 22.5 years (SD 4.8), all right-hand and right-foot dominant, with normal or corrected vision; screened for neurological, orthopedic and cardiac conditions and for motion sickness in virtual reality (two others excluded).

**Recorded:** EEG (136-channel BioSemi system, two channels used for neck EMG; the dataset gives 128 EEG channels), EMG (four lower leg muscles per leg), Motion capture (16 markers on feet, sacrum, neck and head), Load cells on the pull cables

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet stimulus_modality | `proprioceptive` | A force that moves the participant's body, felt through muscles and joints as well as through the vestibular sense and the skin under the harness. Vestibular is the nearest value. | Materials and Methods, Experiment design: "For the pull perturbation, subjects were physically pulled by one of two electromechanical motors (Chiaphua Industries Motor) placed on either side of the treadmill." |
| facet stimulus_type | `body_perturbation` | A mechanical push or pull that displaces the participant's body (here a cable pull at the waist). Pressure (touch on the skin) is the nearest value. | Materials and Methods, Experiment design: "which pulled on a steel cable connected to the subject" |
| facet stimulus_type | `altered_live_view` | The participant's own live view of the surroundings, through a camera and headset, altered for a moment (here rotated 20 degrees). Scenes is the nearest value. | Materials and Methods, Experiment design: "Subjects saw the view of a webcam mounted to the headset. This view was digitally rotated 20° clockwise or counterclockwise for 0.5 s." |
| facet task_io_device | `treadmill` | A treadmill on which the participant walks (here with a balance beam mounted on it). | Materials and Methods, Experiment design: "Subjects either walked at 0.22 m/s or stood on a balance beam that was 2.5 cm in height by 12.7 cm in width mounted to a treadmill." |
| facet task_io_device | `perturbation_device` | A device that pushes or pulls the participant's body, such as motors pulling a cable attached to a harness, or a moving platform. | Materials and Methods, Experiment design: "For the pull perturbation, subjects were physically pulled by one of two electromechanical motors (Chiaphua Industries Motor) placed on either side of the treadmill." |
| setting walking_speed | `walking_speed` | The speed at which the participant walks, here set by the treadmill. | Materials and Methods, Experiment design: "Subjects walked at a speed of 0.22 m/s to enable subjects to maintain balance consistently on the balance beam." |
| setting support_surface_size | `support_surface_size` | The size of the surface the participant stands or walks on, which sets the difficulty of balance (here a beam 12.7 cm wide). | Materials and Methods, Experiment design: "The beam was designed to be wide enough for a single foot to enforce tandem gait and tandem stance." |

### Notes

No stimulus modality, stimulus type or device names a force that moves the body, a treadmill, or a harness pull. Modeled as one task entry, with standing and walking as levels of a manipulation, because the paper treats the four trials as one 2 x 2 design with the same instructions; they could be split into two entries if standing and walking are to be compared as separate tasks. Not stated in the paper: the interval between perturbations (on average one every 4 s), whether the timing was predictable, whether arms were crossed while standing, the order of standing and walking, when the baseline walk was recorded, rest between trials, practice, the instruction wording beyond posture and gaze, what happened on a step off the beam, and payment. Whether the headset was worn during the pull trials is not stated directly; the Discussion contrasts the headset with unaltered viewing during the pulls, which suggests it was not. The dataset README agrees with the paper on the task and adds only the channel counts. Re-coded on 2026-12-04 when the game type Keep control was added: the game type was produce_movement as the nearest value, and its rule answers and the gap rows for the game type and for those rules were removed.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Perturbed beam walking and tandem stance: 2 answers are still `assumed`
- Perturbed beam walking and tandem stance: 3 answers use the nearest value
