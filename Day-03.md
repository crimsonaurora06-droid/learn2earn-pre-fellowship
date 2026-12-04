# Sequencing and Pseudocode

##Study-Minute Target

READ targeted_minute and studied_minute

IF studied_minute >= targeted_minute
    DISPLAY "Yes, you are ready!"
ELSE
    DISPLAY "You need to try harder."

#Examples
- Example 1 (Target Met): targeted_minute = 60, studied_minute = 60, | 60 >= 60 is True | Output: "Yes, you are ready!"
- Example 2 (Below Target): targeted_minute = 60, studied_minute = 20, | 20>= 60 is False | Output: "You need to try harder."

## Knowledge Check
1. Why should the comparison use >= instead of >?
   - Because >= includes the exact target number. If a learner studies 60 minutes for a 60-minute target, >= gives "Yes, you are ready," while > will wrongly give "You need to try harder."
2. Can you describe the entire algorithm without mentioning Python?
   - Yes. First ask for the target minutes and the minutes studied. Next check if the minutes studied are greater than or equal to the target. If they are, show "Yes, you are ready"; otherwise, show "You need to try harder."
   
