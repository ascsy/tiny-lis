# tiny-lis

Shortest Python LIS solver for make.fun's Tiny LIS bounty ($2 in USDC).

## How it works

Patience sorting: `tails[k]` is the smallest possible last value of an increasing subsequence of length `k+1`. Each number replaces the first tail `>=` it (found with `bisect_left`) or appends; `len(tails)` is the LIS length. Reads the single `/input/*.in` file, writes answers to `/output/*.out`.

## Golf

`import bisect,os`, slice assignment `s[j:j+1]=x,` to replace-or-append in one step, a `while` loop walking the flat int list without tracking `T`, f-string answer accumulation, and `f.replace('in','out')` for the output path. 251 bytes.
