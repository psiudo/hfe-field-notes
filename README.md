# Are Humans Really Special?

[한국어로 읽기](Korean.md)

Back when AI was still fairly clumsy, a professor of mine handed out an essay in class.

It was [*The False Promise of ChatGPT*](https://www.nytimes.com/2023/03/08/opinion/noam-chomsky-chatgpt-ai.html), by Noam Chomsky, Ian Roberts and Jeffrey Watumull.  
I was impressed. I also remember arguing with it in my head almost the whole way through.

*Are we really that special?*

There’s an apple in the essay.

I can tell you in advance that if I let go of the apple in my hand, it’ll fall.  
When I explain why it fell, I find myself talking about something that never happened.  
Had gravity exerted no force on the apple, it wouldn’t have fallen.

I agreed that there was a difference between knowing the apple would fall and knowing why.  
How could we be so sure that was where the difference between a person and a machine lay?

A competition called Humanity’s First Exam brought the apple back to mind.  
I was trying to write a question people would find easy and the best AI models would get wrong.

<br>

How can I tell what will happen in a situation I’ve never been in?

When something blocks my view, I move to a spot where I can see past it.  
I usually know in advance whether leaning to one side will do or whether I’ll have to stand up.  
I’ve had plenty of practice.

I wondered how much I was lumping together under the word *experience*.

Sometimes I move. Sometimes the thing blocking my view moves. What I see is different each time.  
What have I learned that tells me where to move in a place I’ve never seen before?

I must have picked up how my view depends on where three things are in relation to one another.  
Where are my eyes, where is the object I want to see, and what’s in between?

If I can abstract that relationship from all those scenes, I can use it in a new situation.  
What I learned by moving around could help me predict what I’d see if I stood still  
and the thing in front of me moved instead.

Could an AI learn the same relationship from enough different scenes?

That thought gave me the idea for one of my first questions.  
I drew four people, two walls and a red dot, all seen from above.

*If I removed the marked wall, who would be able to see the dot for the first time?*

Two people still had a wall in the way.  
List everyone who could see the dot afterward, though, and you’d get one extra person.  
That person could see it all along.

The words *for the first time* meant you had to picture the scene twice.

I’d long been interested in counterfactual reasoning.  
I liked being able to ask about it with such a simple drawing.

I figured people would instinctively trace a line from each person to the dot.

All three models got it right.  
One read the coordinates of the four people and the dot off the drawing.  
It then calculated which walls each line of sight would intersect.

### Counting when you already know the answer

In a drawing of interlocking gears, I asked which gears would stop if I removed one.  
I asked how many cables in a tangle had the same color at both ends.

All three did well. That made an earlier mistake all the more puzzling.  
Why did one of them keep counting nine paper clips when I’d drawn eight?

I pulled up the drawing and went through the model’s descriptions, clip by clip.  
Both times I’d shown it the picture, it had listed an extra clip along the bottom.

Two clips lay nearly parallel there, one partly covering the other.  
Had the model counted the parts on either side of the overlap separately?  
If it processed the picture in patches, what happened to a clip that straddled a boundary?

I tried to reproduce the overlap in a fresh drawing. This time it counted eight.

I had another drawing with nine clips.  
The first time it counted ten. I showed it the same picture again and it counted nine.  
I turned the picture upside down. Ten again.

If I’d kept just the last two replies, I might well have blamed the extra count on the rotation.

I made several drawings trying to work out how the model had come up with one extra clip.  
As for how I’d arrived at eight in that first picture, I’d been perfectly happy with *I can just see it.*

Of course, I’d drawn the picture myself.

I could look for the eight clips I knew were there.  
How close was that to counting the clips in a picture I’d never seen before?

<br>

Sometimes I learned something from a right answer, too.

In one question I asked the reader to pick out all the items whose counts met a particular condition.  
A model picked exactly the right ones. Then I read its explanation. One of the counts was wrong.

That item didn’t qualify either way. The correct count ruled it out. So did the model’s count.  
Without the explanation I’d probably have given the model credit for reading the whole picture accurately.

In another drawing there were seven places to count. I asked for all seven numbers.  
I made a second version in which one count went down by one and another went up by one.  
I showed the pictures separately.

The model got both questions wrong. Each time it overcounted by one in a spot I’d left alone.

I subtracted one list from the other, one number at a time. The errors canceled out.  
I could cover up both drawings and still tell exactly what I’d changed.  
The two lists told me where I’d added one and where I’d taken one away.

In a third drawing I’d like to take one away in the spot where the model overcounted twice.  
Would its answer go down by one?

A wrong answer would often give me an idea for another drawing.  
When all three models got one right, I usually moved on.

### How much of the solution had I put in the question?

By then I was caught up in the fun of writing questions and watching the models solve them.  
Just then, [a conversation between Terence Tao and Brian Greene](https://www.youtube.com/watch?v=yANot0ZsjvQ&t=5522s) turned up in my feed.

I keep thinking about an analogy Tao drew near the end of their conversation.  
He suggested that a Copernican shift in how we think about intelligence was just beginning.

He compared the question of whether AI is conscious to an old astronomical debate.  
Did the universe have the Earth at its center, or did it have the Sun?

If the Earth isn’t at the center, why should the Sun have to take its place?  
And why should there be a center to the intellectual universe?

I remembered how pleased I’d been to find a question that stumped all three models.

In class I’d taken issue with the idea that humans were special.  
Now I’d spent days hoping an AI would struggle to see something a person could see at a glance.

That was exactly what the competition called for.  
It was an odd way to go about answering my own question, though.  
I wanted to know how people and AI differed, and I’d decided in advance which side had to be right.

I began to wonder about the drawings I’d been so quick to put away.  
I reread the question about the two walls.

Before I asked who could see the red dot, I’d spelled out what I meant by *see*.  
A person could see the dot if a straight line from their eye to the dot crossed no wall.

I wanted the question to be clear. If I entered it today, I’d probably keep that sentence.

Would the models have thought to draw a line from each eye to the dot on their own?

That was closer to what I’d been curious about in the first place.  
In trying to write a clear question, I’d explained that part myself.

Come to think of it, I’d taken it for granted that a person would trace those lines at first glance.

Next time I’d keep the drawing the same and try two versions of the question.  
I’d give some people and some models that extra sentence and leave it out for the others.  
I’d like to know how much difference that one line makes to each group.

---

[The experiments and how I counted them](research/README.md)
