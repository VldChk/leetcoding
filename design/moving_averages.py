"""
LeetCode 346 - Moving Average from Data Stream (Easy, Premium)
https://leetcode.com/problems/moving-average-from-data-stream/

Given a stream of integers and a window size, compute the moving average of
the most recent values.

Implement the MovingAverage class:
  * MovingAverage(int size) - initialises the object with the window size.
  * double next(int val) - adds val to the stream and returns the average of
    the last size values, or of all values while fewer than size have arrived.

Example:
  MovingAverage(3): next(1) -> 1.0, next(10) -> 5.5, next(3) -> 4.66667,
  next(5) -> 6.0

Solution idea:
  Circular buffer plus a running sum: each value overwrites the oldest slot and
  updates the sum, so next is O(1) and the class uses O(size) space. While the
  window is still filling, idx holds the number of values seen. After it wraps,
  is_full switches to the precomputed 1 / size.
"""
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


if __name__ == "__main__":
    m = MovingAverage(3)

    assert m.next(1) == 1.0
    assert m.next(10) == 5.5
    assert abs(m.next(3) - 14 / 3) < 1e-5  # the judge accepts answers within 1e-5
    assert m.next(5) == 6.0

    print("moving_averages.py: all tests passed")
