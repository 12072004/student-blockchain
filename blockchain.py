import hashlib
import json
from time import time

class Blockchain:
    def __init__(self):
        self.chain = []
        self.create_block(student_data="Genesis Block")

    def create_block(self, student_data):
        block = {
            'index': len(self.chain) + 1,
            'timestamp': time(),
            'student_data': student_data,
            'previous_hash': self.chain[-1]['hash'] if self.chain else '0',
        }
        block['hash'] = self.hash(block)
        self.chain.append(block)
        return block

    def hash(self, block):
        block_string = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

    def get_chain(self):
        return self.chain
