// Kerala Build Studio walkthrough: desktop, phone and WebXR headset (Meta Quest browser).
// Loads model.glb + scene.json written by `kbs.py vr`. Plan (x, y) maps to world (x, height, -y).
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { VRButton } from 'three/addons/webxr/VRButton.js';

const EYE = 1.6;
const $ = (id) => document.getElementById(id);
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.setSize(innerWidth, innerHeight);
renderer.shadowMap.enabled = true;
renderer.xr.enabled = true;
renderer.xr.setReferenceSpaceType('local-floor');
document.body.appendChild(renderer.domElement);
document.body.appendChild(VRButton.createButton(renderer));

const scene = new THREE.Scene();
scene.background = new THREE.Color(0xbfdcf0);
scene.fog = new THREE.Fog(0xbfdcf0, 60, 160);
scene.add(new THREE.HemisphereLight(0xffffff, 0xb8b2a0, 1.3));
scene.add(new THREE.AmbientLight(0xffffff, 1.1));
const sun = new THREE.DirectionalLight(0xfff4e0, 1.9);
sun.position.set(18, 30, 12);
sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -30, right: 30, top: 30, bottom: -30, near: 1, far: 90 });
sun.shadow.bias = -0.0005;
scene.add(sun);

const rig = new THREE.Group();
const camera = new THREE.PerspectiveCamera(72, innerWidth / innerHeight, 0.05, 400);
camera.position.y = EYE;
camera.rotation.order = 'YXZ';
rig.add(camera);
scene.add(rig);

const st = { S: null, level: 0, doll: false, yaw: 0, pitch: 0, keys: {}, floors: [], nodes: [], layers: { E: false, P: false, H: false }, furniture: true,
  orbit: { az: 0.7, el: 0.95, dist: 30 }, move: { x: 0, y: 0 } };
const markers = { E: new THREE.Group(), P: new THREE.Group(), H: new THREE.Group() };
const labels = new THREE.Group();
Object.values(markers).forEach((g) => { g.visible = false; scene.add(g); });
labels.visible = false;
scene.add(labels);

const S = await fetch('./scene.json').then((r) => r.json());
const gltf = await new GLTFLoader().loadAsync(S.model || './model.glb').catch(() => new GLTFLoader().loadAsync('./model.glb'));
st.S = S;
scene.add(gltf.scene);
gltf.scene.traverse((o) => {
  if (!o.isMesh) return;
  o.castShadow = !/glass|ground|road/.test(o.name);
  o.receiveShadow = true;
  st.nodes.push(o);
  if (/_floor__|site_ground|_stairs__/.test(o.name)) st.floors.push(o);
});
const cx = (S.bounds[0] + S.bounds[2]) / 2, cy = (S.bounds[1] + S.bounds[3]) / 2;
sun.target.position.set(cx, 0, -cy);
sun.position.set(cx + 18, 30, -cy + 12);
scene.add(sun.target);
st.orbit.dist = Math.max(S.bounds[2] - S.bounds[0], S.bounds[3] - S.bounds[1]) * 1.5;

const elev = (id) => S.levels.find((l) => l.id === id).elevation;
const colors = { E: 0xe0a400, P: 0x1565c0, H: 0x2e7d32 };
for (const p of S.mep) {
  const m = new THREE.Mesh(new THREE.SphereGeometry(p.type === 'db' || p.type === 'oht' ? 0.14 : 0.07, 12, 8),
    new THREE.MeshBasicMaterial({ color: p.type === 's16' || p.type === 'ac_point' ? 0xc62828 : colors[p.sys] }));
  m.position.set(p.at[0], elev(p.level) + p.z, -p.at[1]);
  m.userData.level = p.level;
  markers[p.sys].add(m);
}
function label(text) {
  const c = document.createElement('canvas');
  c.width = 512; c.height = 96;
  const g = c.getContext('2d');
  g.fillStyle = 'rgba(16,21,31,.85)';
  g.fillRect(0, 0, 512, 96);
  g.fillStyle = '#fff';
  g.font = '600 44px system-ui,Arial';
  g.textAlign = 'center';
  g.textBaseline = 'middle';
  g.fillText(text.toUpperCase(), 256, 50, 490);
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), depthTest: false }));
  s.scale.set(1.9, 0.36, 1);
  return s;
}
for (const r of S.rooms) {
  const mx = r.poly.reduce((a, p) => a + p[0], 0) / r.poly.length, my = r.poly.reduce((a, p) => a + p[1], 0) / r.poly.length;
  const s = label(r.name);
  s.position.set(mx, elev(r.level) + 1.4, -my);
  s.userData.level = r.level;
  labels.add(s);
}

