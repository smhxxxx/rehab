# init
inputs = sys.stdin.read().splitlines()
leaf = inputs[0]
embeds_str = inputs[1]
embeds = embeds_str.split('$')
embeds.pop(0)
#print('embeds:', embeds)
repeats = int(inputs[2])

scope = list(map(int, inputs[3].split()))
start = scope[0]
end = scope[1]


# calc loaf

