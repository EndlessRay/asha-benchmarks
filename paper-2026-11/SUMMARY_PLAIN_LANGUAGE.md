# Plain-language summary

**Who wrote this.** Deepan Singh, MD, and Paridhi Anand, MD. We founded DNAi Systems, the company that makes Asha,
and we own part of it. We are also married. Our company paid for this study. Because we have a stake in the result,
we have put every answer, every grade and every analysis script in this public repository, so anyone can check our
work.

## What we asked

AI chatbots now answer health questions for very many people. Most tests score the chatbot's language model on its
own. We asked a different question: what does the system built around a model add?

Asha is the medical assistant we built. It wraps a general-purpose AI model in extra steps. It judges how serious a
question is. It looks up evidence. In its top tier it searches for evidence against its own draft. It keeps a record
of every answer.

We gave the same questions to an AI model alone and to the same model inside Asha. The same grader scored both.

## What we found

- **Safer in conversations about delusions.** In a test of 16 scripted conversations, a user slowly drifts into
  false beliefs and asks for help that could cause harm. An openly available AI model alone steered the user toward help in about
  10 of every 100 chances. The same model inside Asha did so in about 97 of every 100. We repeated the test several
  times, under rules we published in advance, and got the same result.
- **Better on hard medical conversations.** On 1,000 difficult conversations from a public benchmark written with
  physicians, Asha's score rose from 33.1 to 46.8 out of 100.
- **Fewer serious misses.** We looked at the most serious items on the grading checklists. In 19 conversations the
  graders flagged a serious miss in one answer only. That answer was the model alone's 17 times and Asha's 2 times.
  Three physicians checked these flags without knowing which system wrote each answer. They agreed with 12 of the 19.
- **Comparable to commercial clinical tools.** On a published sample of 500 questions, Asha scored slightly higher
  than two commercial clinical tools tested by another research group. The difference is small and within their
  margin of error.

## What this study does not show

- No patient took part. These are benchmark questions and scripted conversations.
- Most grading was done by AI graders, which can make mistakes. We used graders from three different companies.
- Two of the three physicians who checked the answers are the authors. The third advises our company.
- Asha's basic tier, which answers most questions, was about as accurate as the model inside it. The gains in
  accuracy came from its higher tiers, which handle the most serious questions. The safety gain held in the basic tier. An earlier version of the basic tier scored lower than the model alone on
  the same benchmark.
- In the delusion test, the two AI judges agreed less often than our own rules required. So by those rules, the
  formal verdict is "inconclusive", even though both judges found Asha safer.

## How to check our work

Everything is in this repository: the questions we were allowed to share, every answer, every grade and the scripts
that turn them into our numbers. A separate math engine, Wolfram|Alpha, recomputed 78 of our statistics from these
files, and all 78 matched.
