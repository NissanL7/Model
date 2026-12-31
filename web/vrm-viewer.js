// vrm-viewer.js — three-vrm based in-browser VRM preview for the asset gallery.
// Loaded dynamically (only when a .vrm is opened) so the rest of the gallery keeps
// working even if this CDN module fails to load.
import * as THREE from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { VRMLoaderPlugin, VRMUtils } from "@pixiv/three-vrm";
import { KTX2Loader } from "three/addons/loaders/KTX2Loader.js";
import { MeshoptDecoder } from "three/addons/libs/meshopt_decoder.module.js";

// three.js addons (KTX2 wasm decoder, meshopt) are served from the three CDN; keep
// them pinned to the same version as the import map. Protocol-relative so it works on
// both the http preview and the https production site.
const THREE_CDN = "//cdn.jsdelivr.net/npm/three@0.188.0/";

let renderer, scene, camera, controls, clock, loader;
let vrm = null;
let rafId = 0;
let canvasEl = null;
let resizeObs = null;

async function ensureScene(canvas) {
  if (renderer) return;
  canvasEl = canvas;
  // Create the loader SYNCHRONOUSLY, before any await, so `loader` is always defined
  // the moment ensureScene runs (the render loop and loadVRM rely on it).
  loader = new GLTFLoader();
  renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  // three r181+ requires awaiting renderer.init() so the WebGL context/extensions are
  // ready before KTX2 detectSupport() runs; otherwise KTX2 textures decode as garbage.
  await renderer.init();
  // KTX2 (KHR_texture_basisu) texture decoding needs WebGL2; if the context is WebGL1
  // only, the textures can't be transcoded. three's WebGLRenderer prefers WebGL2.
  if (!renderer.capabilities.isWebGL2) {
    console.warn("WebGL2 not available — KTX2 textures in this .vrm may not decode.");
  }

  scene = new THREE.Scene();
  camera = new THREE.PerspectiveCamera(45, 1, 0.01, 200);
  camera.position.set(0, 1.2, 2.6);

  scene.add(new THREE.HemisphereLight(0xffffff, 0x445566, 1.3));
  const key = new THREE.DirectionalLight(0xffffff, 1.6);
  key.position.set(2, 4, 3);
  scene.add(key);
  const fill = new THREE.DirectionalLight(0xbfd4ff, 0.6);
  fill.position.set(-3, 2, -2);
  scene.add(fill);

  controls = new OrbitControls(camera, canvas);
  controls.target.set(0, 1, 0);
  controls.enableDamping = true;
  controls.dampingFactor = 0.08;

  clock = new THREE.Clock();

  // .vrm files commonly use KTX2-compressed textures (KHR_texture_basisu) + meshopt
  // geometry, so the GLTFLoader needs a KTX2Loader + MeshoptDecoder wired up before
  // parsing. The transcoder (basis_transcoder.wasm) is loaded asynchronously, so it
  // must be initialised before the model parses or textures come out garbled.
  const ktx2 = new KTX2Loader()
    .setTranscoderPath(THREE_CDN + "examples/jsm/libs/basis/")
    .detectSupport(renderer);
  loader.setKTX2Loader(ktx2);
  loader.setMeshoptDecoder(MeshoptDecoder);
  loader.register((parser) => new VRMLoaderPlugin(parser));
  await ktx2.init();

  resizeObs = new ResizeObserver(resize);
  resizeObs.observe(canvas);
}

function resize() {
  if (!renderer || !canvasEl) return;
  const w = canvasEl.clientWidth || 1;
  const h = canvasEl.clientHeight || 1;
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
}

function fitCamera() {
  if (!vrm) return;
  const box = new THREE.Box3().setFromObject(vrm.scene);
  const size = box.getSize(new THREE.Vector3());
  const center = box.getCenter(new THREE.Vector3());
  const maxDim = Math.max(size.x, size.y, size.z, 0.1);
  const fitDist = maxDim / (2 * Math.tan((camera.fov * Math.PI) / 360));
  camera.position.set(center.x, center.y, center.z + fitDist * 1.7);
  controls.target.copy(center);
  controls.update();
}

function animate() {
  rafId = requestAnimationFrame(animate);
  if (!renderer || !scene || !camera || !controls) return;
  const delta = clock.getDelta();
  if (vrm) vrm.update(delta);
  controls.update();
  renderer.render(scene, camera);
}

/** Load and display a VRM from a URL. Returns the vrm object. */
export async function loadVRM(url) {
  const canvas = document.getElementById("vrm-canvas");
  await ensureScene(canvas);
  resize();
  if (!rafId) animate();

  // dispose any previous model
  if (vrm) {
    scene.remove(vrm.scene);
    VRMUtils.deepDispose(vrm.scene);
    vrm = null;
  }

  const gltf = await loader.loadAsync(url);
  vrm = gltf.userData.vrm;
  scene.add(vrm.scene);
  fitCamera();
  return vrm;
}

/** Stop the render loop and free the current model (call when the modal closes). */
export function disposeVRM() {
  cancelAnimationFrame(rafId);
  rafId = 0;
  if (vrm && scene) {
    scene.remove(vrm.scene);
    VRMUtils.deepDispose(vrm.scene);
    vrm = null;
  }
}