function inPoly(x, y, poly) {
  let c = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const [xi, yi] = poly[i], [xj, yj] = poly[j];
    if ((yi > y) !== (yj > y) && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) c = !c;
  }
  return c;
}
function roomHere() {
  const id = S.levels[st.level].id;
  return S.rooms.find((r) => r.level === id && inPoly(rig.position.x, -rig.position.z, r.poly));
}
function applyVisibility() {
  const cur = st.level;
  for (const o of st.nodes) {
    const li = S.levels.findIndex((l) => o.name.startsWith(l.id + '_'));
    let v = true;
    if (st.doll && li >= 0) v = li < cur || (li === cur && !/_ceiling__/.test(o.name));
    if (/_furniture__/.test(o.name) && !st.furniture) v = false;
    o.visible = v;
  }
  for (const k of 'EPH') {
    markers[k].visible = st.layers[k];
    markers[k].children.forEach((m) => { m.visible = !st.doll || S.levels.findIndex((l) => l.id === m.userData.level) <= cur; });
  }
  labels.visible = st.doll;
  labels.children.forEach((s) => { s.visible = s.userData.level === S.levels[cur].id; });
  $('bDoll').classList.toggle('on', st.doll);
  $('bE').classList.toggle('on', st.layers.E);
  $('bP').classList.toggle('on', st.layers.P);
  $('bH').classList.toggle('on', st.layers.H);
  $('bF').classList.toggle('on', st.furniture);
}
function setLevel(i) {
  st.level = Math.max(0, Math.min(S.levels.length - 1, i));
  const id = S.levels[st.level].id;
  if (!S.rooms.some((r) => r.level === id && inPoly(rig.position.x, -rig.position.z, r.poly))) {
    const r = S.rooms.find((q) => q.level === id && !['stair', 'terrace'].includes(q.type)) || S.rooms.find((q) => q.level === id);
    if (r) {
      rig.position.x = r.poly.reduce((a, p) => a + p[0], 0) / r.poly.length;
      rig.position.z = -r.poly.reduce((a, p) => a + p[1], 0) / r.poly.length;
    }
  }
  rig.position.y = S.levels[st.level].elevation;
  applyVisibility();
}
rig.position.set(S.spawn.x, 0, -S.spawn.y);
st.yaw = Math.PI;
setLevel(0);
$('title').textContent = S.project;
const stt = S.status || {};
$('status').textContent = stt.released ? 'APPROVED FOR CLIENT' : `PREVIEW - NOT APPROVED${stt.fail != null ? ` | KMBR: ${stt.fail} fail, ${stt.review} review` : ''}`;
$('status').className = stt.released ? 'approved' : 'preview';

$('bDoll').onclick = () => { st.doll = !st.doll; applyVisibility(); };
$('bUp').onclick = () => setLevel(st.level + 1);
$('bDown').onclick = () => setLevel(st.level - 1);
for (const k of 'EPH') $('b' + k).onclick = () => { st.layers[k] = !st.layers[k]; applyVisibility(); };
$('bF').onclick = () => { st.furniture = !st.furniture; applyVisibility(); };

// ---- desktop + touch input ----
const el = renderer.domElement;
el.addEventListener('click', () => { if (!st.doll && matchMedia('(pointer:fine)').matches) el.requestPointerLock?.(); });
addEventListener('mousemove', (e) => {
  if (document.pointerLockElement === el) look(e.movementX, e.movementY);
  else if (st.doll && e.buttons) orbit(e.movementX, e.movementY);
});
addEventListener('wheel', (e) => { st.orbit.dist = Math.max(6, Math.min(120, st.orbit.dist * (1 + Math.sign(e.deltaY) * 0.08))); });
addEventListener('keydown', (e) => { st.keys[e.code] = true; if (e.code === 'KeyF') $('bDoll').click(); if (e.code === 'PageUp') setLevel(st.level + 1); if (e.code === 'PageDown') setLevel(st.level - 1); });
addEventListener('keyup', (e) => { st.keys[e.code] = false; });
function look(dx, dy) { st.yaw -= dx * 0.0024; st.pitch = Math.max(-1.4, Math.min(1.4, st.pitch - dy * 0.0024)); }
function orbit(dx, dy) { st.orbit.az -= dx * 0.006; st.orbit.el = Math.max(0.15, Math.min(1.5, st.orbit.el + dy * 0.006)); }
const touches = new Map();
el.addEventListener('touchstart', (e) => { for (const t of e.changedTouches) touches.set(t.identifier, { x0: t.clientX, y0: t.clientY, x: t.clientX, y: t.clientY, left: t.clientX < innerWidth / 2 }); }, { passive: true });
el.addEventListener('touchmove', (e) => {
  for (const t of e.changedTouches) {
    const p = touches.get(t.identifier);
    if (!p) continue;
    const dx = t.clientX - p.x, dy = t.clientY - p.y;
    p.x = t.clientX; p.y = t.clientY;
    if (st.doll) orbit(dx, dy);
    else if (p.left) { st.move.x = Math.max(-1, Math.min(1, (p.x - p.x0) / 60)); st.move.y = Math.max(-1, Math.min(1, (p.y - p.y0) / 60)); }
    else look(dx * 1.6, dy * 1.6);
  }
}, { passive: true });
const endTouch = (e) => { for (const t of e.changedTouches) { if (touches.get(t.identifier)?.left) st.move = { x: 0, y: 0 }; touches.delete(t.identifier); } };
el.addEventListener('touchend', endTouch);
el.addEventListener('touchcancel', endTouch);

