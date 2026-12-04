import Data.List ( sort, group, sortOn )


main :: IO ()
main = do
  contents <- lines <$> readFile "Day01/input.txt"
  let numbers :: [Int] = map read contents
  -- frequency table
  let freqs = map fst $ sortOn snd $ map (\xs -> (head xs, length xs)) . group . sort $ numbers

  putStrLn $ "Part 1: " ++ show (product $ take 3 $ reverse freqs)
  putStrLn $ "Part 2: " ++ show (product $ take 3 freqs)
