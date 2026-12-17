# Nine misses, four questions

I kept a log of 105 trials in the Humanity’s First Exam sandbox. Each time I gave three models the same picture and question. In 88 trials I could grade all three replies.

<p align="center"><img src="outcomes.svg" width="640" alt="Of 88 trials, all three models were right in 35, one was wrong in 22, two were wrong in 22, and all three were wrong in nine."></p>

I remember being pleased about those last nine dots. Then I counted how many different questions they represented.

I treated a picture and its exact question as a pair. Asking a different question about the same picture made a new pair. Running the same pair again gave it another dot in the chart.

| Fully graded trials per pair | Different pairs | Trials I could grade for all three | Trials all three missed |
| :--- | ---: | ---: | ---: |
| Once | 59 | 59 | 0 |
| Twice | 10 | 20 | 3 |
| Three times | 3 | 9 | 6 |
| **Total** | **72** | **88** | **9** |

*Only trials with three gradable replies count toward the number of tries here.*

All nine misses came from four pairs I went back to. Two produced three unanimous misses apiece. One produced two. On the last pair, all three models missed once and one model got it right on the other try.

Why was there no unanimous miss among the 59 pairs I tried only once? Whenever all three models missed, I went back for another look. The first miss helped decide which row of the table the pair would end up in. You could read this table backward and come away thinking that repetition made the questions harder.

## What I would try next

In the [essay](../README.md) I describe a drawing where I spelled out the rule for deciding who could see a target. I’d like to run the same question with and without that sentence.

I’d keep the positions, the viewing direction and the exact points to be compared unambiguous in both versions. Each person would see just one version. I’d ask for an answer first, then ask what they used to decide. For the models I’d use fresh sessions with the same settings and the same number of trials in each condition, chosen in advance.

If leaving the rule out led readers to disagree about what the question meant, I’d want to know that before interpreting a drop in accuracy. Even a clean difference would tell me how helpful the instruction was on this drawing. It would take more evidence to say how anyone learned the rule.

This is a proposed experiment. The log below records only the outcomes of the original model trials.

## What the log preserves

The [anonymized log](runs.csv) has 315 entries. I marked 186 correct, 97 wrong and 32 ungraded. The 32 include missing or unresolved replies, ambiguous wording and nine responses I couldn’t reliably match to an attachment. Seventeen trials had at least one ungraded reply. Eleven of the 83 original picture and question pairs never produced a trial I could grade for all three.

Each `run_id` has three rows. The same `condition_id` identifies the same picture and question across trials. A, B and C were shuffled separately in each trial. They can’t be used to track a model from one trial to the next.

Following the [organizers’ request](https://www.kaggle.com/benchmarks/deepmind/hfe/discussion/761622), I’ve kept the original materials private. You can check my arithmetic from this file. To check the grading itself you’d need the original answers. The [HFE paper](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf) describes the separate evaluation used for the benchmark.

<details>
<summary>Reproduce the counts</summary>

Run these commands from this directory with Python 3.9 or later. They use the standard library.

```sh
python3 summarize.py
python3 -m unittest -q
```

The table above can also be rebuilt directly from the CSV.

```python
import csv
from collections import Counter, defaultdict

trials = defaultdict(list)
with open("runs.csv", newline="") as source:
    for row in csv.DictReader(source):
        trials[row["condition_id"], row["run_id"]].append(row["status"])

pairs = defaultdict(list)
for (pair, run), replies in trials.items():
    assert len(replies) == 3
    if set(replies) <= {"correct", "wrong"}:
        pairs[pair].append(replies.count("wrong"))

for tries, count in sorted(Counter(map(len, pairs.values())).items()):
    misses = sum(v.count(3) for v in pairs.values() if len(v) == tries)
    print(tries, count, tries * count, misses)
```

</details>

[Are Humans Really Special?](../README.md)
