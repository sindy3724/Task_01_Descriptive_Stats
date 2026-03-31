# Findings: 2024 U.S. Presidential Election Facebook Advertising

## Overview

Going into this analysis, I expected to find a messy, hard-to-interpret dataset. 
What I found instead was a remarkably clear picture of how modern presidential 
campaigns use social media advertising — and how lopsided that picture really is.

The dataset contains 246,745 Facebook ad purchases made during the 2024 U.S. 
Presidential election, each mentioning at least one presidential candidate. 
Working through this data — first by hand in pure Python, then with Pandas — 
revealed patterns that go well beyond simple counts and averages.

## A Few Players Dominate Everything

The first thing that jumped out was just how concentrated ad activity was. 
Kamala Harris's official campaign page alone accounted for 55,503 ads — that's 
22.5% of the entire dataset coming from a single page. Donald Trump's page 
contributed 23,988 ads (9.7%), and Joe Biden's older page added another 14,822 
(6.0%) from earlier in the campaign cycle. So just three pages produced nearly 
40% of all ads in a dataset of over 4,400 unique pages. This is not a distributed, 
grassroots advertising ecosystem — it is one dominated by a handful of 
well-funded operations.

Looking at the bylines confirms this. "HARRIS FOR PRESIDENT" funded 49,788 ads, 
"HARRIS VICTORY FUND" funded another 32,612, and "BIDEN VICTORY FUND" added 
15,539. On the Republican side, "DONALD J. TRUMP FOR PRESIDENT 2024, INC." 
funded 15,112 ads. In raw ad volume — not dollars, since the dataset only gives 
spending ranges — the Harris campaign infrastructure ran circles around the 
Trump operation on Facebook.

## Everything Peaked Right Before Election Day

The timing pattern in this data is about as clear as it gets. The busiest single 
day for ad creation was October 27, 2024 — just nine days before Election Day. 
The four next-busiest days were October 28, 26, 23, and 25. The most common 
delivery start date was October 28, with over 10,000 ads beginning to run that 
single day. And the most common stop date? November 5 — Election Day itself — 
with 14,222 ads scheduled to run right through to the end.

What this tells you is that both campaigns were holding significant budget in 
reserve for a final two-week blitz. The bulk of the advertising captured in this 
dataset is not spread evenly across the campaign — it is a concentrated sprint 
to the finish line.

## What the Ads Were Actually Saying

Beyond the who and when, the illuminating columns give a fascinating look at 
the content and tone of these ads. More than half (54.9%) were classified as 
advocacy messages, and 57.3% included a call to action — donate, vote, sign up. 
These campaigns were not just trying to change minds; they were trying to get 
people to do something specific right now.

Attack advertising showed up in 27.2% of ads, which feels significant but is 
perhaps lower than the media coverage of the race might suggest. What I found 
more striking was the incivility score: 18.8% of all ads were flagged as uncivil. 
That means roughly one in every five political ads in this dataset used language 
that researchers considered inappropriate or inflammatory. In a dataset of nearly 
a quarter million ads, that is a lot of incivility.

On policy topics, the economy led at 12.2%, followed by health at 10.9% and 
social and cultural issues at 10.6%. Immigration — despite dominating cable news 
coverage throughout the campaign — appeared in only 3.4% of ads. Foreign policy 
was barely present at 0.5%.

## What Surprised Me

A few things genuinely caught me off guard. First, 99.9% of ads used USD as the 
currency, but there were small numbers of ads purchased in Indian Rupees, British 
Pounds, Euros, and Pakistani Rupees. That raises real questions about who exactly 
was buying U.S. political ads on Facebook from outside the country.

Second, over 40% of ads targeted audiences larger than one million people. I had 
assumed that modern digital campaigns would lean heavily into micro-targeting — 
showing very specific ads to very narrow audiences. Instead, a large share of 
this advertising looks more like traditional broadcast: reach as many people as 
possible with the same message.

Finally, nearly 30% of ads mentioned no presidential candidate at all. A huge 
chunk of what gets counted as "political advertising" in this dataset is actually 
issue-based or organizational content that never directly names the people running 
for office. That was not something I expected going in.