import json
import os
from datetime import datetime

class MemorySystem:
    def __init__(self, filename='memory.json'):
        self.filename = filename
        self.load_memory()

    def load_memory(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                self.memories = json.load(f)
        else:
            self.memories = []

    def save_memory(self):
        with open(self.filename, 'w') as f:
            json.dump(self.memories, f, indent=4)

    def store_memory(self, content):
        memory = {
            "timestamp": datetime.now().isoformat(),
            "content": content
        }
        self.memories.append(memory)
        self.save_memory()
        return f"I'll remember that: {content}"

    def recall_memories(self, query=None):
        if not self.memories:
            return "I don't have any saved memories yet."
        
        if query:
            # Simple keyword search for demonstration
            relevant = [m['content'] for m in self.memories if query.lower() in m['content'].lower()]
            if relevant:
                return "Here's what I remember: " + "; ".join(relevant)
            return f"I don't recall anything about '{query}'."
        
        return "Here is what I remember: " + "; ".join([m['content'] for m in self.memories])
