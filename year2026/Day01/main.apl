⎕FIX 'file://../apl_utils/utils.apln'

input ← Utils.(parseNumbersVector readLines) 'Day01/input.txt'

⍝ Frequency table
freq ← {⍺,≢⍵}⌸ input

⍝ Sorted, grab the top 3 elements, and multiply them
⎕ ← 'Part 1:',×/{(⊣/⍵)[3↑⍒⊢/⍵]} freq

⍝ Sorted, grab the bottom 3 elements, and multiply them
⎕ ← 'Part 2:',×/{(⊣/⍵)[¯3↑⍒⊢/⍵]} freq
