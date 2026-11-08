class MovingAverage:

    def __init__(self, size: int):
        self.size = size
        self.buffer = [0] * self.size
        self.full_divisor = 1 / self.size
        self.sum = 0
        self.idx = 0 
        self.is_full = False

    def next(self, val: int) -> float:
        idx = self.idx
        self.idx += 1
        if self.idx == self.size:
            self.idx = 0
            self.is_full = True
        self.sum -= self.buffer[idx]
        self.sum += val
        self.buffer[idx] = val
        if self.is_full:
            return self.sum * self.full_divisor
        return self.sum / self.idx