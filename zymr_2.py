'''
Design a hit counter that keeps track of the number of hits that occur in the past 5 minutes. Implement the following methods:
hit(timestamp):
Record a hit that happened at the given timestamp (in seconds).
get_hits(timestamp):
Return the number of hits that occurred in the past 5 minutes from the given timestamp.
Assume that the timestamp is an integer representing the current time in seconds, and the granularity of the timestamp is 1 second.
Here's a basic template to get you started:
class HitCounter:
    def __init__(self):
        # Your initialization code here

    def hit(self, timestamp):
        # Record a hit at the given timestamp

    def get_hits(self, timestamp):
        # Return the number of hits in the past 5 minutes from the given timestamp

'''


class HitCounter:
    hit_count = 0
    timestamp_hits = {}

    def __init__(self):
        pass

    def hit(self, timestamp):
        self.hit_count = self.hit_count + 1
        self.timestamp_hits[timestamp] = self.hit_count

    def get_hits(self, timestamp):
        # Return the number of hits in the past 5 minutes from the given timestam
        # get max_hits

        ''''''
        print(self.timestamp_hits)
        for t_s in list(self.timestamp_hits.keys()):
            if t_s >= timestamp:
                return self.timestamp_hits[t_s]
        return self.timestamp_hits[t_s]


hitCounter = HitCounter()
hitCounter.hit(1)
hitCounter.hit(2)
hitCounter.hit(3)
print(hitCounter.get_hits(2))
'''
# Record hits at different timestamps
hitCounter.hit(1)
hitCounter.hit(2)
hitCounter.hit(3)

# Get the total number of hits at timestamp 4
print(hitCounter.get_hits(4))  # Output: 3
'''
