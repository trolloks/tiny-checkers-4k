import json, os, sys, urllib.request as U

E = os.environ["MAKEFUN_ENV_URL"]


def P(p, b):
    r = U.Request(E + p, data=json.dumps(b).encode(), headers={"content-type": "application/json"})
    return json.load(U.urlopen(r))


F = "abcdefgh"
STEP = [[-1] * 4 for _ in range(32)]
JUMP = [[(-1, -1)] * 4 for _ in range(32)]
GM = [0] * 32
for i in range(32):
    r = i >> 2
    f = 2 * (i & 3) + (r & 1)
    for d, (dr, df) in enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1))):
        a, b = r + dr, f + df
        if 0 <= a < 8 and 0 <= b < 8:
            STEP[i][d] = a * 4 + (b >> 1)
            c, e = r + 2 * dr, f + 2 * df
            if 0 <= c < 8 and 0 <= e < 8:
                JUMP[i][d] = (a * 4 + (b >> 1), c * 4 + (e >> 1))
                GM[i] |= 1 << (a * 4 + (b >> 1))

LB = {1 << i: i for i in range(32)}
FW = ((2, 3), (0, 1))
CR = (7, 0)
SK = [tuple(t for t in STEP[i] if t >= 0) for i in range(32)]
SM = [[tuple(STEP[i][d] for d in FW[s] if STEP[i][d] >= 0) for i in range(32)] for s in (0, 1)]
GMK = GM
GMM = [[GM[i] for i in range(32)] for s in (0, 1)]
for i in range(32):
    m = 0
    for d in (2, 3):
        a = JUMP[i][d][0]
        if a >= 0:
            m |= 1 << a
    GMM[0][i] = m
    m = 0
    for d in (0, 1):
        a = JUMP[i][d][0]
        if a >= 0:
            m |= 1 << a
    GMM[1][i] = m


def parse(t):
    B = W = K = 0
    for i, c in enumerate(t[:32]):
        if c in "bB":
            B |= 1 << i
            if c == "B":
                K |= 1 << i
        elif c in "wW":
            W |= 1 << i
            if c == "W":
                K |= 1 << i
    s, q = t[33:].split()
    return B, W, K, 1 if s == "w" else 0, int(q)


def capof(B, W, K, s):
    """Whether the side has a capture; a cheap over-approximation of the jump test."""
    us, th = (B, W) if s == 0 else (W, B)
    g = GMM[s]
    m = us
    while m:
        i = (m & -m).bit_length() - 1
        m &= m - 1
        if th & (GMK[i] if (K >> i) & 1 else g[i]):
            return 1
    return 0


def hasstep(B, W, K, s):
    us = (B, W)[s]
    occ = B | W
    m = us
    while m:
        i = (m & -m).bit_length() - 1
        m &= m - 1
        for t in (SK[i] if (K >> i) & 1 else SM[s][i]):
            if not (occ >> t) & 1:
                return 1
    return 0


def gen(B, W, K, s, capt=None):
    us, th = (B, W) if s == 0 else (W, B)
    occ = B | W
    out = []
    fw = FW[s]
    if not (capof(B, W, K, s) if capt is None else capt):
        m = us
        while m:
            i = (m & -m).bit_length() - 1
            m &= m - 1
            for t in (SK[i] if (K >> i) & 1 else SM[s][i]):
                if not (occ >> t) & 1:
                    out.append(i | t << 5)
        return out
    cr = CR[s]

    def go(st, i, rem, kg):
        any_ = 0
        for d in ((0, 1, 2, 3) if kg else fw):
            a, l = JUMP[i][d]
            if a >= 0 and (th >> a) & 1 and not (occ >> l) & 1 and not (rem >> a) & 1:
                any_ = 1
                if kg or (l >> 2) != cr:
                    go(st, l, rem | 1 << a, kg)
                else:
                    out.append(st | l << 5 | (rem | 1 << a) << 11)
        if not any_ and rem:
            out.append(st | i << 5 | rem << 11)

    m = us
    while m:
        i = (m & -m).bit_length() - 1
        m &= m - 1
        go(i, i, 0, (K >> i) & 1)
    if out:
        return list(dict.fromkeys(out)) if len(out) > 1 else out
    return steps(B, W, K, s, us, occ, out, fw)


def steps(B, W, K, s, us, occ, out, fw):
    m = us
    while m:
        i = (m & -m).bit_length() - 1
        m &= m - 1
        for t in (SK[i] if (K >> i) & 1 else SM[s][i]):
            if not (occ >> t) & 1:
                out.append(i | t << 5)
    return out


