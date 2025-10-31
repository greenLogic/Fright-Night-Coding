> 📚 This file contains content originally from Hyperskill, used for educational purposes only. All rights belong to JetBrains/Hyperskill.

# The Phone Call

If you've missed previous parts of the story, you can solve them here:

[Part 1: The Wrong (re)Turn](../01-The_Wrong_reTurn/The%20Wrong%20(re)Turn-53135.md), [Part 2: The White Noise](../02-The_White_Noise/The_White_Noise-53136.md),
 [Part 3: The Game Begins](../03-The_Game_Begins/The_Game_Begins-53137.md),
 [Part 4: The Kitchen Secret](../04-The_Kitchen_Secret/The_Kitchen_Secret-53138.md),
  [Part 5: The Piano Puzzle](../05-The_Piano_Puzzle/The_Piano_Puzzle-53139.md), [Part 6: Let's do the... Runtime Warp again??](../06-Lets_do_the_Runtime_Warp_again/Lets_do_the_Runtime_Warp_again-53140.md)

A series of pops, fizzles and crackles in the air ended in a blinding light from which you instinctively shielded your eyes. Still not seeing anything, you felt a heavy hand on your shoulder.

"Thank you" said a now familiar voice.

You opened your eyes and saw the owl-man in front of you. It was the first time you got to look at him from head to toe. A hunched person in a retro tuxedo and green boots that did not fit his look. Well, not to mention the owl mask which would outshine even the most bizarre footwear.

> "You found me and, as I promised, I will help you. You need to make a call? But of course! But uh... You see," said the owl man in an apologetic tone, walking you to a very peculiar device "my phone's input is in binary. Moreover, it accepts only 32 inputs at once on the dial, so if your phone number is larger than that... You will have to improvise."

You picked up a handset shaped as a lobster (for some reason) and stared at the rotary dial with only two digits: 0 and 1. Under the disk, a pale grey button ```overflow``` stood out.

```c
You will receive a decimal phone number as your dataset. Respond with a number of overflows and a 32-bit binary number in that order, divided by a single comma. If the decimal is too big to fit in the 32-bit binary, increase the number of overflows and subtract the maximum 32-bit integer from the phone number, then try to convert it again, until it does not overflow. If the binary has any leading zeroes, remove them.
```
