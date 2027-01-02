class Solution:
    def secondHighest(self, s: str) -> int:
        first_highest=-1
        second_highest=-1
        for i in range(len(s)):
            if s[i].isalpha():
                continue
            else:
                if int(s[i])>first_highest:
                    second_highest=first_highest
                    first_highest=int(s[i])
                elif int(s[i])>second_highest and int(s[i])<first_highest:
                    second_highest=int(s[i])
        return second_highest
        