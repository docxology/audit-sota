/* SOTA RESEARCH · spectral swarm, adapted from the supplied WebGL study. */
(() => {
  'use strict';
  const canvas = document.getElementById("gl");
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const gl = canvas.getContext("webgl", { antialias: true, alpha: false });

  if (!gl) {
    drawStillSphere(canvas);
    return;
  }
  // The original scene parameters, without the design controls.
  const harmony = 0.5, locality = 0.4, harmonicCount = 5, morphSpeed = 0.6;
  const N = matchMedia("(max-width: 640px)").matches ? 2400 : 4000;                    // number of agents
  const NEIGHBOR_RADIUS = 0.35;      // boids perception radius
  const SEPARATION_RADIUS = 0.12;    // personal space
  const MAX_SPEED = 0.015;           // velocity limit

  // ───────────────────────────────────────────────────────────────────────────
  // STATE
  // ───────────────────────────────────────────────────────────────────────────
  let pos = new Float32Array(N * 3);
  let vel = new Float32Array(N * 3);
  let col = new Float32Array(N * 3);
  let size = new Float32Array(N);
  let phase = new Float32Array(N);

  // Trails: ring buffer of past positions
  const TRAIL_LENGTH = 12;
  let trails = new Float32Array(N * 3 * TRAIL_LENGTH);
  let trailColors = new Float32Array(N * 3 * TRAIL_LENGTH);
  let trailIdx = 0;

  // Cosmic Web: connections between nearby particles
  const MAX_WEB_CONNECTIONS = 15000;
  const WEB_RADIUS = 0.25;
  let webPositions = new Float32Array(MAX_WEB_CONNECTIONS * 6);
  let webColors = new Float32Array(MAX_WEB_CONNECTIONS * 6);
  let webCount = 0;

  let angleX = 0.3, angleY = 0;
  let zoom = 2.08;
  let dragging = false;
  let dragMoved = false;
  let lastMouse = { x: 0, y: 0 };

  let clickPulse = { active: false, origin: [0, 0, 0], strength: 0 };

  // ───────────────────────────────────────────────────────────────────────────
  // INITIALIZATION
  // ───────────────────────────────────────────────────────────────────────────
  function initAgents() {
    for (let i = 0; i < N; i++) {
      const theta = Math.random() * Math.PI * 2;
      const phi = Math.acos(2 * Math.random() - 1);
      const r = 1.0 + (Math.random() - 0.5) * 0.3;

      pos[i * 3 + 0] = r * Math.sin(phi) * Math.cos(theta);
      pos[i * 3 + 1] = r * Math.sin(phi) * Math.sin(theta);
      pos[i * 3 + 2] = r * Math.cos(phi);

      const tx = -Math.sin(theta);
      const ty = Math.cos(theta);
      vel[i * 3 + 0] = tx * 0.005 * (Math.random() + 0.5);
      vel[i * 3 + 1] = ty * 0.005 * (Math.random() + 0.5);
      vel[i * 3 + 2] = (Math.random() - 0.5) * 0.003;

      phase[i] = Math.random() * Math.PI * 2;
      size[i] = 2.5;

      for (let t = 0; t < TRAIL_LENGTH; t++) {
        const idx = (i * TRAIL_LENGTH + t) * 3;
        trails[idx + 0] = pos[i * 3 + 0];
        trails[idx + 1] = pos[i * 3 + 1];
        trails[idx + 2] = pos[i * 3 + 2];
      }
    }
  }
  initAgents();

  // ───────────────────────────────────────────────────────────────────────────
  // HARMONIC FIELD — Global Spectral Attractor
  // ───────────────────────────────────────────────────────────────────────────
  function computeHarmonics(harmonicCount) {
    const ax = [], bx = [], ay = [], by = [], az = [], bz = [];
    for (let k = 0; k < harmonicCount; k++) {
      ax[k] = bx[k] = ay[k] = by[k] = az[k] = bz[k] = 0;
    }

    for (let i = 0; i < N; i++) {
      const t = (2 * Math.PI * i) / N;
      const x = pos[i * 3], y = pos[i * 3 + 1], z = pos[i * 3 + 2];

      for (let k = 1; k <= harmonicCount; k++) {
        const c = Math.cos(k * t);
        const s = Math.sin(k * t);
        ax[k - 1] += x * c; bx[k - 1] += x * s;
        ay[k - 1] += y * c; by[k - 1] += y * s;
        az[k - 1] += z * c; bz[k - 1] += z * s;
      }
    }

    for (let k = 0; k < harmonicCount; k++) {
      ax[k] /= N; bx[k] /= N;
      ay[k] /= N; by[k] /= N;
      az[k] /= N; bz[k] /= N;
    }

    return { ax, bx, ay, by, az, bz };
  }

  function harmonicTarget(i, harm, harmonicCount, morphPhase) {
    const t = (2 * Math.PI * i) / N;
    let hx = 0, hy = 0, hz = 0;
    let energy = 0;

    for (let k = 1; k <= harmonicCount; k++) {
      const idx = k - 1;
      const c = Math.cos(k * t);
      const s = Math.sin(k * t);
      const morphMod = 1 + 0.3 * Math.sin(morphPhase + k * 0.5);

      const vx = (harm.ax[idx] * c + harm.bx[idx] * s) * morphMod;
      const vy = (harm.ay[idx] * c + harm.by[idx] * s) * morphMod;
      const vz = (harm.az[idx] * c + harm.bz[idx] * s) * morphMod;

      hx += vx;
      hy += vy;
      hz += vz;
      energy += vx * vx + vy * vy + vz * vz;
    }

    return { hx, hy, hz, energy };
  }

  // ───────────────────────────────────────────────────────────────────────────
  // BOIDS RULES — Local Self-Organization
  // ───────────────────────────────────────────────────────────────────────────
  function dist2(i, j) {
    const dx = pos[i * 3] - pos[j * 3];
    const dy = pos[i * 3 + 1] - pos[j * 3 + 1];
    const dz = pos[i * 3 + 2] - pos[j * 3 + 2];
    return dx * dx + dy * dy + dz * dz;
  }

  function computeBoidForces(i, locality) {
    let sepX = 0, sepY = 0, sepZ = 0;
    let cohX = 0, cohY = 0, cohZ = 0;
    let aliX = 0, aliY = 0, aliZ = 0;
    let neighbors = 0;

    const nr2 = NEIGHBOR_RADIUS * NEIGHBOR_RADIUS;
    const sr2 = SEPARATION_RADIUS * SEPARATION_RADIUS;
    const step = Math.max(1, Math.floor(N / 300));

    for (let j = 0; j < N; j += step) {
      if (i === j) continue;
      const d2 = dist2(i, j);

      if (d2 < nr2 && d2 > 0.0001) {
        neighbors++;
        cohX += pos[j * 3];
        cohY += pos[j * 3 + 1];
        cohZ += pos[j * 3 + 2];
        aliX += vel[j * 3];
        aliY += vel[j * 3 + 1];
        aliZ += vel[j * 3 + 2];

        if (d2 < sr2) {
          const d = Math.sqrt(d2);
          const repel = (SEPARATION_RADIUS - d) / d;
          sepX += (pos[i * 3] - pos[j * 3]) * repel;
          sepY += (pos[i * 3 + 1] - pos[j * 3 + 1]) * repel;
          sepZ += (pos[i * 3 + 2] - pos[j * 3 + 2]) * repel;
        }
      }
    }

    if (neighbors > 0) {
      cohX = (cohX / neighbors - pos[i * 3]) * 0.008 * locality;
      cohY = (cohY / neighbors - pos[i * 3 + 1]) * 0.008 * locality;
      cohZ = (cohZ / neighbors - pos[i * 3 + 2]) * 0.008 * locality;

      aliX = (aliX / neighbors - vel[i * 3]) * 0.04 * locality;
      aliY = (aliY / neighbors - vel[i * 3 + 1]) * 0.04 * locality;
      aliZ = (aliZ / neighbors - vel[i * 3 + 2]) * 0.04 * locality;
    }

    sepX *= 0.15 * locality;
    sepY *= 0.15 * locality;
    sepZ *= 0.15 * locality;

    return { sepX, sepY, sepZ, cohX, cohY, cohZ, aliX, aliY, aliZ };
  }

  // ───────────────────────────────────────────────────────────────────────────
  // LORENZ ATTRACTOR
  // ───────────────────────────────────────────────────────────────────────────
  const LORENZ_SIGMA = 10;
  const LORENZ_RHO = 28;
  const LORENZ_BETA = 8 / 3;
  const LORENZ_SCALE = 0.04;

  const lorenzPoints = [];
  {
    let lx = 1, ly = 1, lz = 1;
    const ldt = 0.005;
    for (let i = 0; i < 3000; i++) {
      const dx = LORENZ_SIGMA * (ly - lx);
      const dy = lx * (LORENZ_RHO - lz) - ly;
      const dz = lx * ly - LORENZ_BETA * lz;
      lx += dx * ldt;
      ly += dy * ldt;
      lz += dz * ldt;
      lorenzPoints.push({
        x: lx * LORENZ_SCALE,
        y: ly * LORENZ_SCALE,
        z: (lz - 25) * LORENZ_SCALE
      });
    }
  }

  function nearestLorenzPoint(x, y, z) {
    let minD2 = Infinity;
    let nearest = lorenzPoints[0];
    for (let i = 0; i < lorenzPoints.length; i += 10) {
      const p = lorenzPoints[i];
      const d2 = (x - p.x) ** 2 + (y - p.y) ** 2 + (z - p.z) ** 2;
      if (d2 < minD2) {
        minD2 = d2;
        nearest = p;
      }
    }
    return nearest;
  }

  // ───────────────────────────────────────────────────────────────────────────
  // MORPH GEOMETRIES — SPHERE → TORUS → HELIX → LORENZ → CHAOS
  // ───────────────────────────────────────────────────────────────────────────
  function getAttractorOffset(x, y, z, morphPhase, morphCycle) {
    const m = morphCycle;
    let ox = 0, oy = 0, oz = 0;

    const r = Math.sqrt(x * x + y * y + z * z) + 0.001;
    const theta = Math.atan2(y, x);
    const phi = Math.acos(Math.max(-1, Math.min(1, z / r)));

    if (m < 0.2) {
      const k = m / 0.2;
      const targetR = 1.0 + 0.1 * Math.sin(morphPhase * 2);
      const dr = (targetR - r) * 0.02 * (1 - k * 0.3);
      ox = (x / r) * dr;
      oy = (y / r) * dr;
      oz = (z / r) * dr;
    } else if (m < 0.4) {
      const k = (m - 0.2) / 0.2;
      const torusR = 1.0;
      const tubeR = 0.3 + 0.1 * Math.sin(morphPhase);
      const centerX = Math.cos(theta) * torusR;
      const centerY = Math.sin(theta) * torusR;
      const dx = x - centerX;
      const dy = y - centerY;
      const dz = z;
      const tubeDist = Math.sqrt(dx * dx + dy * dy + dz * dz) + 0.001;
      const pull = (tubeR - tubeDist) * 0.015 * k;
      ox = (dx / tubeDist) * pull;
      oy = (dy / tubeDist) * pull;
      oz = (dz / tubeDist) * pull;
    } else if (m < 0.6) {
      const k = (m - 0.4) / 0.2;
      const helixAngle = phi * 3 + morphPhase * 2;
      const helixR = 0.8;
      const helixOffset = 0.4 * Math.sin(helixAngle);
      const targetX = Math.cos(theta) * (helixR + helixOffset);
      const targetY = Math.sin(theta) * (helixR + helixOffset);
      const targetZ = z + 0.1 * Math.cos(helixAngle);
      ox = (targetX - x) * 0.01 * k;
      oy = (targetY - y) * 0.01 * k;
      oz = (targetZ - z) * 0.01 * k;
    } else if (m < 0.8) {
      const k = (m - 0.6) / 0.2;
      const target = nearestLorenzPoint(x, y, z);
      ox = (target.x - x) * 0.008 * k;
      oy = (target.y - y) * 0.008 * k;
      oz = (target.z - z) * 0.008 * k;
    } else {
      const k = (m - 0.8) / 0.2;
      const wave1 = Math.sin(r * 5 + morphPhase * 3);
      const wave2 = Math.sin(theta * 3 + morphPhase * 2);
      const wave3 = Math.sin(phi * 4 - morphPhase);
      const chaos = (wave1 + wave2 + wave3) * 0.02 * k;
      ox = (x / r) * chaos;
      oy = (y / r) * chaos;
      oz = (z / r) * chaos;
      const burst = Math.sin(morphPhase * 4) * 0.01 * k;
      ox -= (x / r) * burst;
      oy -= (y / r) * burst;
      oz -= (z / r) * burst;
    }

    return { ox, oy, oz };
  }

  // ───────────────────────────────────────────────────────────────────────────
  // MAIN UPDATE
  // ───────────────────────────────────────────────────────────────────────────
  function update(dt, time) {
    const morphPhase = time * morphSpeed;
    const morphCycle = (morphPhase * 0.1) % 1;
    const harm = computeHarmonics(harmonicCount);

    for (let i = 0; i < N; i++) {
      const x = pos[i * 3], y = pos[i * 3 + 1], z = pos[i * 3 + 2];

      const boid = computeBoidForces(i, locality);
      const { hx, hy, hz, energy } = harmonicTarget(i, harm, harmonicCount, morphPhase);

      const harmForceX = (hx - x) * 0.008 * harmony;
      const harmForceY = (hy - y) * 0.008 * harmony;
      const harmForceZ = (hz - z) * 0.008 * harmony;

      const morph = getAttractorOffset(x, y, z, morphPhase, morphCycle);

      vel[i * 3 + 0] += boid.sepX + boid.cohX + boid.aliX + harmForceX + morph.ox;
      vel[i * 3 + 1] += boid.sepY + boid.cohY + boid.aliY + harmForceY + morph.oy;
      vel[i * 3 + 2] += boid.sepZ + boid.cohZ + boid.aliZ + harmForceZ + morph.oz;

      if (clickPulse.active) {
        const dx = x - clickPulse.origin[0];
        const dy = y - clickPulse.origin[1];
        const dz = z - clickPulse.origin[2];
        const d = Math.sqrt(dx * dx + dy * dy + dz * dz) + 0.01;
        const force = clickPulse.strength * 0.02 / (d * d);
        vel[i * 3 + 0] += (dx / d) * force;
        vel[i * 3 + 1] += (dy / d) * force;
        vel[i * 3 + 2] += (dz / d) * force;
      }

      vel[i * 3 + 0] *= 0.98;
      vel[i * 3 + 1] *= 0.98;
      vel[i * 3 + 2] *= 0.98;

      const speed = Math.sqrt(vel[i * 3] ** 2 + vel[i * 3 + 1] ** 2 + vel[i * 3 + 2] ** 2);
      if (speed > MAX_SPEED) {
        vel[i * 3 + 0] = (vel[i * 3 + 0] / speed) * MAX_SPEED;
        vel[i * 3 + 1] = (vel[i * 3 + 1] / speed) * MAX_SPEED;
        vel[i * 3 + 2] = (vel[i * 3 + 2] / speed) * MAX_SPEED;
      }

      pos[i * 3 + 0] += vel[i * 3 + 0] * dt;
      pos[i * 3 + 1] += vel[i * 3 + 1] * dt;
      pos[i * 3 + 2] += vel[i * 3 + 2] * dt;

      phase[i] += 0.02;

      const e = Math.min(energy * 0.5, 1);
      const shimmer = Math.sin(phase[i]) * 0.1 + 0.9;
      const brightness = (0.3 + e * 0.7) * shimmer;

      col[i * 3 + 0] = brightness * 0.9;
      col[i * 3 + 1] = brightness * 0.95;
      col[i * 3 + 2] = brightness * 1.0;

      const spd = Math.sqrt(vel[i * 3] ** 2 + vel[i * 3 + 1] ** 2 + vel[i * 3 + 2] ** 2);
      size[i] = 2.0 + e * 3.0 + spd * 30 + Math.sin(phase[i] * 2) * 0.5;
    }

    // Update trails ring buffer
    trailIdx = (trailIdx + 1) % TRAIL_LENGTH;
    for (let i = 0; i < N; i++) {
      const base = (i * TRAIL_LENGTH + trailIdx) * 3;
      trails[base + 0] = pos[i * 3 + 0];
      trails[base + 1] = pos[i * 3 + 1];
      trails[base + 2] = pos[i * 3 + 2];

      for (let t = 0; t < TRAIL_LENGTH; t++) {
        const age = (TRAIL_LENGTH + trailIdx - t) % TRAIL_LENGTH;
        const fade = 1 - age / TRAIL_LENGTH;
        const idx = (i * TRAIL_LENGTH + t) * 3;
        trailColors[idx + 0] = col[i * 3 + 0] * fade * 0.5;
        trailColors[idx + 1] = col[i * 3 + 1] * fade * 0.5;
        trailColors[idx + 2] = col[i * 3 + 2] * fade * 0.5;
      }
    }

    // Cosmic Web connections
    webCount = 0;
    const webR2 = WEB_RADIUS * WEB_RADIUS;
    const sampleStep = Math.max(1, Math.floor(N / 800));

    for (let i = 0; i < N && webCount < MAX_WEB_CONNECTIONS; i += sampleStep) {
      const x1 = pos[i * 3], y1 = pos[i * 3 + 1], z1 = pos[i * 3 + 2];
      for (let j = i + sampleStep; j < N && webCount < MAX_WEB_CONNECTIONS; j += sampleStep) {
        const x2 = pos[j * 3], y2 = pos[j * 3 + 1], z2 = pos[j * 3 + 2];
        const dx = x2 - x1;
        const dy = y2 - y1;
        const dz = z2 - z1;
        const d2 = dx * dx + dy * dy + dz * dz;

        if (d2 < webR2 && d2 > 0.001) {
          const d = Math.sqrt(d2);
          const alpha = 1 - d / WEB_RADIUS;
          const vi = webCount * 6;

          webPositions[vi + 0] = x1;
          webPositions[vi + 1] = y1;
          webPositions[vi + 2] = z1;
          webPositions[vi + 3] = x2;
          webPositions[vi + 4] = y2;
          webPositions[vi + 5] = z2;

          webColors[vi + 0] = col[i * 3 + 0] * alpha * 0.6;
          webColors[vi + 1] = col[i * 3 + 1] * alpha * 0.6;
          webColors[vi + 2] = col[i * 3 + 2] * alpha * 0.6;
          webColors[vi + 3] = col[j * 3 + 0] * alpha * 0.6;
          webColors[vi + 4] = col[j * 3 + 1] * alpha * 0.6;
          webColors[vi + 5] = col[j * 3 + 2] * alpha * 0.6;

          webCount++;
        }
      }
    }

    if (clickPulse.active) {
      clickPulse.strength *= 0.95;
      if (clickPulse.strength < 0.01) clickPulse.active = false;
    }
  }

  // ───────────────────────────────────────────────────────────────────────────
  // WEBGL SHADERS & PROGRAMS
  // ───────────────────────────────────────────────────────────────────────────
  const vsPoints = `
    attribute vec3 aPos;
    attribute vec3 aCol;
    attribute float aSize;
    uniform mat4 uMVP;
    uniform float uDensity;
    varying vec3 vCol;
    void main() {
      vCol = aCol;
      gl_PointSize = aSize * uDensity;
      gl_Position = uMVP * vec4(aPos, 1.0);
    }
  `;

  const fsPoints = `
    precision mediump float;
    varying vec3 vCol;
    void main() {
      vec2 c = gl_PointCoord - vec2(0.5);
      float d = length(c);
      if (d > 0.5) discard;
      float alpha = (1.0 - smoothstep(0.1, 0.5, d));
      float glow = exp(-d * 3.0) * 0.5;
      gl_FragColor = vec4(vCol * (alpha + glow), alpha);
    }
  `;

  const vsTrails = `
    attribute vec3 aPos;
    attribute vec3 aCol;
    uniform mat4 uMVP;
    varying vec3 vCol;
    void main() {
      vCol = aCol;
      gl_Position = uMVP * vec4(aPos, 1.0);
    }
  `;

  const fsTrails = `
    precision mediump float;
    varying vec3 vCol;
    void main() {
      gl_FragColor = vec4(vCol, 0.4);
    }
  `;

  const vsWeb = `
    attribute vec3 aPos;
    attribute vec3 aCol;
    uniform mat4 uMVP;
    varying vec3 vCol;
    void main() {
      vCol = aCol;
      gl_Position = uMVP * vec4(aPos, 1.0);
    }
  `;

  const fsWeb = `
    precision mediump float;
    varying vec3 vCol;
    void main() {
      gl_FragColor = vec4(vCol, 0.3);
    }
  `;

  function createShader(type, source) {
    const shader = gl.createShader(type);
    gl.shaderSource(shader, source);
    gl.compileShader(shader);
    if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(shader));
    return shader;
  }

  function createProgram(vs, fs) {
    const prog = gl.createProgram();
    gl.attachShader(prog, createShader(gl.VERTEX_SHADER, vs));
    gl.attachShader(prog, createShader(gl.FRAGMENT_SHADER, fs));
    gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(prog));
    return prog;
  }

  const progPoints = createProgram(vsPoints, fsPoints);
  const pPos = gl.getAttribLocation(progPoints, "aPos");
  const pCol = gl.getAttribLocation(progPoints, "aCol");
  const pSize = gl.getAttribLocation(progPoints, "aSize");
  const pMVP = gl.getUniformLocation(progPoints, "uMVP");

  const progTrails = createProgram(vsTrails, fsTrails);
  const tPos = gl.getAttribLocation(progTrails, "aPos");
  const tCol = gl.getAttribLocation(progTrails, "aCol");
  const tMVP = gl.getUniformLocation(progTrails, "uMVP");

  const progWeb = createProgram(vsWeb, fsWeb);
  const wPos = gl.getAttribLocation(progWeb, "aPos");
  const wCol = gl.getAttribLocation(progWeb, "aCol");
  const wMVP = gl.getUniformLocation(progWeb, "uMVP");

  const posBuffer = gl.createBuffer();
  const colBuffer = gl.createBuffer();
  const sizeBuffer = gl.createBuffer();
  const trailPosBuffer = gl.createBuffer();
  const trailColBuffer = gl.createBuffer();
  const webPosBuffer = gl.createBuffer();
  const webColBuffer = gl.createBuffer();

  gl.enable(gl.BLEND);
  gl.blendFunc(gl.SRC_ALPHA, gl.ONE);

  // ───────────────────────────────────────────────────────────────────────────
  // MATRIX MATH
  // ───────────────────────────────────────────────────────────────────────────
  function identity() {
    const m = new Float32Array(16);
    m[0] = m[5] = m[10] = m[15] = 1;
    return m;
  }

  function multiply(a, b) {
    const r = new Float32Array(16);
    for (let i = 0; i < 4; i++) {
      for (let j = 0; j < 4; j++) {
        r[i * 4 + j] =
          a[i * 4] * b[j] +
          a[i * 4 + 1] * b[j + 4] +
          a[i * 4 + 2] * b[j + 8] +
          a[i * 4 + 3] * b[j + 12];
      }
    }
    return r;
  }

  function rotateX(a) {
    const c = Math.cos(a), s = Math.sin(a);
    return new Float32Array([
      1, 0, 0, 0,
      0, c, -s, 0,
      0, s, c, 0,
      0, 0, 0, 1
    ]);
  }

  function rotateY(a) {
    const c = Math.cos(a), s = Math.sin(a);
    return new Float32Array([
      c, 0, s, 0,
      0, 1, 0, 0,
      -s, 0, c, 0,
      0, 0, 0, 1
    ]);
  }

  function scale(s) {
    return new Float32Array([
      s, 0, 0, 0,
      0, s, 0, 0,
      0, 0, s, 0,
      0, 0, 0, 1
    ]);
  }

  // ───────────────────────────────────────────────────────────────────────────
  // RESIZE
  // ───────────────────────────────────────────────────────────────────────────
  // On a phone the canvas can finish layout after the window resize event.
  // Keep the drawing buffer tied to its displayed box in both renderers.
  function watchCanvas(target, redraw) {
    let lastWidth, lastHeight, lastDensity;
    function sync() {
      const {width, height} = target.getBoundingClientRect();
      if (!width || !height) return;
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const w = Math.max(1, Math.round(width * dpr));
      const h = Math.max(1, Math.round(height * dpr));
      if (width === lastWidth && height === lastHeight && dpr === lastDensity &&
          target.width === w && target.height === h) return;
      lastWidth = width;
      lastHeight = height;
      lastDensity = dpr;
      if (target.width !== w) target.width = w;
      if (target.height !== h) target.height = h;
      redraw(width / height, dpr);
    }
    if (typeof ResizeObserver !== 'undefined') new ResizeObserver(sync).observe(target);
    window.addEventListener('resize', sync);
    window.visualViewport?.addEventListener('resize', sync);
    window.addEventListener('pageshow', sync);
    sync();
  }

  // ───────────────────────────────────────────────────────────────────────────
  // INTERACTION (Mouse + Touch)
  // ───────────────────────────────────────────────────────────────────────────
  canvas.addEventListener("pointerdown", e => {
    dragging = true;
    dragMoved = false;
    lastMouse = { x: e.clientX, y: e.clientY };
    canvas.setPointerCapture(e.pointerId);
  });

  canvas.addEventListener("pointermove", e => {
    if (!dragging) return;
    const dx = e.clientX - lastMouse.x;
    const dy = e.clientY - lastMouse.y;
    if (Math.abs(dx) + Math.abs(dy) > 2) dragMoved = true;
    angleY += dx * 0.005;
    angleX += dy * 0.005;
    lastMouse = { x: e.clientX, y: e.clientY };
  });

  function endDrag() {
    dragging = false;
  }
  canvas.addEventListener("pointerup", e => {
    if (!dragMoved && !reduced.matches) {
      const rect = canvas.getBoundingClientRect();
      const nx = (e.clientX - rect.left) / rect.width * 2 - 1;
      const ny = -(e.clientY - rect.top) / rect.height * 2 + 1;
      clickPulse = {
        active: true,
        origin: [nx * 1.5, ny * 1.5, 0],
        strength: 1.0
      };
    }
    endDrag();
  });
  canvas.addEventListener("pointercancel", endDrag);

  canvas.addEventListener("wheel", e => {
    zoom *= e.deltaY > 0 ? 1.1 : 0.9;
    zoom = Math.max(0.5, Math.min(8, zoom));
    e.preventDefault();
  }, { passive: false });

  // ───────────────────────────────────────────────────────────────────────────
  // RENDER LOOP
  // ───────────────────────────────────────────────────────────────────────────
  let lastTime = performance.now();
  let elapsed = 0, frameId;
  function schedule() {
    cancelAnimationFrame(frameId);
    frameId = requestAnimationFrame(render);
  }
  reduced.addEventListener('change', schedule);
  let aspect = 1;
  watchCanvas(canvas, (ratio, dpr) => {
    aspect = ratio;
    gl.useProgram(progPoints);
    gl.uniform1f(gl.getUniformLocation(progPoints, 'uDensity'), dpr);
    gl.viewport(0, 0, gl.drawingBufferWidth, gl.drawingBufferHeight);
    schedule();
  });
  canvas.addEventListener('pointermove', () => { if (dragging && reduced.matches) schedule(); });
  canvas.addEventListener('wheel', () => { if (reduced.matches) schedule(); }, { passive: true });

  function render() {
    const now = performance.now();
    const dt = Math.min((now - lastTime) * 0.06, 2);
    lastTime = now;

    elapsed += dt / 60;
    if (!reduced.matches || !trailIdx) update(reduced.matches ? 0 : dt, elapsed);

    if (!dragging && !reduced.matches) {
      angleY += 0.001 * dt;
    }

    const s = Math.min(1, 1.42 * aspect) / zoom;

    let mvp = identity();
    mvp = multiply(mvp, rotateX(angleX));
    mvp = multiply(mvp, rotateY(angleY));
    mvp = multiply(mvp, scale(s));
    // Scale the whole projected x coordinate, also when the swarm is rotated.
    for (let i = 0; i < 16; i += 4) mvp[i] /= aspect;

    gl.clearColor(0.012, 0.012, 0.02, 1);
    gl.clear(gl.COLOR_BUFFER_BIT);

    // 1. Cosmic Web
    if (webCount > 0) {
      gl.useProgram(progWeb);
      gl.uniformMatrix4fv(wMVP, false, mvp);

      gl.bindBuffer(gl.ARRAY_BUFFER, webPosBuffer);
      gl.bufferData(gl.ARRAY_BUFFER, webPositions.subarray(0, webCount * 6), gl.DYNAMIC_DRAW);
      gl.enableVertexAttribArray(wPos);
      gl.vertexAttribPointer(wPos, 3, gl.FLOAT, false, 0, 0);

      gl.bindBuffer(gl.ARRAY_BUFFER, webColBuffer);
      gl.bufferData(gl.ARRAY_BUFFER, webColors.subarray(0, webCount * 6), gl.DYNAMIC_DRAW);
      gl.enableVertexAttribArray(wCol);
      gl.vertexAttribPointer(wCol, 3, gl.FLOAT, false, 0, 0);

      gl.drawArrays(gl.LINES, 0, webCount * 2);
    }

    // 2. Trails
    gl.useProgram(progTrails);
    gl.uniformMatrix4fv(tMVP, false, mvp);

    gl.bindBuffer(gl.ARRAY_BUFFER, trailPosBuffer);
    gl.bufferData(gl.ARRAY_BUFFER, trails, gl.DYNAMIC_DRAW);
    gl.enableVertexAttribArray(tPos);
    gl.vertexAttribPointer(tPos, 3, gl.FLOAT, false, 0, 0);

    gl.bindBuffer(gl.ARRAY_BUFFER, trailColBuffer);
    gl.bufferData(gl.ARRAY_BUFFER, trailColors, gl.DYNAMIC_DRAW);
    gl.enableVertexAttribArray(tCol);
    gl.vertexAttribPointer(tCol, 3, gl.FLOAT, false, 0, 0);

    for (let i = 0; i < N; i += 8) {
      gl.drawArrays(gl.LINE_STRIP, i * TRAIL_LENGTH, TRAIL_LENGTH);
    }

    // 3. Points
    gl.useProgram(progPoints);
    gl.uniformMatrix4fv(pMVP, false, mvp);

    gl.bindBuffer(gl.ARRAY_BUFFER, posBuffer);
    gl.bufferData(gl.ARRAY_BUFFER, pos, gl.DYNAMIC_DRAW);
    gl.enableVertexAttribArray(pPos);
    gl.vertexAttribPointer(pPos, 3, gl.FLOAT, false, 0, 0);

    gl.bindBuffer(gl.ARRAY_BUFFER, colBuffer);
    gl.bufferData(gl.ARRAY_BUFFER, col, gl.DYNAMIC_DRAW);
    gl.enableVertexAttribArray(pCol);
    gl.vertexAttribPointer(pCol, 3, gl.FLOAT, false, 0, 0);

    gl.bindBuffer(gl.ARRAY_BUFFER, sizeBuffer);
    gl.bufferData(gl.ARRAY_BUFFER, size, gl.DYNAMIC_DRAW);
    gl.enableVertexAttribArray(pSize);
    gl.vertexAttribPointer(pSize, 1, gl.FLOAT, false, 0, 0);

    gl.drawArrays(gl.POINTS, 0, N);

    if (!reduced.matches) schedule();
  }

  // A static projection for browsers that do not provide WebGL.
  function drawStillSphere(target) {
    const ctx = target.getContext('2d');
    if (!ctx) return;
    target.classList.add('still');
    watchCanvas(target, (_, dpr) => {
      const {width: w, height: h} = target;
      ctx.clearRect(0, 0, w, h);
      const r = Math.min(h * 0.235, w * 0.34);
      ctx.fillStyle = '#e1ecff';
      for (let i = 0; i < 3700; ++i) {
        const theta = i * 2.399963;
        const d = r * Math.sqrt(1 - (i / 1850 - 1) ** 2) * (1 + 0.09 * Math.sin(i * 42));
        const size = (0.55 + 0.65 * Math.cos(i * 7) ** 2) * dpr;
        ctx.globalAlpha = 0.22 + Math.sin(i) ** 8 * 0.7;
        ctx.fillRect(w / 2 + Math.cos(theta) * d, h / 2 + Math.sin(theta) * d, size, size);
      }
    });
  }
})();
