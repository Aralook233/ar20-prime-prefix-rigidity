#check Array.replicate
#check Array.set!
#check Nat.log2
#check List.get!
#check Id.run
#check Nat.Prime
#eval (List.range 57).foldl (fun acc n => acc + (if Nat.Prime (2*n+3) then (1:Nat)<<<n else 0)) 0
