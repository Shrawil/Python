def palindrome(s, n=None, s2=""):
    if n is None:
        n = len(s)
    if n == 0:
        return s == s2
    s2 += s[n-1]
    return palindrome(s, n-1, s2)

print(palindrome("ABCBA"))