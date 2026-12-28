class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ON = []
        for bulb in bulbs:
            if bulb not in ON:
                ON.append(bulb)
            else:
                ON.remove(bulb)
        return sorted(ON)                