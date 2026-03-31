# Comparison: Pure Python vs Pandas

## Did the Two Scripts Agree?

Yes — perfectly. Every single number matched. I ran comparisons on all 26 numeric 
columns checking mean, standard deviation, and median, and got 78 green checkmarks 
out of 78. That was actually a relief, because it confirmed that both scripts were 
doing the same math correctly, just through very different routes.

## Where Pure Python Made Me Think Harder

The biggest difference between the two approaches was not in the answers — it was 
in how much thinking was required to get there.

**Type detection** is a good example. When I loaded the data in Pandas, it 
automatically figured out that the 26 illuminating_* columns were integers and 
everything else was a string. Done. In pure Python, I had to write that logic 
myself — a to_float() function that stripped dollar signs, removed commas, 
handled empty strings, caught "N/A" values, and only then decided whether a 
column was numeric. Pandas made a silent decision that took me twenty lines of 
code to replicate manually.

**Missing values** were similar. In Pandas, isnull().sum() just works. In pure 
Python, I had to decide what "missing" even means — is an empty string missing? 
What about a string with only spaces? I made a choice (yes, both count), but 
Pandas would have made that same choice without me ever noticing.

**The spend, impressions, and estimated_audience_size columns** were the most 
interesting case. Facebook stores these not as numbers but as JSON-like range 
objects — things like {'lower_bound': '0', 'upper_bound': '99'}. Both scripts 
correctly treated these as categorical strings rather than numbers. But the 
reason differed: Pandas saw them as strings because they literally are strings 
in the file. Pure Python figured it out because to_float() tried to parse them, 
failed, and fell back to categorical. Same result, completely different reasoning.

## What I Learned From Doing It the Hard Way First

The honest answer is that writing pure Python first made me a more careful 
analyst. When you write your own mean() function, you cannot avoid asking "what 
do I do when a value is missing?" Pandas answers that question for you — it just 
skips NaN values — but you never have to confront it. Doing it manually forced 
me to realize that every summary statistic involves implicit decisions about how 
to handle imperfect data.

I also noticed a small discrepancy that I might have missed if I had only used 
Pandas: the bylines column showed 3,786 unique values in pure Python but 3,790 
in Pandas. The difference comes down to how each approach handles whitespace in 
strings. It is a tiny gap, but it is exactly the kind of quiet data quality 
issue that only surfaces when you are looking at the same data through two 
different lenses.

If I had gone straight to Pandas, I would have gotten correct numbers faster. 
But I would have understood them less.