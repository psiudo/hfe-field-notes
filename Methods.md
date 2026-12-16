# When three models get the same task wrong

Three models were tested in 105 exploratory sandbox runs. In **9 of 88 fully graded runs**, all three gave a wrong answer. Those nine runs represented **4 distinct conditions**. A condition is one image paired with one question.

## Quick start

Use Python 3.9 or later. From this directory, run the summary and tests with the standard library.

```sh
python3 summarize.py
python3 -m unittest -v
```

To check another table with the same schema, run `python3 summarize.py path/to/table.csv`.

## What the counts mean

| Group | Runs | Distinct conditions |
|---|---:|---:|
| Full sandbox sample | 105 | 83 |
| All three outcomes graded | 88 | 72 |
| All three outcomes wrong | 9 | 4 |

The four conditions contributed 3, 3, 2 and 1 all-wrong runs. A condition counts once if it had at least one such run. Among the 72 conditions with a fully graded run, 13 had multiple fully graded runs.

## Data

`runs.csv` has 315 rows, one per model in a run. The release contains only anonymized sandbox outcomes. It omits task content, answers, identities, submission records and competition scores.

| Field | Meaning |
|---|---|
| `run_id` | Random identifier for one run. The runs appear in shuffled order. |
| `condition_id` | Random identifier shared by runs using the same image and question. |
| `model` | A, B or C, assigned randomly within each run. Labels cannot track a model across runs. |
| `status` | One of `correct` (186), `wrong` (97) or `excluded` (32). |

Each run must contain one row for each of A, B and C. The script rejects missing or duplicate rows, conflicting condition IDs and unknown statuses. Excluded outcomes include generation errors, ambiguous tasks, uncertain attachment matches and unresolved answers. The script keeps those rows in the overall counts and skips the entire run when counting fully graded runs. This excludes 17 runs from that comparison.

## Interpretation

Some difficult conditions were selected for additional trials. Repeats share the same inputs and should not be treated as independent evidence. These frequencies describe this sample only. Three wrong answers do not show that people can solve the task or that the reference answer is sound. The table supports recounting recorded outcomes. Independent grading and human solvability checks require separate evidence.

## Further reading

- [Humanity’s First Exam](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf) describes reliability over repeated draws and related prompts. The counts here describe my exploratory runs. They do not estimate the paper’s Family pass⁴.
- [Goyal et al., Making the V in VQA Matter](https://openaccess.thecvf.com/content_cvpr_2017/papers/Goyal_Making_the_V_CVPR_2017_paper.pdf) pairs similar images with the same question and different answers.
- [Terence Tao on different kinds of intelligence](https://www.dwarkesh.com/p/terence-tao) gave me another way to think about which tasks I expected to be hard.

[Back to the essay](English.md) · [한국어](README.md) · [Fictional example](Ferry.md)
