def intersects(
    ax: float,
    ay: float,
    aw: int,
    ah: int,
    bx: float,
    by: float,
    bw: int,
    bh: int,
) -> bool:
    return ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by
