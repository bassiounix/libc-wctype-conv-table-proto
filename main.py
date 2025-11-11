#!/usr/bin/env python3

to_upper = {}
to_lower = {}
diff_sets1 = set()
diff_sets2 = set()

# Construct upper-lower case mappings from UnicodeData.txt
with open('./UnicodeData.txt') as f:
  lines = f.readlines()
  for line in lines:
    line_entries = line.split(';')
    code_point, name, classification = line_entries[:3]
    if classification == 'Lu':
      if line_entries[13]:
        to_lower[code_point] = line_entries[13]
        diff_sets1.add(abs(int(code_point, 16) - int(line_entries[13], 16)))
    elif classification == 'Ll':
      if line_entries[12]:
        to_upper[code_point] = line_entries[12]
        diff_sets2.add(abs(int(code_point, 16) - int(line_entries[12], 16)))

print(f'Lower to Upper mappings: {len(to_upper)}')
print(f'Upper to Lower mappings: {len(to_lower)}')
print(f'different case 1 mappings: {len(diff_sets1)}')
print(f'different case 2 mappings: {len(diff_sets2)}')
print(f'Different case 1 offset values: {sorted(diff_sets1)}')
print(f'Different case 2 offset values: {sorted(diff_sets2)}')
print(f'Common offset values: {sorted(diff_sets1.intersection(diff_sets2))}')
