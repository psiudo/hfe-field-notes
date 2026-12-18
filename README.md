# Are Humans Really Special?

[한국어로 읽기](Korean.md)

A professor of mine once handed out copies of [*The False Promise of ChatGPT*](https://www.nytimes.com/2023/03/08/opinion/noam-chomsky-chatgpt-ai.html) in class.  
It was an essay by Noam Chomsky, Ian Roberts and Jeffrey Watumull.

It made quite an impression on me. I also remember arguing with it in my head most of the way through.

There’s an apple in the essay. I can predict that if I let go of the apple in my hand, it’ll fall.  
When I explain why it fell, I find myself talking about something that never happened.  
Without gravity, the apple wouldn’t have fallen.

I agreed that knowing the apple would fall was different from knowing why.  
Even then I wondered why that should be where we draw the line between people and machines.

I’d forgotten about the apple until I started writing questions for Humanity’s First Exam.  
The idea was to write questions that people find easy but the best AI models get wrong.

I’ve long been interested in counterfactual reasoning.  
As with the apple, I wanted to ask what would have happened if one thing had been different.

How do we work out what would happen in a situation we’ve never been in?

When something blocks my view, I move to a spot where I can see past it.  
I can usually tell in advance whether leaning a little will do or whether I’ll have to stand up.

I’ve had plenty of practice. But how much am I lumping together under the word *experience*?

I even know which way to lean in an unfamiliar place. What have I picked up along the way?

As I move, the position of my eyes changes relative to the object and the obstruction.  
Each time, I see what comes into view and what disappears.

If I can abstract that spatial relationship from all those scenes, I can apply it in a new situation.  
What I learned by moving around can tell me what I’ll see if I stay put and the obstruction moves.

Could an AI learn the same relationship from enough different scenes?

That was the idea behind one of my first questions.  
I drew four people, two walls and a red dot, all seen from above.

*If I took away the marked wall, who would be able to see the red dot for the first time?*

Two people would see the dot once the wall was gone. One of them could see it all along.  
I put in *for the first time* so you’d have to check the view before the wall came down, too.

I figured people would instinctively trace a line from each person to the dot.

All three models got it right.  
One used coordinates from the drawing to calculate which walls each line of sight crossed.

### Seeing the drawing for the first time

I asked which gears would stop turning if I removed one from a set of interlocking gears.  
I asked how many cables in a tangle had the same color at both ends.

One model solved both, yet twice counted nine paper clips where I’d drawn eight.  
I wanted to know where it had found the extra clip.

It had listed the clips by location. Both times it put three along the bottom where I’d drawn two.

The clips lay almost parallel. Had it counted the two visible ends of the lower clip separately?  
I tried to reproduce the overlap in a new drawing. This time it counted eight.

In a picture of nine clips, it counted ten the first time and nine the second.  
I turned the drawing upside down and it counted ten again.

If I’d kept just the last two replies, I might well have blamed the extra count on the rotation.

I made several drawings trying to account for that one extra clip.  
I was sure people would find it easy. I could see all eight clips perfectly well.

A new reader had to work out which stretches of wire belonged to the same clip.  
I’d drawn the picture. I knew where each wire went and how many clips I should find.

### What a correct answer can hide

Sometimes I learned something from a right answer, too.

I asked a model to count in several places and pick out those with exactly the number I’d specified.  
It got the list right. In one place it reported one above the target when the count was one below.

Either way, the item stays off the list.  
Had I asked for *at least* that many, the same counting error would have changed the answer.

In another trial, two wrong answers told me exactly what I’d changed in a drawing.

I’d asked for seven counts in order.  
In a second drawing, I took one away in one place and added one in another.

I showed them separately. Both times the model overcounted by one in a spot I’d left alone.

I subtracted one list from the other, one number at a time. The errors canceled out.  
Only two counts changed. I could tell where I’d added one and where I’d taken one away.

I’d take one away where it overcounted twice. Would its answer drop by one?

<br>

I was having a lot of fun coming up with questions and seeing how the models tackled them.  
Around then, [a conversation between Terence Tao and Brian Greene](https://www.youtube.com/watch?v=yANot0ZsjvQ&t=5522s) turned up in my feed.

Toward the end, Tao spoke of a Copernican shift in how we think about intelligence.  
To him, asking whether AI is conscious was a little like asking whether the Earth or the Sun is at the center of the universe.

If the universe has no need of a center, why should the intellectual universe need one?

It made me wonder who I’d had in mind when I said a question was easy for people.

For the drawing with the two walls, I had a model’s written solution, right down to the coordinates.  
As for how people solved it, all I had was my guess that they’d trace the lines at a glance.

Rereading the question, I noticed a sentence I’d put in to explain what I meant by *see*.  
A person could see the dot if a straight line from their eye to the dot crossed no wall.

For the sake of grading the question fairly, I’d probably keep that sentence.

Given that rule, all three models correctly identified whose view would change if the wall were gone.  
I’d wanted to know whether they’d think to trace those lines on their own.  
In trying to write a clear question, I’d explained that part myself.

Next time I’d keep the drawing and try the question both with and without that sentence.  
I’d like to see how much difference that one line makes to people and to models.

---

[The experiments and how I counted them](research/README.md)
