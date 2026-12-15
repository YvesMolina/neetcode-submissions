class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)

        fleets = 0
        lastTimeToTarget = 0

        for pos, speed in cars:
            timeToTarget = (target - pos) / speed
            if timeToTarget > lastTimeToTarget:
                lastTimeToTarget = timeToTarget
                fleets += 1

        return fleets
