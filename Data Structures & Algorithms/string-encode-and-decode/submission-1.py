class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(value)}#{value}" for value in strs)

    def decode(self, data: str) -> List[str]:
        values = []
        position = 0
        
        while position < len(data):
            marker = data.find("#", position)
            if marker == -1:
                raise ValueError("Inalid encoded data")
            text = data[position:marker]
            if not text.isdigit():
                raise ValueError("Invalid encoded data")
            
            length = int(text)
            start = marker + 1
            end = start + length
            if end > len(data):
                raise ValueError("Invalid encoded data")
            values.append(data[start:end])
            position = end
        return values
