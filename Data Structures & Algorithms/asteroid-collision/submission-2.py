class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        
        stack = []

        for asteroid in asteroids:
            while stack and stack[-1] > 0 and asteroid < 0:
                if abs(stack[-1]) == abs(asteroid):
                    stack.pop()
                    asteroid = 10001
                elif abs(stack[-1]) < abs(asteroid):
                    stack.pop()
                else:
                    asteroid = 10001
            if asteroid != 10001:
                stack.append(asteroid)
        return stack