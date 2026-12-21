# HeadwayLens

Compare transit routes with the same average frequency but different passenger waits.
Python 3.9+, standard library only.

    python headway.py example.csv
    python -m unittest -v

The synthetic example compares lines 7 and 8. Both average ten minutes between buses.
Line 7 alternates five and fifteen minutes, so the expected wait is 375 seconds.
Line 8 runs evenly, giving 300 seconds. The extra 75 seconds measure the cost of uneven spacing.

Supply a CSV for one service day with route, direction, stop and departure columns.
Times use HH:MM:SS with hours above 23 for departures after midnight. Each group is
sorted separately. Simultaneous departures count once. Fewer than two distinct times
give null metrics. Output is JSON with times in seconds.

For a uniformly random arrival between first and last departure, a gap g is sampled
with probability g / sum(g), and conditional mean wait is g/2. Thus expected wait
is sum(g²)/(2 sum(g)). This ignores capacity, timetable-aware arrival patterns and
trips outside the observation window. Use observed departures to analyse reliability.
