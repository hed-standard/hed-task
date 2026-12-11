(hedtsk_mental_arithmetic)=
# Mental Arithmetic Task

**HED task ID:** `hedtsk_mental_arithmetic`

**Family:** [Rule use, planning and reasoning tasks](families/executive_and_reasoning.md) (also [Short-term and working memory tasks](families/working_memory_span.md))

**Also known as:** Mental Calculation Task, Arithmetic Task, Mental Arithmetic, Serial Subtraction, Serial Sevens

Participant works out the answer to an arithmetic problem in the head, without paper or a calculator, and gives the result; speed and accuracy are measured as the size and kind of the problem change.

## Description

A problem of addition, subtraction, multiplication or division is shown or spoken, and the participant works out the answer mentally and says, types or selects it. Difficulty is set by the size of the numbers, by the operation, and by whether a digit must be carried or borrowed. Small problems such as single-digit sums are mostly recalled from memory; larger ones have to be calculated in steps while intermediate results are held in mind, so response time rises with problem size. The task is used to study number processing and calculation in their own right, and also as a way to load working memory or to put a participant under stress. In the load and stress uses the usual form is serial subtraction: the participant counts down from a starting number in steps of a fixed amount for a block of time. When each response in a list is to be judged against the item before it rather than worked out, the task is not this one.

## Game model

The base form of the task, the one the inclusion test defines, as a game, in the terms
of the [game vocabulary](vocabulary.md). [The task model](../task_model.md) explains the
parts. A variant states only what it changes.

- **Game type:** <a href="vocabulary.html#game-solve-problem">Solve a puzzle</a> (`solve_problem`)
- **Game rules:** none are defined for this game type
- **Game motivators:**
  - *Is there an incentive or motivating factor beyond being asked?* <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- **Game phases:** none beyond the game's own structure
- **Game facets:**
  - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
  - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-math-expressions">math expressions</a>
  - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
  - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- **Settings:** <a href="vocabulary.html#setting-number-of-trials">number of trials</a>
- **Material:** Arithmetic problems made of numbers and an operation sign, one problem at a time.

## Inclusion test

An experiment is an instance of this task when its procedure matches, it manipulates at
least one of the listed variables, and it records at least one of the listed measures.

```{list-table}
:widths: 15 85
:header-rows: 0

* - **Procedure**
  - 1. An arithmetic problem is shown or spoken.
    2. The participant works out the answer in the head, with no paper, fingers or calculator, and gives the result.
* - **Manipulations**
  - - Problem size (number of digits)
    - Operation (addition, subtraction, multiplication, division)
    - Carrying or borrowing required or not
    - Answer produced versus a shown answer verified
    - Time limit per problem
* - **Measurements**
  - - Response time per problem
    - Accuracy
    - Number of problems or steps completed in a fixed time
    - Reported strategy (recalled or calculated)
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
* - Serial Subtraction

    `hedvar_mental_arithmetic__serial_subtraction`
  - stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>; stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>; trial structure: <a href="vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a>; task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
  - -
  - Instead of separate problems, the participant is given a starting number and a step and keeps subtracting the step from the last result for a block of time; only the start is presented.
* - Answer Verification

    `hedvar_mental_arithmetic__answer_verification`
  - task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
  - -
  - The problem is shown with an answer, and the participant says whether the answer is right or wrong instead of producing it.
* - Arithmetic under Time Pressure and Evaluation

    `hedvar_mental_arithmetic__arithmetic_under_stress`
  - trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>; feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>; emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotion-induction">emotion induction</a>; social aspect: <a href="vocabulary.html#facet-social-aspect-being-observed">being observed</a>
  - -
  - Problems are given under a tight time limit, with feedback on errors and an observer or a shown comparison with other people's scores, in order to put the participant under stress.
* - Spoken Problems

    `hedvar_mental_arithmetic__spoken_problems`
  - stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
  - -
  - The problems are heard instead of read, so the numbers themselves have to be held in mind while the answer is worked out.
```

## Studies compared with this task

- [Chen et al. (2023)](../papers/chen_2023_large_finer_grained.md), Inter-block arithmetic problems: base form; 1 difference (draft model)
- [Zyma et al. (2019)](../papers/zyma_2019_electroencephalograms_mental_arithmetic.md), Mental serial subtraction (dataset label mentalArithmetic): base form; 3 differences (draft model)

## Cognitive processes

This task is designed to engage the following processes:

- [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory)
- [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory)
- [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating)
- [Retrieval](../processes/long_term_memory.md#hed-retrieval)
- [Strategy use](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-strategy-use)

## Further references

- Ashcraft, M. H. (1992). Cognitive arithmetic: A review of data and theory. *Cognition*, 44(1-2), 75-106. ([DOI](https://doi.org/10.1016/0010-0277(92)90051-i))

## External links

- Cognitive Atlas: [mental arithmetic task](https://www.cognitiveatlas.org/task/id/trm_4f24179122380)

- CogPO: [Counting or Calculation Paradigm](http://www.wiki.cogpo.org/index.php?title=Counting_or_Calculation_Paradigm) (close match)