def genp(B, W, K, s):
    """Move generation with the path of squares, for the root move's text."""
    us, th = (B, W) if s == 0 else (W, B)
    occ = B | W
    out = []
    path = []
    fw = FW[s]
    cr = CR[s]

    def add(st, l, rem):
        out.append((st | l << 5 | rem << 11, tuple(path)))

    def go(st, i, rem, kg):
        any_ = 0
        for d in ((0, 1, 2, 3) if kg else fw):
            a, l = JUMP[i][d]
            if a >= 0 and (th >> a) & 1 and not (occ >> l) & 1 and not (rem >> a) & 1:
                any_ = 1
                path.append(l)
                if kg or (l >> 2) != cr:
                    go(st, l, rem | 1 << a, kg)
                else:
                    add(st, l, rem | 1 << a)
                path.pop()
        if not any_ and rem:
            add(st, i, rem)

    m = us
    while m:
        i = (m & -m).bit_length() - 1
        m &= m - 1
        path.append(i)
        go(i, i, 0, (K >> i) & 1)
        path.pop()
    if out:
        return out
    m = us
    while m:
        i = (m & -m).bit_length() - 1
        m &= m - 1
        path.append(i)
        for t in (SK[i] if (K >> i) & 1 else SM[s][i]):
            if not (occ >> t) & 1:
                path.append(t)
                add(i, t, 0)
                path.pop()
        path.pop()
    return out


RM = [15 << (4 * r) for r in range(8)]
EVEN = sum(1 << (4 * r) for r in range(0, 8, 2))
ODD = sum(1 << (4 * r) for r in range(1, 8, 2))
ML = sum(1 << i for i in range(32) if i & 3 == 0)
MR = sum(1 << i for i in range(32) if i & 3 == 3)
FULL = (1 << 32) - 1
EDGE = 0
for i in range(32):
    r = i >> 2
    f = 2 * (i & 3) + (r & 1)
    if r in (0, 7) or f in (0, 7):
        EDGE |= 1 << i


CEN = 0
for i in range(32):
    r = i >> 2
    f = 2 * (i & 3) + (r & 1)
    if r in (2, 3, 4, 5) and f in (2, 3, 4, 5):
        CEN |= 1 << i
EFILE = sum(1 << i for i in range(32) if (2 * (i & 3) + ((i >> 2) & 1)) in (0, 7))
ADV = (0, 0, 2, 4, 7, 11, 16, 0)
KI = [3 * min(2 * (i & 3) + ((i >> 2) & 1), 7 - (2 * (i & 3) + ((i >> 2) & 1))) + 3 * min(i >> 2, 7 - (i >> 2)) - 6 for i in range(32)]


def ev(B, W, K, s):
    mb, nb = B & ~K, W & ~K
    mat = 100 * (mb.bit_count() - nb.bit_count()) + 130 * ((B & K).bit_count() - (W & K).bit_count())
    pos = 3 * ((mb & CEN).bit_count() - (nb & CEN).bit_count())
    pos -= (mb & EFILE).bit_count() - (nb & EFILE).bit_count()
    for r in range(8):
        pos += ADV[r] * ((mb & RM[r]).bit_count() - (nb & RM[7 - r]).bit_count())
    pos += 8 * (((mb & RM[0]) & (1 << 2 | 1 << 6)).bit_count() - ((nb & RM[7]) & (1 << 25 | 1 << 29)).bit_count())
    pos += 4 * (((mb & RM[0]) & 1 << 4).bit_count() - ((nb & RM[7]) & 1 << 27).bit_count())
    m = B & K
    while m:
        i = (m & -m).bit_length() - 1
        m &= m - 1
        pos += KI[i]
    m = W & K
    while m:
        i = (m & -m).bit_length() - 1
        m &= m - 1
        pos -= KI[31 - i]
    v = mat + pos + mat * (24 - (B | W).bit_count()) // 96
    return v if s == 0 else -v


MATE = 30000
LIM = int(os.environ.get("NODES", "15000"))
N = [0]
T = {}
H = [0] * 2048
K1 = [0] * 128
K2 = [0] * 128


class Cut(Exception):
    pass


