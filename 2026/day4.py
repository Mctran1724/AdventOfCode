from collections import defaultdict

import aocd

def day4(codes):

    def minimize_line(s: str) -> int:
        # This problem is the same as finding the length minimum sequence. Scan possible repeating sequence lengths
        # Start from 1 and iterate up to and including len(s) to ensure you get the minimum
        for candidate_length in range(1, len(s)+1):
            tracker = defaultdict(set)
            for idx, char in enumerate(s):
                tracker[idx % candidate_length].add(char)

            # If every set has only ? and one other character then you're good.
            for hashset in tracker.values():
                try:
                    hashset.remove("?")
                except:
                    pass

            if all(len(hashset) <= 1 for hashset in tracker.values()):
                break
            
        return candidate_length
    
    return sum(minimize_line(s) for s in codes), minimize_line("".join(codes))
        
        
    

if __name__=="__main__":
    codes = aocd.get_data(day = 4, year = 2026).split('\n')
    print(day4(codes))
