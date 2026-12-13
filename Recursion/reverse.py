def reverse(s, n=None, s2=""):
    if n is None:
        n = len(s)
    if n == 0:
        return s2
    s2 += s[n-1]
    return reverse(s, n-1, s2)

print(reverse("Hello my name is shrawil"))