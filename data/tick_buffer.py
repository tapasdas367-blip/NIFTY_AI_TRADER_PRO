from collections import deque
from threading import Lock


class TickBuffer:

    def __init__(self, max_size=5000):

        self.buffer = deque(maxlen=max_size)
        self.lock = Lock()

    def add_tick(self, tick):

        with self.lock:
            self.buffer.append(tick)

    def get_latest_tick(self):

        with self.lock:

            if len(self.buffer) == 0:
                return None

            return self.buffer[-1]

    def get_all_ticks(self):

        with self.lock:
            return list(self.buffer)

    def clear(self):

        with self.lock:
            self.buffer.clear()

    def size(self):

        with self.lock:
            return len(self.buffer)