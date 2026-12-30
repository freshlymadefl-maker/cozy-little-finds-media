"""Dec 30 2026: TikTok cut of couchdate. TikTok can't auto-DM, so the last card says 'find it on Amazon' instead of 'comment COUCHDATE'."""
import make_feb_week1 as F
_end, _dates = F.end, F.dates
def end(cov, head, l1, l2, cta): return _end(cov, head, l1, "a real paperback, with Prime", cta).replace(f"comment {cta}", "find it on Amazon")
def dates(): return {**_dates(), "name": "couchdate-tt"}
F.end, F.dates = end, dates
if __name__ == "__main__": F.build("dates")
