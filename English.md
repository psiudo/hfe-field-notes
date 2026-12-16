# Are Humans Really Special?

[한국어](README.md)　·　[Experiment notes](Methods.md)　·　[Anonymized outcomes](runs.csv)　·　[Try the ferry example](Ferry.md)

Back when AI was nowhere near as good as it is now, my professor handed out an essay called [*The False Promise of ChatGPT*](https://www.nytimes.com/2023/03/08/opinion/noam-chomsky-chatgpt-ai.html), by Noam Chomsky, Ian Roberts and Jeffrey Watumull. I remember being quite taken with it. I also remember arguing with it in my head as I read.

Are we really that special?

There’s an apple in the essay. I can tell you what will happen to it when I open my hand. Ask me why it falls and I find myself thinking about something that didn’t happen. What if there’d been no gravity just then, while I was holding it?

I’d forgotten about that apple for a long time. It came back to me while I was trying to come up with a question for [Humanity’s First Exam](https://www.kaggle.com/benchmarks/deepmind/hfe).

I thought I could do it in an hour over the weekend. An hour and a half, maybe.

## One too many

I asked a question I could answer by tracing a line with my eyes. One of the models started reading coordinates off the picture and calculating where the line would go. It got it right. I tried some pretty tangled lines, too.

They could do it. They really could.

Then one model counted one object too many. Why one too many? I noticed that some of the objects overlapped and pointed the same way. If you broke the picture up into patches, could one object end up looking like two? I made a few more pictures like that. This time the models counted just fine.

I’d put my own ability to see it at a glance down to experience. I’d put the model’s mistake down to patches.

Could I really lump all that together and call it “experience”?

I’d made picture after picture to work out why the model got it wrong. I’d given myself one word to explain how I got it right.

## Hang on. Which picture was this an answer to?

I’d start uploading the next picture while I was still copying the last set of responses. It was quicker that way. At some point I lost track of which picture the answers on my screen went with.

I couldn’t reliably match nine responses to their pictures. I’d already marked seven of them wrong.

After I set those nine aside, one more thing started to bother me.

**If the model had given me the answer I was expecting, would I have checked whether I’d uploaded the right picture?**

---

### Reading the records

All three models were wrong on nine runs. Group runs with the same picture and question together and you get four distinct cases. The nine individual responses I set aside above are excluded from that comparison.

- [Experiment notes](Methods.md) explain how I counted the 105 sandbox runs. I didn’t measure human accuracy.
- The [ferry timetable](Ferry.md) is a fictional example of two ways to get the same score.
- In line with [the hosts’ guidance](https://www.kaggle.com/benchmarks/deepmind/hfe/discussion/761622), candidate tasks and submissions stay private. Here are the [HFE paper](https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf) and the [public split](https://www.kaggle.com/datasets/deepmind/hfe-public).

I used AI to help design experiments, write code, edit these notes and translate them.