// ---- VR controllers ----
const ray = new THREE.Raycaster();
const tmpM = new THREE.Matrix4();
const ctrls = [0, 1].map((i) => {
  const c = renderer.xr.getController(i);
  c.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(), new THREE.Vector3(0, 0, -6)]), new THREE.LineBasicMaterial({ color: 0x5b46e0 })));
  c.addEventListener('selectstart', () => teleport(c));
  rig.add(c);
  return c;
});
function teleport(c) {
  tmpM.identity().extractRotation(c.matrixWorld);
  ray.ray.origin.setFromMatrixPosition(c.matrixWorld);
  ray.ray.direction.set(0, 0, -1).applyMatrix4(tmpM);
  const hit = ray.intersectObjects(st.floors.filter((f) => f.visible), false).find((h) => h.face && h.face.normal.y > 0.5);
  if (!hit) return;
  const head = new THREE.Vector3().setFromMatrixPosition(camera.matrixWorld);
  rig.position.x += hit.point.x - head.x;
  rig.position.z += hit.point.z - head.z;
  rig.position.y = hit.point.y;
  let best = 0;
  S.levels.forEach((l, i) => { if (Math.abs(l.elevation - hit.point.y) < Math.abs(S.levels[best].elevation - hit.point.y)) best = i; });
  if (best !== st.level) { st.level = best; applyVisibility(); }
}
let snapReady = true;
function vrSticks(dt) {
  const session = renderer.xr.getSession();
  if (!session) return;
  for (const src of session.inputSources) {
    const ax = src.gamepad?.axes;
    if (!ax || ax.length < 4) continue;
    if (src.handedness === 'left') {
      const dir = new THREE.Vector3();
      renderer.xr.getCamera().getWorldDirection(dir);
      dir.y = 0; dir.normalize();
      const right = new THREE.Vector3(-dir.z, 0, dir.x);
      rig.position.addScaledVector(dir, -ax[3] * 1.6 * dt).addScaledVector(right, ax[2] * 1.6 * dt);
    } else if (Math.abs(ax[2]) > 0.7) {
      if (snapReady) { rig.rotation.y -= Math.sign(ax[2]) * Math.PI / 6; snapReady = false; }
    } else snapReady = true;
  }
}

addEventListener('resize', () => { camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); renderer.setSize(innerWidth, innerHeight); });
const clock = new THREE.Clock();
let hudT = 0;
renderer.setAnimationLoop(() => {
  const dt = Math.min(clock.getDelta(), 0.1);
  if (renderer.xr.isPresenting) {
    camera.position.set(0, 0, 0);
    vrSticks(dt);
  } else if (st.doll) {
    const o = st.orbit, ty = S.levels[st.level].elevation;
    rig.rotation.set(0, 0, 0);
    camera.position.set(cx + o.dist * Math.cos(o.el) * Math.sin(o.az) - rig.position.x, ty + o.dist * Math.sin(o.el) - rig.position.y, -cy + o.dist * Math.cos(o.el) * Math.cos(o.az) - rig.position.z);
    camera.lookAt(cx, ty, -cy);
  } else {
    rig.rotation.set(0, 0, 0);
    camera.position.set(0, EYE, 0);
    camera.rotation.set(st.pitch, st.yaw, 0);
    const k = st.keys, sp = (k.ShiftLeft ? 4.5 : 2.2) * dt;
    const f = (k.KeyW || k.ArrowUp ? 1 : 0) - (k.KeyS || k.ArrowDown ? 1 : 0) - st.move.y;
    const s = (k.KeyD || k.ArrowRight ? 1 : 0) - (k.KeyA || k.ArrowLeft ? 1 : 0) + st.move.x;
    rig.position.x += (-Math.sin(st.yaw) * f + Math.cos(st.yaw) * s) * sp;
    rig.position.z += (-Math.cos(st.yaw) * f - Math.sin(st.yaw) * s) * sp;
  }
  hudT += dt;
  if (hudT > 0.3) { hudT = 0; const r = roomHere(); $('where').textContent = `${S.levels[st.level].name}${r ? ' - ' + r.name : ''}`; }
  renderer.render(scene, camera);
});
window.__kbs = { ready: true, nodes: st.nodes.length, floors: st.floors.length, markers: S.mep.length, setLevel, st };
