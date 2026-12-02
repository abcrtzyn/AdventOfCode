⎕FIX 'file://../apl_utils/utils.apln'

input ← Utils.readSingleLine 'Day02/input.txt'
⍝ turn them into numbers r=1, o=2, ...
input_numbers ← 'roygbv' ⍳ input
⍝ basically for each pair, figure out the distance between them
⍝ passing to dist, must include the starting r!!!
dist ← +/2(1+6|1-⍨-⍨)/⊢
         ⍝ for each pair
                  ⍝ take the difference
           ⍝ take mod 6, where 0 become 6
       ⍝ sum all that


⎕ ← 'Part 1:', dist 1,input_numbers
                    ⍝ add an extra 'r' at the beginning
              ⍝ get the distance

⍝ weird task for part 2, basically, the longest is just
⍝ all the reds, all the violets, all the blues, ...

⍝ the requirement for this to work is that there exists an orange element
⍝ every transition is 6 times the input except for the transition from r -> v, v -> b, ...
⍝ there is only one of each of those transitions, we just subtract 5 from the result
⍝ side note, if a letter is missing, it is still calculated correctly by the minus 5.
⍝ except for the last one. The minus 5 accounts for r-v, v-b, ... y-o. If you are missing up orange, or orange and yellow.
⍝ this offset needs to be decreased.

⎕ ← 'Part 2:', 5-⍨ 6×⍴input
