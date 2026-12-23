#!/usr/bin/env python3
"""[Calc] Recherche d'obstructions arithmétiques au lemme S pour p > 2k (Claude, 17/12/2026) :
existe-t-il j ≥ 1, V = k − j, |S| ≤ V, S ≡ V (mod 2), avec p = (k² − S²)/j premier et p > 2k ? (k < 400)"""
from sympy import isprime
sols = []
for k in range(1, 400):
    for j in range(1, k):
        V = k - j
        for S in range(-V, V+1):
            if (S - V) % 2: continue
            num = k*k - S*S
            if num > 0 and num % j == 0 and num//j > 2*k and isprime(num//j): sols.append((k, j, V, S, num//j))
print(f"k < 400 : {len(sols)} solution(s)")
