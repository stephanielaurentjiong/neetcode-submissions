class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleetS = 0 #Keep track from the least fleet to the most fleat
        counter = 0 #How many fleat in total
        posSpeed = [] #pair: [pos, speed] -> sort ascending
        n = len(position)
        
        
        posSpeed = list(zip(position, speed))

        posSpeed.sort(reverse=True) 

        for i in range(n):
            p, s = posSpeed[i] 

            fleet = (target - p) / s 
            if fleetS < fleet :
                fleetS = fleet
                counter += 1
        
        return counter 