STAMP_DEFAULT = 0.036

def tiers_from_p1(p1: float):
    p1r = round(p1, 2)
    if p1r == 2.35:
        return 3.1, 3.6
    if p1r == 2.5:
        return 3.25, 3.75
    if p1r == 2.6:
        return 3.35, 4.0
    if p1r == 3.0:
        return 4.0, 5.0
    if p1r == 4.0:
        return 5.0, 7.0
    # fallback
    p2 = p1 + 0.75
    p3 = p2 + 0.5
    return p2, p3

def price_no_fee(q: float, p1: float, p2: float, p3: float, stamp: float = STAMP_DEFAULT) -> float:
    # احسب قيمة الاستهلاك بدون الرسم الشهري، مع الدمغة فقط
    t1, t2, t3 = p1 + stamp, p2 + stamp, p3 + stamp
    if q <= 30.0:
        v = q * t1
    elif q <= 60.0:
        v = 30.0 * t1 + (q - 30.0) * t2
    else:
        v = 30.0 * t1 + 30.0 * t2 + (q - 60.0) * t3
    return round(v, 3)

def compute_values(
    b2: float, c2: float, d2: float, e2: float,
    b3: float, c3: float, d3: float, e3: float,
    topup1: float = 0.0, topup2: float = 0.0,
    p1: float = 2.5, stamp: float = STAMP_DEFAULT
):
    # ارجع F6,F8,F9,F10,F11 (ونعرض F8/F9 في الواجهة)
    p2, p3 = tiers_from_p1(p1)

    # F6 = E2 + (C7 + C8)
    f6 = round((e2 or 0.0) + (topup1 or 0.0) + (topup2 or 0.0), 3)

    # F10 = قيمة D2 بدون رسوم
    f10 = price_no_fee(d2 or 0.0, p1, p2, p3, stamp)

    # F11 = قيمة D3 بدون رسوم
    f11 = price_no_fee(d3 or 0.0, p1, p2, p3, stamp)

    # F8 = B3 - D3 - B2 + D2
    f8 = (b3 or 0.0) - (d3 or 0.0) - (b2 or 0.0) + (d2 or 0.0)
    if f8 < 0: f8 = 0.0
    f8 = round(f8, 1)

    # F9 = (F6 + F10) - (E3 + F11)
    f9 = (f6 + f10) - ((e3 or 0.0) + f11)
    f9 = round(f9, 3)

    return dict(F6=f6, F10=f10, F11=f11, F8=f8, F9=f9)
