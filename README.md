#URL SHORTENER
 A simple command-line URL shortener written in Python.

## How it works
- Paste a long link (starting with http:// or https://) and the program gives you a random 6-letter short code.
- Paste that short code and the program gives you the original link back.
- Type exit to quit.

## How to run
python shortenit.py

## Example
Input: https://www.amazon.in/some-very-long-product-link
Output: aBcDeF

Input: aBcDeF
Output: https://www.amazon.in/some-very-long-product-link

## Limitations
- Links are stored in memory only, so everything is lost when the program stops.
- The same link gets a new code each time it is shortened.
- Codes are random and are not checked for duplicates.

## Possible improvements
- Save links to a file so they are not lost.
- Avoid duplicate codes.
- Handle uppercase HTTP and invalid input.
```
