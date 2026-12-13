import sys

inputs = sys.stdin.read().splitlines()
leaf = inputs[0]
embeds_str = inputs[1]
embeds = embeds_str.split('$')
embeds.pop(0)
slots_in_embeds = embeds_str.count('$')

limit = int(inputs[2])
scope = list(map(int, inputs[3].split()))
start = scope[0]
end = scope[1]
cleaned = embeds_str.replace('$', '')

def get_loaf_size(floor) :
    loaf_size = len(leaf)
    for i in range(floor) :
        loaf_size = loaf_size * slots_in_embeds + len(cleaned)
    return loaf_size

max_floor = 0;
if slots_in_embeds > 1 :
    max_loaf = len(leaf)
    while max_loaf < end :
        max_loaf = max_loaf * slots_in_embeds + len(cleaned)
        max_floor += 1

def charat(c) :
    if slots_in_embeds == 1 :
        maxsize = len(leaf) + limit * len(cleaned)
        if c > maxsize :
            return '-'
        if c <= len(leaf):
            return leaf[c-1]
        else:
            c = c - len(leaf)
            tail = c % len(cleaned)
            if tail == 0:
                tail = len(cleaned)
            return cleaned[tail-1]

    accum = 0

    if limit == 0 or c > get_loaf_size(max_floor):
        return '-'
    if limit < max_floor and c > get_loaf_size(limit) :
        return '-'

    for i in range(max_floor+1) :

        ptr = max_floor - i
        loaf = get_loaf_size(ptr)
        cnt_loaves = 0

        while accum < c :
            accum += loaf
            if accum == c :
                if ptr == 0 :
                    return leaf[len(leaf)-1]
                else :
                    accum -= loaf
                    break
            elif accum > c :
                if ptr == 0 :
                    diff = accum - c
                    return leaf[len(leaf) - 1 - diff]
                accum -= loaf
                break

            cnt_loaves += 1
            embed = embeds[cnt_loaves - 1]
            accum += len(embed)
            if accum >= c :
                diff = accum - c
                embed_ptr = len(embed) - 1 - diff
                return embed[embed_ptr]

to_print = ""
for i in range (start, end+1) :
    char = charat(i)
    to_print += char

print(to_print)


