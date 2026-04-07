import math
from collections import Counter

class StatEngine:
    def _clean_data(self, data):
        if not data or len(data) == 0:
            raise ValueError("Input data cannot be empty.")
        
        cleaned = []
        for x in data:
            if x is None:
                continue
            try:
                cleaned.append(float(x))
            except (ValueError, TypeError):
                # This raises the TypeError your test expects
                raise TypeError(f"Mixed data: '{x}' is not a number.")
        return cleaned

    def get_mean(self, data):
        clean = self._clean_data(data)
        return sum(clean) / len(clean)

    def get_median(self, data):
        clean = sorted(self._clean_data(data))
        n = len(clean)
        mid = n // 2
        if n % 2 == 0:
            return (clean[mid - 1] + clean[mid]) / 2
        return clean[mid]

    def get_variance(self, data, is_sample=True):
        clean = self._clean_data(data)
        n = len(clean)
        if is_sample and n <= 1:
            raise ValueError("Sample variance requires at least 2 points.")
        mean = self.get_mean(data)
        divisor = (n - 1) if is_sample else n
        return sum((x - mean) ** 2 for x in clean) / divisor

    def get_standard_deviation(self, data, is_sample=True):
        return math.sqrt(self.get_variance(data, is_sample))
