⍝ I struggle with parsing
⍝ but the actual puzzle was pretty easy

⍝ this is not an optimized solution, every number like 0 gets every action tried on it three times
⍝ more for part 2
⍝ just the nature of outer products, it is easier this way in array programming



⎕FIX 'file://../apl_utils/utils.apln'

⍝ get the input, split by all the spaces and brackets
buttonsStr ← ' []' Utils.partitionByCharacters Utils.readSingleLine 'Day05/input.txt'

⍝ here is the re string I'm parsing with. It is terrible, but it works
re ← '^(\d)?(\*|/|->)?(\d|oct|bksp)$'

trans←Utils.{
    matches←⍵.(1↓Lengths↑¨Offsets↓¨⊂Block)
    ⍝ not sure why the gaurd has to be this, I can only get it to work 
    ⊃⊃matches[2]='*':2,parseNumber⊃matches[3]
    ⊃⊃matches[2]='/':3,parseNumber⊃matches[3]
    matches[2]≡⊂'->':4,(parseNumber⊃matches[1]),(parseNumber⊃matches[3])
    matches[3]≡⊂'oct':5,0
    matches[3]≡⊂'bksp':3 10 ⍝ backspace is the exact same as divide by 10
    1,parseNumber⊃matches[3]
}

⍝ parse the buttons. add a null button
buttons ← (⊂0 0) , (re ⎕S trans) buttonsStr
⍝ ⎕ ← buttons

⍝ 0 0 is no operation
⍝ 1 A is append A
⍝ 2 A is mult A
⍝ 3 A is divide A
⍝ 4 A B is replace A with B
⍝ 5 0 is oct


process←{
    ⍝ ⍺ is the button, ⍵ is the number
    ⍝ null op
    ⍺[1]=0:⍵
    ⍝ append
    ⍺[1]=1:⍺[2]+10×⍵
    ⍝ multiply
    ⍺[1]=2:⍺[2]×⍵
    ⍝ divide
    ⍺[1]=3:⌊⍵÷⍺[2]
    ⍝ replace (if ⍵ is 0, skip the decoding that returns ⍬)
    ⍝ get to digits, replace using @, back to number
    ⍺[1]=4 ∧ ⍵=0:10⊥(⍺[3])(@(⍺[2]=⊢)) 0
    ⍺[1]=4:10⊥(⍺[3])(@(⍺[2]=⊢))(10∘⊥⍣¯1)⍵
    ⍝ oct
    ⍝ decode to octal digits, and turn back to a base 10 number
    ⍺[1]=5:10⊥(8∘⊥⍣¯1)⍵
    'process: did not match a gaurd clause' ⎕SIGNAL 11
}

⎕ ← 'Part 1:', +/ ((∪∘, buttons ∘.process ⊢)⍣3) 0
                                               ⍝ initial list
                                            ⍝ repeat three times
                        ⍝ outer product buttons to numbers
                    ⍝ get all unique elements (saves some processing power)
               ⍝ sum them up 


⍝ process, but limiting to 4 digits max.
processLimit ← {
    res ← ⍺ process ⍵
    res ≥ 10000: ⍵ ⍝ no result, return the nothing option
    res ⍝ otherwise return result
}


⎕ ← 'Part 2:', +/ ((∪∘, buttons ∘.processLimit ⊢)⍣(=⍥≢)) 0
                                                  ⍝ repeat until the before and after have the same length
                   ⍝ same as part1 but the limiting function
               ⍝ sum it up

