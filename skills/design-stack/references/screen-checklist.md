# Screen checklist

The builder runs this at the end of Step 8 on the rendered screen, at phone and desktop width, before any handoff. Put
the table in the final report. Mark each row **pass**, **fixed**, or **kept on purpose** with a
one-line reason. Fix a failing row first. If this run changes no code, leave the row open and say
what is wrong.

| Check         | Passes when                                                             | Look for                                                        |
| ------------- | ----------------------------------------------------------------------- | --------------------------------------------------------------- |
| Motivation    | Each animation, gradient and border shows a state or what matters most  | It is there only because the screen looked plain                |
| Small labels  | Code-style type and numbering appear only on real codes or output       | A tiny spaced-out label such as "01 // OVERVIEW" over a heading |
| Status marks  | Badges and pills mark only what changes, is urgent or is unusual        | A pulsing dot on something that never changes                   |
| Leaks         | The words are about the person's task                                   | Words about the code, the server or the prompt                  |
| Voice         | Plain nouns and verbs, and a button says what it does                   | Elevate, unleash, supercharge, seamless, empower                |
| Boxes         | Space and type size do the grouping                                     | A dozen identical rounded cards, or cards inside cards          |
| Icons         | One icon set, and each icon means one thing                             | Emoji decorating headings and buttons                           |
| Fit           | The look comes from this business and this job                          | One fashionable look placed on any subject                      |

This is a review step, not a list of banned styles. A bold choice stays when its reason fits the
brand and the job and the reason is written down. "Leaks" has one fair exception: a privacy line
such as "your file stays on this device" is about the person's task. When a row fails, fix the
cause. Swapping one common look for another still fails "Fit".

Credit: reworded and shortened from ideas in the guide "LLM UI Smells & How to Avoid Them".
