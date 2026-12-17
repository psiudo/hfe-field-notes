# When all three got it wrong

Nine times, all three models got a question wrong. When I went back through the pictures, those nine trials came down to four different pairings of a picture and a question.

I recorded 105 trials in the Humanity’s First Exam sandbox. Each trial paired a picture and a question with three models. In 88 trials all three outcomes could be scored.

<p align="center"><img src="outcomes.svg" width="640" alt="All three were right in 35 trials. One was wrong in 22, two were wrong in 22, and all three were wrong in nine."></p>

Of the four questions that fooled all three models, two did it three times each. One did it twice. The last one did it once, and on the other try one model got it right.

I repeated some of the most interesting cases. The chart gives those pictures extra weight. It describes what happened during the search, including the repeats.

Human accuracy is a separate question. These trials measured model responses only. A useful comparison would give first-time readers the same picture at the same size and record their initial answers before offering any hints.

## The five minutes on the timetable

The essay considers two readings of the same departure time. For a question of the form “Does it leave before this time?”, a train at 11:42 and one at 11:47 give different answers only at 11:43, 11:44, 11:45, 11:46 and 11:47. The last one counts because a train leaving at 11:47 does not leave *before* 11:47.

A longer test could add hundreds of questions outside that interval without learning anything more about which time the reader saw.

## Why I kept the answers

Imagine a departure board at a ferry terminal. Two ferries leave this morning. Which leaves first?

| First line | Second line | First departure |
| :--- | :--- | :--- |
| Oak at 08:05 | Bay at 08:15 | Oak |

Suppose three people all say Bay. I can get two of them to answer correctly in either of these made-up examples. Both start with the same board.

| Change | First line | Second line | Answers |
| :--- | :--- | :--- | :--- |
| Exchange the times | Oak at 08:15 | Bay at 08:05 | Oak, **Bay**, **Bay** |
| Exchange the rows | Bay at 08:15 | Oak at 08:05 | **Oak**, Bay, **Oak** |

In the first case, the two people who got it right stuck to their original answer. I’d changed the timetable to suit them. In the second, both people who got it right changed their minds.

A score of two out of three loses that distinction. The answers tell us who switched. I’d still have to ask the passengers what they’d seen.

## Counting the trials

The [anonymous record](runs.csv) contains 186 correct answers, 97 wrong answers and 32 excluded outcomes across 315 entries. The exclusions cover missing or unresolved answers, ambiguous wording and nine replies without a verified image match. Seventeen trials had at least one exclusion.

The 105 trials used 83 different combinations of picture and question. Of those, 72 had at least one fully graded trial and 13 had more than one. The letters A, B and C were shuffled separately for every trial. They can’t be used to compare models across trials.

In keeping with the [organizers’ request](https://www.kaggle.com/benchmarks/deepmind/hfe/discussion/761622), the original pictures, questions and answers remain private. These are my sandbox counts. The [HFE paper](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf) describes how the benchmark itself measures reliability.

<details>
<summary>Recount the trials and try the ferry example</summary>

From this directory, use Python 3.9 or later. The scripts use the standard library.

```sh
python3 summarize.py
python3 ferry.py
python3 -m unittest -q
```

Each `run_id` has three rows with one shared `condition_id`. The summary counts a trial only if all three outcomes are graded. The original answers remain private, so the file lets you check the totals but doesn’t let you grade the answers again.

</details>

[Are Humans Really Special?](../README.md)
