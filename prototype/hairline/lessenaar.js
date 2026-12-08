/**
 * Lessenaar: an orchestra music stand with an open score. Moving the pointer
 * across the desk turns the pages, right to left, one leaf per step of the
 * hand, staggered outwards from the leaf that changes. At rest one leaf hangs
 * mid-turn. The slider is the stagger, in ms.
 *
 * The pattern: discrete items (which leaf is turned), tweens on the 700ms
 * curve, and a hit test against the desk's resting plane, which never moves.
 */
const {
  Cam, circ, clamp, facing, fillet, fit, hull, open, poly, prism, proj, put, rad, ringAt, rrect, seg, solid,
  tdone, tset, tval, tween, disposer, mk, pointer, register,
} = HL;

const N = 8, DW = 150, DH = 104, T = 24, Z0 = 92, PW = 64, PH = 90, PV = 8, W0 = 1.4;
const REST_A = 3, MID = 98, STEP = 1.6, LIP = 7, LIPH = 4, TH = 1.8;
const sT = Math.sin(rad(T)), cT = Math.cos(rad(T));

/** Desk-local (u along the desk, v up the desk, w out of its face) to world. */
const L = (u, v, w) => [u, -v * sT + w * cT, Z0 + v * cT + w * sT];
/** A leaf's angle about the spine: flat right at 0, flat left at 180, stacked so the top leaf lies highest. */
const right = (i) => 2 + (N - 1 - i) * STEP, left = (i) => 178 - i * STEP;
const restAngle = (i) => (i < REST_A ? left(i) : i === REST_A ? MID : right(i));
const OUTLINE = fillet([[0, 0], [PW, 0], [PW, PH], [0, PH]], [0.6, 2.6, 2.6, 0.6]);

