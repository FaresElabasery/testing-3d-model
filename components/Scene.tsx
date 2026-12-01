"use client";
import { Suspense, useEffect, useMemo, useRef } from "react";
import { Canvas, useThree } from "@react-three/fiber";
import { Environment, Lightformer, OrbitControls, useGLTF } from "@react-three/drei";
import gsap from "gsap";
import Floor from "./Floor";
import { FLOORS, MODEL_URL, OVERVIEW, floorName, focusFor } from "@/lib/tower";
import type { OrbitControls as OrbitControlsImpl } from "three-stdlib";

type Props = {
  hovered: number | null;
  selected: number | null;
  setHovered: (i: number | null) => void;
  setSelected: (i: number | null) => void;
};

function CameraRig({ selected }: { selected: number | null }) {
  const camera = useThree((s) => s.camera);
  const controls = useThree((s) => s.controls) as OrbitControlsImpl | null;
  const first = useRef(true);

  useEffect(() => {
    if (!controls) return;
    const to = selected === null ? OVERVIEW : focusFor(selected);
    if (first.current) {
      camera.position.set(...to.position);
      controls.target.set(...to.target);
      controls.update();
      first.current = false;
      return;
    }
    controls.enabled = false;
    const tl = gsap.timeline({
      defaults: { duration: 1.6, ease: "power3.inOut" },
      onUpdate: () => controls.update(),
      onComplete: () => { controls.enabled = true; },
    });
    tl.to(camera.position, { x: to.position[0], y: to.position[1], z: to.position[2] }, 0);
    tl.to(controls.target, { x: to.target[0], y: to.target[1], z: to.target[2] }, 0);
    return () => { tl.kill(); controls.enabled = true; };
  }, [selected, camera, controls]);

  return null;
}

function Tower({ hovered, selected, setHovered, setSelected }: Props) {
  const { scene } = useGLTF(MODEL_URL);
  // مهم: <primitive> بينقل الأوبجكت من مشهد الـ GLB لمشهد الصفحة، فلازم نلقط المراجع مرة واحدة
  // وإلا الـ re-render الجاي مش هيلاقيهم (وكده العمارة كانت بتختفي أول hover).
  const { floorNodes, statics } = useMemo(
    () => ({
      floorNodes: Array.from({ length: FLOORS }, (_, i) => scene.getObjectByName(floorName(i)) ?? null),
      statics: scene.getObjectByName("Static_Base") ?? null,
    }),
    [scene],
  );
  return (
    <>
      {floorNodes.map((node, i) =>
        node ? (
          <Floor key={i} index={i} node={node} hovered={hovered === i} selected={selected} onHover={setHovered} onSelect={setSelected} />
        ) : null,
      )}
      {/* القاعدة والبوديوم والبحر: بتحجب الـ hover اللي وراها بس مش قابلة للضغط */}
      {statics && <primitive object={statics} onPointerOver={(e: any) => { e.stopPropagation(); setHovered(null); }} />}
    </>
  );
}

export default function Scene(props: Props) {
  return (
    <Canvas camera={{ fov: 38, near: 1, far: 2500 }} dpr={[1, 2]} onPointerMissed={() => props.setHovered(null)}>
      <color attach="background" args={["#0b1020"]} />
      <hemisphereLight args={["#9db4ff", "#1a1f33", 0.7]} />
      <directionalLight position={[90, 120, 110]} intensity={2.2} color="#ffd9a0" />
      <Suspense fallback={null}>
        <Tower {...props} />
        <Environment resolution={256}>
          <Lightformer form="rect" intensity={3} color="#ffcf8a" position={[0, 30, 40]} scale={[60, 30, 1]} />
          <Lightformer form="rect" intensity={1.5} color="#7f95ff" position={[-40, 20, -30]} scale={[50, 40, 1]} />
          <Lightformer form="rect" intensity={1} color="#ffffff" position={[0, 60, 0]} rotation-x={Math.PI / 2} scale={[80, 80, 1]} />
        </Environment>
      </Suspense>
      <OrbitControls makeDefault enablePan={false} enableDamping minDistance={18} maxDistance={420} maxPolarAngle={Math.PI / 2.02} />
      <CameraRig selected={props.selected} />
    </Canvas>
  );
}

useGLTF.preload(MODEL_URL);
