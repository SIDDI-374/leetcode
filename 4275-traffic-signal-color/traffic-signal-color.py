class Solution:
    def trafficSignal(self, timer: int) -> str:
        cur_state = 0
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif 30 < timer <= 90:
            return "Red"
        else:
            return "Invalid"
                       