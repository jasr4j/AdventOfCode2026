input1 = """vroryryvooyvvvgovvvvvvyroyvvgvggrggrvyvrgyovygogygorvgyvgoyvgoyovogvoovvoorogvvgooyyvvovooryoovooyvyyorvoovoogooovygvvvgoroooorgrvogggoyoyrvyggorvryvyyrvvyrrrygvorvrryygggygygyvgyvygygogrgooyvgyvgyrrovoogyggggoovoggogvrvvrrgyyorrogvgyvvvvrogovoygogorryyooryyvyvyyoggvrooyrgvorvorvvvogoovvovgyvrvyyggyvovggrvyrorryyorovogyogooorogoorgrvvoyryryyvoryvvryyyrygyvgvyyrovggvvryvvyvgvygyvyggroygogorovrvovgrvroovvgrvrvyoyggvyroorrvorogyvggvgogvvgyvryvvvyvovoooyyoyggvoryvyvvrvygvvvgrvvvygryyyoyrvoorrryygyyvvryvgovgrorvgyyvogrgyogoyovgvgvrrroggvvvgggvyryvgvygvrgvoooooovovrrvygvyyvrvvvvgovgrvrgovovvvvvryyvygrrygygryyrvvovrorvvvovogrovrggvygvvoyrrvvyovyoyvrvrvovroyyggrgoyrvyvgorvvyvvyvooygvyovoygyrvrgvvorrovrvrvyggryrvovgoogogyoyrvyyovgyrrvogygyygovrrvgvorrvroyoyrvyvroyrogrggvovyvovovgggvrgvvvgyoyovrorvgyygygvvvogygvyrggvvryvryyogvgoryyoggvgvovggyorryyoygvvryorogoyvoyvgvovyvvoogrgvyrgovvyogrvoovgygyryggrggvryryyrvygvrrggrgyyryvggovgvyoroorrrorvvvvvvrvyvgygvgyogoovyvvogoovogvvvroroyoggvorvogvyoogvrvvoovrvggrvroyyvygrovorvvvrgovvygvryovgvovyv"""

def part1(inp): 
  # Brute force
  s = list("roygbv")
  current = 0
  distance = 0
  for i in inp:      
    current = (current + 1) % 6
    distance += 1
    while s[current] != i: 
      current = (current + 1) % 6
      distance += 1
  return distance

def testpart1(): 
  samples = ["obbvb", "roygbv", "vbgyor", "vvvvvv"]
  answers = [16, 11, 30, 35]
  for i in range(4): 
    result = part1(samples[i])
    if result == answers[i]: 
      print("RESULT:", result, "VERDICT: PASSED TEST,", i+1)
    else: 
      print("RESULT:", result, "VERDICT: FAILED TEST,", i+1)

def part2(inp): 
  # Idea: ranking of how far each letter is on roygbv
  # Rank: r -> r, v, b, g, y, o
  # Since we always start on red, this rank works for all input
  cnt = {i: 0 for i in "roygbv"}
  for i in inp: 
    cnt[i] += 1
  instruction = cnt['r'] * 'r' + cnt['v'] * 'v' + cnt['b'] * 'b' + cnt['g'] * 'g' + cnt['y'] * 'y' + cnt['o'] * 'o'
  return part1(instruction)
    

print("PART 1 RESULT: ", part1(input1))
print("PART 2 RESULT: ", part2(input1))

'''
OUTPUTS: 
PART 1 RESULT:  3743
PART 2 RESULT:  6241
'''
