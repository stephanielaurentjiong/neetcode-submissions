class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleetS = 0
        posSpeed = [] 
        n = len(position)
        counter = 0 
        
        posSpeed = list(zip(position, speed))

        posSpeed.sort(reverse=True) 
        # print(f"posSpeed: {posSpeed}")

        for i in range(n):
            p, s = posSpeed[i] 
            # print(f"p : {p}, s : {s}")

            fleet = (target - p) / s 
            # print(f"fleet: {fleet}")
            if fleetS >= fleet :
                # print(f"skipped")
                continue
            else:
                # print(f"added to stack")
                fleetS = fleet
                counter += 1
                # print(f"fleetS : {fleetS}")
        
        return counter 