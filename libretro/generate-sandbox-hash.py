import functools
import hashlib
import os
import sys

output_path = sys.argv[1]
input_paths = sys.argv[2:]

hasher = hashlib.sha256()

for input_path in input_paths:
    for dirpath, dirnames, filenames in os.walk(input_path):
        dirnames.sort()
        filenames.sort()
        for filename in filenames:
            with open(os.path.join(dirpath, filename), 'rb') as file:
                for data in iter(functools.partial(file.read, 4096), b''):
                    hasher.update(data)

with open(output_path, 'wb') as output_file:
    output_file.write(hasher.digest())
