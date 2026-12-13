import os

for root, dirs, files in os.walk('.'):
    if '.git' in root:
        continue
    depth = root.count(os.sep)
    print('  ' * depth + os.path.basename(root) + '/')
    for f in files[:12]:
        print('  ' * (depth + 1) + f)