function mount({ stage, svg, read }, value) {
  const bag = disposer();
  let stag = value;

  const C = Cam(45, 0.5, 1.34);
  const yc = -30 * sT - 3 * cT;
  fit(C, [
    L(-DW / 2, 0, 0), L(DW / 2, 0, 0), L(-DW / 2, DH, 0), L(DW / 2, DH, 0), L(0, PV + PH, PW),
    L(DW / 2, 0, LIP), [42, yc, 0], [-21, yc + 36, 0], [-21, yc - 36, 0],
  ], 200, 160);
  const P = proj(C), front = facing(C), D = (u, v, w) => P(...L(u, v, w));
  const g = mk("g", {}, svg);

  // the tripod: three legs from a hub, then the column up to the back of the desk
  const hub = [0, yc, 16];
  const legs = [0, 120, 240].map((a) => seg(P(...hub), P(42 * Math.cos(rad(a)), yc + 42 * Math.sin(rad(a)), 0))).join("");
  mk("path", { d: legs, class: "nf sil" }, g);
  const ring = circ(2.6, 14).map((q) => ({ ...q, v: q.v + yc })), inner = circ(1.6, 14).map((q) => ({ ...q, v: q.v + yc }));
  put(solid(g), prism(P, front, ring, inner, 14, L(0, 30, -TH)[2]));
  const hubRing = circ(5, 14).map((q) => ({ ...q, v: q.v + yc })), hubIn = circ(4, 14).map((q) => ({ ...q, v: q.v + yc }));
  put(solid(g), prism(P, front, hubRing, hubIn, 12, 19));

  // the desk: a tilted plate with its thickness as a second outline
  const desk = rrect(-DW / 2, 0, DW / 2, DH, 4, 6);
  mk("path", { d: poly(desk.map((q) => D(q.u, q.v, -TH))), class: "lo" }, g);
  mk("path", { d: poly(desk.map((q) => D(q.u, q.v, 0))), class: "sil" }, g);
  mk("path", { d: poly(rrect(-DW / 2 + 3, 3, DW / 2 - 3, DH - 3, 2, 6).map((q) => D(q.u, q.v, 0))), class: "nf lo" }, g);

  // the leaves, each its own group so the paint order can follow the turn
  const pages = mk("g", {}, g);
  const leaves = [], layers = [];
  for (let i = 0; i < N; i++) {
    const grp = mk("g", {}, pages);
    const face = mk("path", { class: "sil" }, grp), staves = mk("path", { class: "nf lo" }, grp);
    leaves.push({ grp, face, staves, a: tween(restAngle(i)), last: NaN, h: 0 });
    layers.push(leaves[i]);
  }

  // the lip the score stands on, in front of the leaves' feet
  const lipRing = rrect(-DW / 2, 0, DW / 2, LIP, 2.4, 6);
  const lipAt = (v) => lipRing.map((q) => D(q.u, v, q.v));
  // it sorts with the leaves: above the ones lying flat, below a leaf that stands up
  const lipG = solid(pages);
  layers.push({ grp: lipG.g, h: 16 });
  put(lipG, { sil: poly(hull(lipAt(0).concat(lipAt(LIPH)))), crease: open(rrect(-DW / 2 + 1.2, 1.2, DW / 2 - 1.2, LIP - 1.2, 1.4, 6).map((q) => D(q.u, LIPH, q.v))) });

  /** Leaf i at angle phi: its outline and its two staves, five lines each. */
  function draw(i, phi) {
    const c = Math.cos(rad(phi)), s = Math.sin(rad(phi)), w = (x, v) => D(x * c, PV + v, W0 + x * s);
    const lf = leaves[i];
    lf.face.setAttribute("d", poly(OUTLINE.map(([x, v]) => w(x, v))));
    let d = "";
    for (const top of [PH - 14, PH - 40, PH - 66]) for (let k = 0; k < 5; k++) d += seg(w(7, top - k * 3.4), w(PW - 6, top - k * 3.4));
    lf.staves.setAttribute("d", d);
    lf.h = Math.min(phi, 180 - phi);
  }

  /** Paint order: the leaf standing highest off the desk goes last, the lip among them. Groups move; nothing is redrawn. */
  function order() {
    const sorted = layers.slice().sort((p, q) => p.h - q.h);
    sorted.forEach((lf, k) => { if (pages.children[k] !== lf.grp) pages.appendChild(lf.grp); });
  }

  const B = register(stage, (_dt, now) => {
    let moving = false;
    leaves.forEach((lf, i) => {
      const phi = tval(lf.a, now);
      if (phi !== lf.last) { draw(i, phi); lf.last = phi; }
      if (!tdone(lf.a, now)) moving = true;
    });
    order();
    return moving;
  });
  bag.add(B.unregister);

  // hit: the pointer in the desk's resting plane, as (u, v); the desk never moves
  const o = D(0, 0, 0), eu = D(1, 0, 0), ev = D(0, 1, 0);
  const ex = [eu[0] - o[0], eu[1] - o[1]], ey = [ev[0] - o[0], ev[1] - o[1]], det = ex[0] * ey[1] - ex[1] * ey[0];
  function hit([x, y]) {
    const qx = x - o[0], qy = y - o[1];
    const u = (qx * ey[1] - qy * ey[0]) / det, v = (ex[0] * qy - ex[1] * qx) / det;
    if (Math.abs(u) > DW / 2 + 10 || v < -12 || v > DH + 12) return -1;
    return clamp(Math.round(((PW - clamp(u, -PW, PW)) / (2 * PW)) * N), 0, N);
  }

  let act = -2;
  /** Turns the first a leaves (a = -1 returns to rest). The bright edge is the leaf last turned. */
  function setTurned(a) {
    if (a === act) return;
    const now = performance.now(), from = a < 0 ? REST_A : a;
    act = a;
    leaves.forEach((lf, i) => {
      tset(lf.a, a < 0 ? restAngle(i) : i < a ? left(i) : right(i), now, Math.abs(i - from) * stag);
      lf.face.classList.toggle("hi", a < 0 ? i === REST_A : i === Math.max(a - 1, 0));
    });
    read.textContent = a < 0 ? "rest" : a === 0 ? "p 1" : `p ${2 * a}·${2 * a + 1}`;
    B.wake();
  }

  setTurned(-1);
  bag.add(pointer(stage, { move: (p) => setTurned(hit(p)), leave: () => setTurned(-1) }));
  bag.add(() => svg.replaceChildren());

  return {
    set: (v) => { stag = v; },
    destroy: bag.dispose,
  };
}

hairline({
  name: "lessenaar",
  means: "A music stand with an open score: sweep across the desk and the pages turn after your hand, one leaf at a time.",
  rules: [1, 2, 5, 6],
  range: [0, 45, 90],
  tour: [[248, 146], [180, 111], [146, 94], null],
  mount,
});
