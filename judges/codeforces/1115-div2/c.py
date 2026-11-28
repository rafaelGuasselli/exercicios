from collections import deque


def minPiecesToBreakLevel(ordem, levelStrenght, m):
	count = 0
	for i in ordem:
		if levelStrenght <= 0 or count == m:
			return count 
		levelStrenght -= i
		count +=1 
	return m



t = int(input())
while t:
	t-=1
	n, m = map(int, input().split())
	v = list(map(int, input().split()))

	mat = []
	minimo = 1e9
	for i in range(n):
		line = map(int, input().split())
		mat.append(line)

	ordem = set()
	for i in range(n-1, -1, -1):
		for j in range(m):
			


	print(m)
	