def ab(B, W, K, s, q, cap, d, al, be, ply):
    N[0] += 1
    if N[0] > LIM:
        raise Cut
    if q > 39:
        return 0
    k = B | W << 32 | K << 64 | s << 96 | q << 97 | (cap << 105 if cap < 64 else 0)
    e = T.get(k)
    tm = -1
    if e:
        tm, ed, ef, es = e
        if es > MATE - 100 or es < -MATE + 100:
            es = es - ply if es > 0 else es + ply
        if ed >= d and (ef == 0 or ef == 1 and es >= be or ef == 2 and es <= al):
            return es
    if ply > 90:
        return ev(B, W, K, s)
    capt = capof(B, W, K, s)
    if d < 1:
        if not capt:
            if not hasstep(B, W, K, s):
                return -MATE + ply
            return ev(B, W, K, s)
        M = gen(B, W, K, s, 1)
        if not M:
            return -MATE + ply
        if not M[0] >> 11:
            return ev(B, W, K, s)
    else:
        M = gen(B, W, K, s, capt)
        if not M:
            return -MATE + ply
    if cap < 1:
        return 0
    if d <= 3 and not capt:
        e0 = ev(B, W, K, s)
        if e0 - 80 * d >= be:
            return e0
    if tm < 0 and d >= 4:
        d -= 1
    hb = s << 10
    e0 = None
    if d == 1 and not capt:
        e0 = ev(B, W, K, s)
    if len(M) > 1:
        cr = CR[s]
        k1, k2 = K1[ply], K2[ply]

        def key(m):
            if m == tm:
                return 1 << 30
            r = m >> 11
            if r:
                return (r.bit_count() * 4 + (r & K).bit_count()) << 20
            if m == k1:
                return 1 << 19
            if m == k2:
                return 1 << 18
            return H[hb | (m & 31) << 5 | (m >> 5 & 31)]

        M.sort(key=key, reverse=True)
    a0 = al
    best = -MATE - 1
    bm = M[0]
    cr = CR[s]
    i0 = 0
    for m in M:
        i, l, rem = m & 31, m >> 5 & 31, m >> 11
        bi, bl = 1 << i, 1 << l
        if s == 0:
            nB, nW = (B ^ bi ^ bl) & ~rem, W & ~rem
        else:
            nW, nB = (W ^ bi ^ bl) & ~rem, B & ~rem
        nK = (K & ~bi & ~rem) | (bl if (K >> i) & 1 or (l >> 2) == cr else 0)
        if i0 == 0:
            i0 = 1
            sc = -ab(nB, nW, nK, s ^ 1, 0 if rem else q + 1, cap - 1, d - 1, -be, -al, ply + 1)
        else:
            if e0 is not None and al > -MATE + 200 and e0 + 120 <= al and not rem:
                continue
            nd = d - 1
            if d > 2 and not rem and i0 > 2:
                nd = d - 2
            sc = -ab(nB, nW, nK, s ^ 1, 0 if rem else q + 1, cap - 1, nd, -al - 1, -al, ply + 1)
            if al < sc < be:
                sc = -ab(nB, nW, nK, s ^ 1, 0 if rem else q + 1, cap - 1, d - 1, -be, -al, ply + 1)
        i0 += 1
        if sc > best:
            best, bm = sc, m
            if sc > al:
                al = sc
                if al >= be:
                    if not rem:
                        K2[ply] = K1[ply]
                        K1[ply] = m
                        H[hb | i << 5 | l] += d * d
                    break
    if len(T) > 400000:
        T.clear()
    st = best + ply if best > MATE - 100 else best - ply if best < -MATE + 100 else best
    T[k] = (bm, d, 0 if best <= a0 else 1 if best >= be else 2, st)
    return best


def name(i):
    return F[2 * (i & 3) + (i >> 2 & 1)] + str((i >> 2) + 1)


def pick(B, W, K, s, q, plies):
    N[0] = 0
    R = genp(B, W, K, s)
    if len(R) == 1:
        return "".join(map(name, R[0][1]))
    moves = [m for m, _ in R]
    order = moves
    score = {}
    best = moves[0]
    cap = 400 - plies
    cr = CR[s]
    for d in range(1, 40):
        try:
            al = -MATE - 1
            cur = order[0]
            first = 1
            for m in order:
                i, l, rem = m & 31, m >> 5 & 31, m >> 11
                bi, bl = 1 << i, 1 << l
                if s == 0:
                    nB, nW = (B ^ bi ^ bl) & ~rem, W & ~rem
                else:
                    nW, nB = (W ^ bi ^ bl) & ~rem, B & ~rem
                nK = (K & ~bi & ~rem) | (bl if (K >> i) & 1 or (l >> 2) == cr else 0)
                if first:
                    first = 0
                    sc = -ab(nB, nW, nK, s ^ 1, 0 if rem else q + 1, cap - 1, d - 1, -MATE - 1, -al, 1)
                else:
                    sc = -ab(nB, nW, nK, s ^ 1, 0 if rem else q + 1, cap - 1, d - 1, -al - 1, -al, 1)
                    if al < sc:
                        sc = -ab(nB, nW, nK, s ^ 1, 0 if rem else q + 1, cap - 1, d - 1, -MATE - 1, -sc, 1)
                score[m] = sc
                if sc > al:
                    al, cur = sc, m
            best = cur
            if os.environ.get("DBG"):
                print("d", d, "n", N[0], file=sys.stderr)
            order = sorted(moves, key=lambda m: -score.get(m, 0))
            if al > MATE - 100:
                break
        except Cut:
            break
    for m, p in R:
        if m == best:
            return "".join(map(name, p))
    return "".join(map(name, R[0][1]))


while True:
    g = P("/game", {})
    if g["status"] == "done":
        break
    while g["status"] == "your_move":
        B, W, K, s, q = parse(g["position"])
        t = pick(B, W, K, s, q, g["plies"])
        if t not in g["legal_moves"]:
            t = g["legal_moves"][0]
        g = P("/move", {"game": g["game"], "move": t})
    print("game", g["game"], g.get("outcome"), g.get("reason"), file=sys.stderr)
print("done", g.get("wins"), g.get("draws"), g.get("losses"), file=sys.stderr)
