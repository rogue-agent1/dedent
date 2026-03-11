#!/usr/bin/env python3
"""dedent - Remove common leading whitespace from text. Zero deps."""
import sys,textwrap
def main():
    if len(sys.argv)>1:text=open(sys.argv[1]).read()
    else:text=sys.stdin.read()
    print(textwrap.dedent(text),end='')
if __name__=='__main__':main()
